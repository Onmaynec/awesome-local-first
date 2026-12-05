# Comparing sync approaches

[Русский](comparison.ru.md) · [Catalogue](../README.md)

A read-through sync engine, a replicated database and a CRDT library solve different
parts of the problem. Before choosing one, decide what happens with an offline write:
where it is stored, how it is sent, and who resolves conflicting edits.

## Database replication and synchronization

| Engine | Local data | Offline writes | Conflict handling | Transport / backend |
| --- | --- | --- | --- | --- |
| [Electric](https://electric.ax/docs/sync/) | Postgres subsets delivered to clients | Not supplied by the read-path engine | Application write path | HTTP shapes; Postgres |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | SQLite | Client queue | Backend/application policy | PowerSync service; supported backend DB |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | SQLite | Local SQLite changes | Convergent replicated tables | Bring your own transport |
| [Triplit](https://github.com/aspen-cloud/triplit) | Pluggable client store | Yes | Field-level CRDT merge | Triplit server / WebSocket |
| [Zero](https://zero.rocicorp.dev/docs/connection) | Synced query data | Rejected once disconnected; short reconnect queue | Server reconciliation | Zero cache + application server |
| [CouchDB](https://github.com/apache/couchdb) | Documents in independent DB instances | Yes, on a local instance | Revision conflicts | HTTP replication |
| [RxDB](https://rxdb.info/replication.html) | Local document store | Yes | Conflict handler; optional CRDT plugin | Custom push/pull or adapter |
| [Sync Gateway](https://github.com/couchbase/sync_gateway) | Couchbase Lite | Client DB supports local writes | Component-specific conflict policy | Couchbase Sync Gateway / Server |

Not all rows are full local-first stacks. In particular, Electric delivers reads;
your application still needs a write strategy. Zero's offline limits are documented
in its connection guide. Treat a short disconnect differently from days offline.

## CRDT building blocks

| Library | Data model | What you still need |
| --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-like document | Storage, transport and peer identity |
| [Yjs](https://github.com/yjs/yjs) | Shared types (text, maps, arrays) | A provider and persistence |
| [Loro](https://github.com/loro-dev/loro) | Collaborative JSON, text, history | A sync and persistence layer |
| [Yrs](https://github.com/y-crdt/y-crdt) | Yjs-compatible types in Rust | Bindings and transport for your platform |
| [Diamond Types](https://github.com/josephg/diamond-types) | Collaborative text | Storage and communication; still experimental |

CRDTs can converge at the data-structure level; they do not automatically enforce
business rules, protect private data or settle every semantic conflict.

## Application frameworks

| Framework | Client data | Write without network? | Sync / conflict handling |
| --- | --- | --- | --- |
| [Jazz 2.0](https://jazz.tools/docs/setup/web-client/local-first-client) | Local replica when enabled | Yes, in local-first mode | Background upload; server authorization and reconciliation |
| [Evolu](https://www.evolu.dev/docs/relay) | SQLite | Yes | CRDT changes via encrypted relays; direct peer sync is planned |
| [DXOS](https://dxos.org/echo/) | ECHO graph store | Yes | P2P CRDT replication |
| [Verdant](https://verdant.dev/docs/intro) | IndexedDB documents | Yes | Optional server; HTTP and WebSocket, CRDT metadata |
| [LiveStore](https://github.com/livestorejs/livestore) | Reactive SQLite projection | Yes | Event log, sync provider and custom merge policy |
| [Instant](https://github.com/instantdb/instant) | Client cache | Optimistic mutations; verify durability across restarts | Server sync and rollback |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Linked local repositories | Offline-first (alpha) | Encrypted P2P replication, CRDTs |
| [GUN](https://gun.eco/docs/Introduction) | Local graph data | Yes, for stored graph data | Peer replication and conflict resolution |

Jazz's thin client is not an offline database, and a local write can still be
rejected by the server on reconnect. DXOS uses the FSL-1.1-Apache-2.0 source-available
license, not an unrestricted Apache-2.0 license. Check your intended use against
[the actual license](https://github.com/dxos/dxos/blob/main/LICENSE).

## Local databases and stores

| Database | Model / persistence | Replication | Conflict policy |
| --- | --- | --- | --- |
| [SQLite](https://sqlite.org/) | Relational, local file | Separate application layer | Local transactions; remote merging is up to the app |
| [PGlite](https://pglite.dev/docs/sync) | Embedded Postgres / WASM, optional persistence | Optional Electric read-path extension (alpha) | Local transactions; writes to upstream need a separate path |
| [Apache PouchDB](https://pouchdb.apache.org/guides/conflicts.html) | Documents in browser or Node storage | CouchDB-compatible replication | Revision conflicts; app can inspect competing revisions |
| [TinyBase](https://tinybase.org/guides/synchronization/using-a-mergeablestore/) | Reactive tables and values, pluggable persisters | Synchronizer | MergeableStore CRDT; choose a compatible persister |
| [WatermelonDB](https://watermelondb.dev/docs/Implementation/SyncImpl) | Reactive relational data | Pull then push to your backend | Per-column client-wins by default |
| [Fireproof](https://use-fireproof.com/docs/architecture/core/) | Document ledger, encrypted content-addressed blocks | Storage gateways | Merkle CRDT |
| [Dexie.js](https://github.com/dexie/Dexie.js) | IndexedDB | Optional Dexie Cloud | Depends on the chosen sync layer |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Local object database | No built-in Device Sync | Application-managed |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Event log, documents, key/value | IPFS and libp2p | Merkle-CRDT operation log |

A local database is useful even without networking. Test persistence explicitly:
an in-memory PGlite instance or TinyBase store is not a durable offline store
until it has an appropriate persistence configuration. Realm's community build
does not include the discontinued Atlas Device Sync service.

## Network and peer discovery

| Component | Network model | Responsibility left to the application |
| --- | --- | --- |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Configurable peer transports and discovery | Replication protocol and durable data |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | DHT peer discovery and encrypted connections | Data exchange and authorization |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC; direct connections with relay fallback | Application protocol and local persistence |
| [Kubo](https://github.com/ipfs/kubo) | IPFS content-addressed blocks | Pinning/availability; mutable data and merge strategy |
| [Nostr](https://github.com/nostr-protocol/nips/blob/master/01.md) | Signed events through relays | Local cache, relay selection and application semantics |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Yjs updates via WebRTC peers and signaling | Durable Yjs storage; verify current maintenance |

Direct connections are not guaranteed behind NAT or restrictive firewalls.
Test with a relay unavailable and after every peer has gone offline.
Content addressing verifies block identity, not continued availability.

## Browser and device persistence

| Component | Storage | Things to check |
| --- | --- | --- |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM with VFS choices | Compatibility and transaction/locking constraints of the selected VFS |
| [SQLocal](https://sqlocal.dev/guide/introduction) | SQLite / OPFS | Worker and browser support; multi-tab access |
| [sql.js](https://github.com/sql-js/sql.js) | In-memory SQLite | Explicit export and re-import for durable storage |
| [idb](https://github.com/jakearchibald/idb) | IndexedDB | Schema upgrades, transaction lifetime |
| [ZenFS](https://github.com/zen-fs/core) | Filesystem with swappable backends | Browser adapter requirements and actual durability |
| [MMKV](https://github.com/Tencent/MMKV) | Memory-mapped native key-value store | Platform-specific multi-process behavior and backup |

These stores don't replicate writes across devices for you. Browser storage may
be quota-limited or evicted; test reloads, concurrent tabs and recovery from
a failed save. Treat older adapters such as absurd-sql and localForage as
maintenance-sensitive dependencies, not automatically broken ones.

## Local-first applications in practice

| Application | Local data | Sync | What to watch for |
| --- | --- | --- | --- |
| [Obsidian](https://obsidian.md/help/Files%2Band%2Bfolders/How%2BObsidian%2Bstores%2Bdata) | Markdown files in a vault | Optional Sync or external file sync | Plugins and settings are separate from notes; proprietary app |
| [Logseq (DB)](https://github.com/logseq/logseq) | Local database graph | Experimental RTC | DB version is beta; make backups before using real data |
| [Anytype](https://github.com/anyproto/anytype-ts) | Local encrypted objects | Peer connections and sync nodes | Keep recovery credentials and test export; desktop source-available |
| [Joplin](https://github.com/laurent22/joplin) | Locally stored notes and resources | Optional sync target with E2EE | Client and server have different license terms; test conflict handling |
| [Actual Budget](https://actualbudget.org/docs/getting-started/sync/) | Local budget data | Selected Actual server; optional E2EE | Sync encryption is not local disk encryption; keep independent backups |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Local workspace data | Optional collaboration server | Backend and native components have separate license terms |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Browser autosave; offline PWA | Optional live rooms | Export important drawings rather than relying solely on browser storage |

License scope matters: [Obsidian's terms](https://obsidian.md/license) are not an
open-source license; its GitHub entry links to release information, not app source.
[Anytype desktop](https://github.com/anyproto/anytype-ts/blob/develop/LICENSE.md)
uses ASAL-1.0, [AFFiNE](https://github.com/toeverything/AFFiNE/blob/canary/LICENSE)
mixes MIT and EE terms, and [Joplin](https://github.com/laurent22/joplin/blob/dev/LICENSE)
has directory-specific exceptions to the client license.

## Inspecting a broken local-first app

| Symptom | Tool / starting point |
| --- | --- |
| Yjs replicas diverge or a shared type looks wrong | [Yjs Inspector](https://github.com/yjs/yjs-inspector) to examine document state and snapshots |
| Need to explain an unexpected Loro merge | [Loro Inspector](https://github.com/loro-dev/loro-inspector) to walk history and the change graph |
| Y-Sweet presence or document state seems inconsistent | [Y-Sweet debugger source](https://github.com/jamsocket/y-sweet/tree/main/debugger); old hosted documentation redirects |
| SQLite data missing after a restart | [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) to check files; open an exported copy in [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) |
| Need repeatable local database inspection | [sqlite-utils](https://github.com/simonw/sqlite-utils) for scripted queries and transformations |
| Any-Sync peers or permissions look wrong | [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) for network diagnostics and ACL inspection |

Use a copy or a synthetic document when debugging. Don't upload private replicas,
credentials or production database snapshots to public inspection tools. A visual
inspector helps explain a failure; it is not evidence that every replica converges.

## Collaborative editors and interfaces

| Editor | Document model | Collaboration binding | What to provide |
| --- | --- | --- | --- |
| [ProseMirror](https://github.com/ProseMirror/prosemirror) | Schema-driven tree | Central step protocol, [Yjs](https://github.com/yjs/y-prosemirror), [Loro](https://github.com/loro-dev/loro-prosemirror) or [Automerge](https://github.com/automerge/automerge-prosemirror) | Transport and persistence; upstream moved off GitHub |
| [Tiptap](https://github.com/ueberdosis/tiptap) | ProseMirror tree | Optional Yjs collaboration | Provider, local storage, authentication |
| [Lexical](https://github.com/meta/lexical) | Editor state and node tree | Optional Yjs integration | Provider and durable state |
| [Slate](https://docs.slatejs.org/) | Nested nodes and operations | [slate-yjs](https://github.com/slate-yjs/slate-yjs) | Persistence, provider; API is beta |
| [Quill](https://github.com/slab/quill) | Delta | [y-quill](https://github.com/yjs/y-quill) | Network provider and persistence |
| [BlockNote](https://www.blocknotejs.org/docs/features/collaboration) | Blocks on ProseMirror | Yjs providers | Shared document identity, offline provider; XL license differs |
| [Plate](https://platejs.org/docs/yjs) | Slate tree | Yjs plugin with configurable providers | Durable provider and network; avoid duplicate initial content |
| [tldraw](https://tldraw.dev/docs/persistence) | Canvas records and assets | Local tab persistence or separate multiplayer sync | Choose proper storage; production SDK license required |

The editor, CRDT, network and durable storage are different layers. A Yjs binding
does not persist changes by itself. A plain JSON export is useful for interchange,
but it may lose causal history; persist the CRDT representation for multi-device
recovery. Awareness (cursor positions, presence) is short-lived UI state, not the
document itself; see [y-protocols](https://github.com/yjs/y-protocols).

Test offline edits after a full restart, not just after a transient socket drop.
Use stable document IDs and agree on the schema before switching editor versions.
Verify undo on each replica, selection restoration and formatting at insertion
boundaries. The [Automerge ProseMirror adapter](https://github.com/automerge/automerge-prosemirror)
is explicitly beta, and [Liveblocks](https://github.com/liveblocks/liveblocks)
needs its hosted infrastructure for remote collaboration. Don't infer full
offline-first behavior from a working multiplayer demo.

## Mobile and desktop storage

Some of these libraries ship only a database or a language binding. They are the
local durability layer, not a replication engine. Design the network path separately.

| Tool | Local model / platform | Remote replication | Trade-off |
| --- | --- | --- | --- |
| [GRDB.swift](https://github.com/groue/GRDB.swift) | SQLite / Apple platforms | App-defined | Observe transactions, plan migrations and choose database protection appropriate for background access |
| [SQLDelight](https://github.com/sqldelight/sqldelight) | SQL with generated Kotlin APIs / multiplatform | App-defined | Explicit schema; driver behavior and migrations vary by target |
| [Drift](https://github.com/simolus3/drift) | Reactive SQLite / Dart & Flutter | App-defined | Manage database connections and isolates; reactive queries are local notifications |
| [Brick Offline First](https://github.com/GetDutchie/brick/tree/main/packages/brick_offline_first) | SQLite-backed models / Dart | Remote provider and request policies | Decide which writes may be queued and how server conflicts are resolved |
| [Couchbase Lite](https://docs.couchbase.com/couchbase-lite/current/swift/replication.html) | Documents / iOS & macOS SDK | Sync Gateway replication | Document conflicts and replication failures need handling; check edition terms |
| [ObjectBox](https://objectbox.io/faq/) | Objects / Flutter, native library | Separate Sync product | Open-source binding does not imply an open-source native core or sync service |
| [OP-SQLite](https://github.com/OP-Engineering/op-sqlite) | SQLite / React Native | Depends on chosen backend | Choose and test the compilation target; a reactive query does not replicate data |
| [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) | SQLite / Node.js, Electron | App-defined | Keep long synchronous operations off the UI path; package correct native binaries |
| [Tauri SQL plugin](https://github.com/tauri-apps/plugins-workspace/tree/v2/plugins/sql) | SQLx / Tauri | App-defined | Build with SQLite enabled and restrict frontend capabilities |
| [Microsoft.Data.Sqlite](https://github.com/dotnet/efcore#microsoftdatasqlite) | SQLite / .NET | App-defined | Low-level ADO.NET provider; scheduling, migrations and sync are application concerns |
| [redb](https://github.com/cberner/redb) | Transactional key-value / Rust | App-defined | No built-in SQL or replica reconciliation; plan key and schema evolution |
| [electron-store](https://github.com/sindresorhus/electron-store) | JSON file / Electron | None | Small preferences only; rewrites the file on change |

The scope in the license column matters here as well. [Hive CE's LICENSE](https://github.com/IO-Design-Team/hive_ce/blob/main/LICENSE)
separates the newer BSD-3-Clause contributions from the earlier Apache-2.0 code.
[WCDB's LICENSE](https://github.com/Tencent/wcdb/blob/master/LICENSE) distinguishes
its source and binaries from bundled third-party components. [SQLite JDBC](https://github.com/xerial/sqlite-jdbc/blob/master/LICENSE.zentus)
contains separately licensed legacy code; [lmdb-js](https://github.com/kriszyp/lmdb-js/blob/master/LICENSE)
bundles LMDB under its own OpenLDAP license. [ObjectBox Sync](https://sync.objectbox.io/sync-client)
requires a separate sync-enabled library. For LiteDB, the [upstream README](https://github.com/litedb-org/LiteDB)
warns against relying on its current data-file encryption.

### A persistence and lifecycle checklist

- Keep mutations and any pending-sync outbox in durable storage, preferably in
  the same local transaction. Confirm the write before reporting it as saved.
- On mobile, don't assume background tasks run at a fixed interval; resume
  pending operations when the app returns to the foreground. Test force-stop,
  reboot, low storage, and migration from the preceding app version.
- On desktop, keep files in a stable per-user app-data location, not the
  installation directory. Test updates, crash recovery, and a second process
  trying to open or migrate the same database.
- With native bindings, test the packaged app (not just the development
  launcher) on every supported architecture. For SQLite backups, use the
  database's backup facility or a correctly coordinated snapshot, not an
  uncoordinated copy of a live database file.
- Treat settings, rebuildable caches, durable documents and sync metadata
  differently. An encrypted network connection doesn't encrypt the local
  database; check local key storage and backup policy separately.

## Service workers and background work

| Tool | Layer | Caveat |
| --- | --- | --- |
| [Workbox](https://developer.chrome.com/docs/workbox/modules/workbox-background-sync) | App shell, cache and failed-request replay | Configure queue/retry behavior; HTTP errors may require custom handling |
| [Serwist](https://serwist.pages.dev/) | Workbox-derived worker toolkit | Choose cache policies and a service worker update strategy |
| [Vite PWA](https://vite-pwa-org.netlify.app/guide/) | Build integration | Precache doesn't make API mutations durable |
| [Angular Service Worker](https://angular.dev/ecosystem/service-workers) | Basic asset/data caching | Upstream states new features are not accepted; security fixes only |
| [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/mutations) | Persistable client mutation state | Register a default mutation function for reload recovery |
| [urql Graphcache](https://urql.dev/docs/api/graphcache/) | Normalized cache, offline exchange | Provide storage and conflict handling |
| [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent) / [Expo BackgroundTask](https://docs.expo.dev/versions/latest/sdk/background-task/) | OS-scheduled work | Timing is constrained by OS; keep state and queue durable |

The [offline architecture patterns](offline-patterns.md) guide connects these layers
using an outbox, idempotent retry, service worker upgrades and recovery scenarios.

## File sync, blobs and backups

| Tool | What moves | Conflict / recovery boundary |
| --- | --- | --- |
| [Syncthing](https://docs.syncthing.net/users/syncing) | Files between peers | Competing versions can produce conflict copies; not a document merge |
| [Unison](https://github.com/bcpierce00/unison) | Two directory replicas | Detects conflicting changes and lets them be resolved |
| [rsync](https://github.com/RsyncProject/rsync) / [rclone](https://rclone.org/bisync/) | File transfers or mirrors | rsync and rclone sync are directional; rclone bisync is a separate mode with its own recovery rules |
| [Nextcloud Desktop](https://github.com/nextcloud/desktop) / [Seafile Desktop](https://github.com/haiwen/seafile-client) | Local files and a server | Server and client coordinate file versions; not record-level replication |
| [git-annex](https://git-annex.branchable.com/walkthrough/syncing/) / [DataLad](https://github.com/datalad/datalad) | Versioned metadata and file content | A synced Git history does not mean every file is present locally |
| [Garage](https://github.com/deuxfleurs-org/garage) / [SeaweedFS](https://github.com/seaweedfs/seaweedfs) / [Ceph RGW](https://docs.ceph.com/en/latest/radosgw/) | Objects in a storage infrastructure | Cluster replication is not offline application sync; clients need local durability and conflict policy |
| [OpenDAL](https://github.com/apache/opendal) / [object_store](https://github.com/apache/arrow-rs-object-store) | Bytes through a common storage API | Adapters don't supply a replicated data model; verify backend capabilities |
| [tusd](https://github.com/tus/tusd) | Resumable uploads | Resume an interrupted transfer; metadata and deletion are application concerns |
| [Litestream](https://github.com/benbjohnson/litestream) | SQLite changes to a recovery replica | Backup/restore, not reconciliation of independent SQLite writers |

Use a file synchronizer for ordinary independent documents, a database/CRDT for
concurrent edits inside a document, and object storage for large immutable blobs.
A backup is separate from all three: keep restore points outside the normal
replication/deletion path. Don't put an open SQLite database and its sidecar files
in a synchronized folder as a multi-device database. Use a coordinated export or
the [SQLite backup API](https://www.sqlite.org/backup.html).

License details matter here. [Mutagen's license](https://github.com/mutagen-io/mutagen/blob/master/LICENSE)
describes the SSPL component included in default releases and the option to
build without it. [Ceph's COPYING](https://github.com/ceph/ceph/blob/main/COPYING)
lists several component-specific licenses. Client licenses don't describe the
server or hosted service. Garage and Swift publish GitHub mirrors; check the
authoritative upstream for release and maintenance information.

See [attachment recovery patterns](offline-patterns.md#attachments-and-large-blobs)
for staging, resumable transfer, and deletion.

## Security and authorization

Ask which adversary a layer protects against. A device with an unlocked
database, an untrusted relay, an unauthorized peer and a stolen backup are
different cases.

| Tool | Layer | What it does not solve |
| --- | --- | --- |
| [SQLCipher](https://github.com/sqlcipher/sqlcipher) | Encrypted SQLite storage | Key recovery, safe sharing, network authorization |
| [age](https://github.com/FiloSottile/age) / [Cryptomator](https://github.com/cryptomator/cryptomator) / [gocryptfs](https://github.com/rfjakob/gocryptfs) | File encryption or virtual vault | Concurrent content edits, secure endpoint after unlock |
| [libsodium](https://doc.libsodium.org/) / [Tink](https://developers.google.com/tink) | Cryptographic building blocks | Your message format, key distribution and trust policy |
| [rustls](https://github.com/rustls/rustls) | TLS transport | Payload confidentiality from the TLS endpoint or data at rest |
| [OpenMLS](https://book.openmls.tech/user_manual/create_key_package.html) / [vodozemac](https://github.com/matrix-org/vodozemac) | Group / messaging encryption protocols | Application identity, delivery, durable protocol state and document permissions |
| [UCAN](https://github.com/ucan-wg/spec) / [Biscuit](https://www.biscuitsec.org/docs/why-biscuit/) | Delegated, verifiable authorization credentials | Timely revocation without fresh state, encryption of the resource |
| [DID Core](https://www.w3.org/TR/2022/REC-did-core-20220719/) / [did-jwt](https://github.com/decentralized-identity/did-jwt) | Identifier format and signature verification | Trust in an issuer, freshness of resolution data, or permission to write |
| [SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn) / [Keycloak](https://github.com/keycloak/keycloak) | Authentication and identity service | Offline access policy for previously downloaded content |
| [OPA](https://www.openpolicyagent.org/docs/wasm) / [Cerbos](https://github.com/cerbos/cerbos) | Policy evaluation | Freshness of policy inputs; not all Rego built-ins run natively in Wasm |
| [OpenFGA](https://github.com/openfga/openfga) / [SpiceDB](https://github.com/authzed/spicedb) | Relationship authorization services | An always-available client-side authority while disconnected |

Authentication identifies a principal, authorization grants particular actions,
and encryption controls who can recover plaintext. A signed operation is not
necessarily authorized, and an authorized operation need not be encrypted.
A CRDT cannot enforce permissions merely by converging.

Some libraries are protocol references rather than supported integrations:
[libsignal's upstream README](https://github.com/signalapp/libsignal) expressly
does not support external usage. UCAN protocol versions are also important;
don't assume an older ucanto dependency implements the current specification.
SQLCipher community source and its commercial integrations have different terms,
as do Cerbos's open-source PDP and hosted features.

See [the security and offline authorization patterns](offline-patterns.md#security-and-offline-authorization)
for key storage, offline edits and reconnect validation.

## What to test before committing

- Create records with the network disconnected and restart the app.
- Edit the same record on two devices, reconnect in both orders, and inspect results.
- Repeat with a delete, schema migration and expired authorization.
- Measure local storage growth, recovery and initial sync on your real workload.

This is a qualitative comparison, not a benchmark. Check the linked upstream
documentation for the version and license of the component you intend to deploy.
