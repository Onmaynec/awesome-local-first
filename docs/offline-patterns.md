# Offline architecture patterns

[Русский](offline-patterns.ru.md) · [Catalogue](../README.md) · [Tool comparison](comparison.md)

A service worker can make a page load without the network. That is not the same
as being able to edit a document offline, restart, and share the edit later.
Choose the data and recovery model before choosing a PWA plugin.

## Choose a data path

| Requirement | Start with | What still needs designing |
| --- | --- | --- |
| Read an already downloaded page offline | Versioned app shell and a bounded response cache | Cache invalidation, login isolation, first-load experience |
| Edit forms or records offline against a server API | Local transactional database + durable outbox | IDs, ordering, idempotency, conflicts, pull/rebase |
| Live multi-user text or structured documents | CRDT with durable state and a sync provider | Authorization, schema evolution, deletion semantics, compaction |
| Independent event history on several peers | Replicated operation log | Causal delivery or a replay protocol, duplicate handling, retention |
| Single-device private work | Embedded database or files | Export, recovery; network replication may not be necessary |

See the [comparison guide](comparison.md) for candidates. An optimistic
query cache is useful but should not be the only copy of user-authored data.

## App shell and service worker upgrades

- Precache the versioned static shell. Keep navigation fallback scoped to
  your app; do not turn errors from API endpoints into HTML.
- Treat cached GET responses as a separate, disposable layer. Do not retain
  private responses across account changes; partition and clear them on logout.
- A new worker and an old open tab may coexist. Keep the data schema and
  message format compatible during the handover. Don't force a reload
  while there is an unsaved edit or a migration in progress.
- Cache cleanup is not database cleanup. Never wipe user data simply because
  the worker version changed. Browser eviction and private browsing are real
  limitations; choose storage deliberately and offer backup/export.

[Workbox](https://developer.chrome.com/docs/workbox/modules/workbox-background-sync),
[Service Workers](https://w3c.github.io/ServiceWorker/) and
[Vite PWA](https://vite-pwa-org.netlify.app/guide/) cover different layers of this.

## Durable outbox

Give each operation its own stable ID before the first send. This is separate
from the entity ID. For an ordinary API-backed app, the local state change and
outbox insert belong in the same transaction:

```text
transaction:
    write updated local entity
    append pending operation (op_id, entity_id, base_revision, payload)
commit
mark edit as saved locally
schedule drain
```

A worker claims a bounded batch, sends it, and records the result locally.
A short-lived lease (with an expiry and a claim token) helps coordinate tabs
and workers. Do not hold a database transaction open across a network request.
If the worker disappears after a send, the lease expires and the same operation
ID can be sent again. The server must atomically record the operation ID with
its effect and return the original result on duplicate delivery; a client retry
alone cannot provide exactly-once effects.

Keep dependencies ordered (for example create before edit/delete). For independent
records, bounded parallelism can be useful. Distinguish locally saved,
pending, syncing, blocked and synced states in the UI. Do not delete the outbox
row until the server outcome is recorded; reconcile acknowledgements and pull
cursors atomically with the local replica.

### Decide what to do with a failure

| Outcome | Handling |
| --- | --- |
| Timeout, connection loss, retryable 5xx | Try again with the same operation ID; jittered exponential backoff and a cap |
| 429 | Observe server retry guidance; don't spin or launch more work |
| 401/403 | Pause the affected account/operation and prompt for reauthentication or permission review; don't send under a different account |
| 409 or revision precondition failure | Fetch current state, merge or present conflict; do not blindly replay a stale overwrite |
| Invalid payload / terminal rejection | Keep a visible failed/pending record and provide correction or export; no endless retry |
| Acknowledged, duplicate acknowledgement | Record the result; advance the cursor only with committed local state |

A connectivity event is a hint, not proof the API is reachable. Browser
[Background Sync](https://wicg.github.io/background-sync/spec/) is a draft API;
the [periodic proposal](https://wicg.github.io/background-sync/spec/PeriodicBackgroundSync-index.html)
is also opportunistic. Native [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent)
and [BackgroundTasks](https://developer.apple.com/documentation/backgroundtasks)
likewise run under OS constraints. Always drain due work on app startup or
foreground resume (and on connectivity changes when appropriate). Make each run
safe to interrupt; persist progress in short transactions.

Libraries such as [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/mutations)
can resume persisted paused mutations after rehydration if a default mutation
function is registered. [urql Graphcache](https://urql.dev/docs/api/graphcache/)
has an offline exchange with a storage adapter. Neither replaces a domain
conflict policy, server-side deduplication, or a recovery plan.

<a id="attachments-and-large-blobs"></a>

## Attachments and large blobs

Keep attachment metadata in the local database, but store large bytes separately
in app-owned files or OPFS where supported. A typical write path:

1. Write to a staging file, calculate a content hash and verify its length.
   Close it and publish to the final name with a same-filesystem atomic rename
   where available. Use the platform's durability primitives if power-loss
   recovery is required; rename alone is not a durability guarantee.
2. Commit the attachment reference, its hash, size and pending upload operation
   together in the local transaction. Show it as locally saved only after both
   stores confirm persistence. A restart can sweep orphaned staging files;
   reconcile published files against DB references before reclaiming anything.
3. Persist an upload session ID and progress. Resume using the server's reported
   offset or completed parts (e.g. [tus](https://tus.io/protocols/resumable-upload)).
   Retrying a completed upload must be safe. A remote content hash needs actual
   verification rather than assuming every storage ETag is a checksum.
4. Publish the remote reference only after verifying the object exists and is
   authorized for its intended readers. On download, stage and verify bytes
   before marking the attachment available offline.
5. Sync metadata changes and tombstones through the chosen conflict model.
   Garbage-collect unreferenced blobs only after the retention window and
   required replica acknowledgements, with a policy for long-offline devices.
   Keep a separate backup and test restoration.

A content-addressed name doesn't authorize access; use per-account namespaces
or appropriate access controls, not public hash URLs. Don't deduplicate across
tenants if it would expose their content or its existence. On file-based sync,
test case-only renames, symlinks, competing edits and interrupted replacements.
Replicate closed snapshots rather than live database files.

<a id="security-and-offline-authorization"></a>

## Security and offline authorization

Set a threat model before choosing crypto. Write down who can read the local
database, the transport, remote objects, backup snapshots, and sync metadata.
TLS protects a connection; end-to-end encryption must also protect content
from an intermediate service. Encryption at rest helps with stolen storage,
not with malware running as an unlocked user.

### Key lifecycle

- Use established, maintained crypto libraries and authenticated encryption.
  Don't build a new protocol by combining raw primitives. Use the library's
  documented nonce and key rules and bind the account, document and protocol
  context as authenticated data where supported.
- Keep keys separate from ciphertext. Prefer platform keystores where available;
  define a recovery mechanism that doesn't silently replace an inaccessible key
  and make the existing data unreadable. Protect exports and logs too.
- Assign devices distinct identities. Plan onboarding and removal, key rotation,
  secure persistence of protocol state, and recovery after a failed migration.
  End-to-end encryption can still reveal sizes, timing and routing metadata.
- If access is removed, rotate appropriate future encryption keys and stop
  distributing new data to removed devices. Previously retrieved plaintext or
  old keys cannot be remotely erased with a cryptographic guarantee.

### An offline grant is not a permanent entitlement

Store a locally verifiable grant (or an explicitly scoped cached session) with
its permissions, issuer, audience, account/resource, expiry and policy version.
Use a trusted clock/policy where available; account for clock rollback and
define what happens when grant freshness cannot be established. If a capability
chain is used, check every delegation and scope reduction, not only signatures.
UCAN and [Biscuit](https://www.biscuitsec.org/docs/guides/revocation/) are examples;
revocation state still needs delivery.

For ordinary private drafts, allow editing locally under the app's documented
offline policy. Mark unsynchronized changes as pending; do not imply that remote
peers have accepted them. Actions involving server-side privileges or sensitive
shared resources may need to wait for fresh authorization.

On reconnect, authenticate the device and account, synchronize policy/revocation
state and validate every queued operation at the receiving trust boundary.
Check the resource, action, actor, replay identifier and current permissions
before merge or side effects. Reject unauthorized operations without silently
discarding the user's unsynced work: preserve a private draft or export only if
the account policy permits it. Never replay it under another user's session.

A client-local policy decision can guide the UX; it is not sufficient proof to
a server or another peer. Offline verification is only as fresh as the local
policy, keys and revocation data. Choose a bounded offline access window or
require connectivity for high-risk actions; immediate global revocation during
a network partition is not achievable.

## Test failure windows, not only the happy path

| Scenario | Expected invariant |
| --- | --- |
| Disconnect during edit, close and reopen | Local edit and pending operation are both present |
| Kill after server applies write, before acknowledgement | Replay uses the same ID; only one server-side effect |
| Two tabs both drain, one crashes | Recoverable lease, no lost operations or duplicate effects |
| Same record deleted on one device and edited on another | Defined conflict policy; no accidental resurrection |
| New app version opens old database, then network drops | Migration is resumable or rolls back; data and queue survive |
| Access revoked while offline | Queued work stops at authorization failure; data remains recoverable under the app's account policy |
| Storage quota/eviction | Failure is visible; recovery/export path is tested, no false “saved” message |
| Removed device sends an old but correctly signed queued write | Current receiver authorization rejects it; local draft recovery follows account policy |
| Rotate keys, then restore an earlier backup or reconnect an old device | Recover only authorized history; do not accept new data encrypted under a revoked key by accident |
| Clock moves backwards while offline grant expires | No indefinite extension of authorization; require refresh when freshness is unknown |

These are qualitative design patterns, not a production implementation or a
guarantee from any listed library. Test with the target browser/OS, two real
replicas, and realistic network interruptions.
