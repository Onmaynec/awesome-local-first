# Awesome Local-First

**English** · [Русский](README.ru.md)

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A curated list of tools and resources for local-first and offline-first software.

Data should remain useful on the device even without a connection. Sync is not a prerequisite for getting work done. This list puts the practical differences next to the links: conflict handling, sync, licensing and maintenance.

**181 entries · 18 categories.**

## Contents

- [CRDT libraries](#crdt-libraries) (8)
- [Sync engines (DB-level)](#sync-engines) (8)
- [Full-stack frameworks](#full-stack-frameworks) (8)
- [Local databases](#local-databases) (9)
- [P2P & networking](#p2p-networking) (9)
- [Storage & persistence](#storage-persistence) (11)
- [Applications](#applications) (10)
- [Developer tools](#developer-tools) (8)
- [Rich-text editors](#rich-text-editors) (11)
- [Collaborative UI](#collaborative-ui) (11)
- [Mobile](#mobile) (11)
- [Desktop](#desktop) (11)
- [Service workers & PWA](#service-workers-pwa) (11)
- [Background sync](#background-sync) (11)
- [File sync](#file-sync) (11)
- [Object storage & blob transfer](#object-storage) (11)
- [Security & encryption](#security-encryption) (11)
- [Identity & authorization](#identity-authorization) (11)
- [Engine comparison](docs/comparison.md)
- [Offline architecture patterns](docs/offline-patterns.md)
- [Contributing](CONTRIBUTING.md)
- [Roadmap](ROADMAP.md)

## Legend

**CRDT:** yes — built in; no — not built in; optional — integration; unknown — not confirmed; n/a — not applicable.

**Sync:** the replication model, not a guarantee of full offline operation. Licenses refer to the linked component; hosted products may have separate terms.

**Status:** active — recent activity or current reference; beta — experimental or draft; stale — project has no push for over 365 days; archived — retired; dead — link returned 404/410. These are signals, not quality ratings.

See [the JSON catalogue](data/entries.json) for metadata sources. Unknown values stay unknown.

<a id="crdt-libraries"></a>

## CRDT libraries

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-like collaborative documents with automatic merging. | yes | Sync protocol; transport separate | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Composable collaborative data structures for TypeScript. | yes | Custom network | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Experimental Rust CRDT for collaborative text. | yes | Transport separate | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | JSON CRDT implementation and editing utilities. | yes | Transport separate | AGPL-3.0-only (json-joy package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDTs for collaborative JSON, text and version history. | yes | Transport separate | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Serializable Rust CRDT primitives (sets, registers, counters). | yes | Transport separate | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Shared types for text, arrays and maps; lots of editor bindings. | yes | Providers / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Rust implementation of Yjs, with bindings for other languages. | yes | Providers / custom | MIT | active |

<a id="sync-engines"></a>

## Sync engines (DB-level)

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Apache CouchDB](https://github.com/apache/couchdb) | JSON document database with multi-primary replication. | no | HTTP replication | Apache-2.0 | active |
| [Couchbase Sync Gateway](https://github.com/couchbase/sync_gateway) | Synchronization and access control for Couchbase Lite clients. | no | Client/server | Mixed incl. BUSL-1.1 | active |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | Extends SQLite with convergent multi-writer tables. | yes | Transport separate | MIT | active |
| [Electric](https://github.com/neondatabase/electric) | Streams subsets of Postgres data into clients; read-path only. | no | Server → client (HTTP) | Apache-2.0 | active |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | Backend-to-SQLite sync with a client upload queue. | no | Server + client uploads | Apache-2.0 (service) | active |
| [RxDB](https://github.com/pubkey/rxdb) | Reactive client database with adaptable push/pull replication. | optional | Custom backend / plugins | Apache-2.0 (core) | active |
| [Triplit](https://github.com/aspen-cloud/triplit) | Full-stack database with subscriptions and field-level merging. | yes | WebSocket client/server | AGPL-3.0 | active |
| [Zero](https://github.com/rocicorp/mono) | Reactive queries and server reconciliation; offline reads only after disconnect. | no | Server reconciliation | Apache-2.0 (repo) | active |

<a id="full-stack-frameworks"></a>

## Full-stack frameworks

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [DXOS](https://github.com/dxos/dxos) | Decentralized app SDK with ECHO graph storage and collaboration. | yes | P2P / WebRTC | FSL-1.1-Apache-2.0 | active |
| [Evolu](https://github.com/evoluhq/evolu) | SQLite data layer with encrypted change replication and self-hostable relays. | yes | Encrypted relays | MIT | active |
| [GUN](https://github.com/amark/gun) | Decentralized graph data with offline persistence and modular identity/security tools. | yes | P2P / relay peers | Zlib OR MIT OR Apache-2.0 | active |
| [Instant](https://github.com/instantdb/instant) | Relational queries, offline caching, optimistic mutations, auth and presence. | unknown | Client/server | Apache-2.0 | active |
| [Jazz](https://github.com/garden-co/jazz) | Relational data layer with an opt-in offline client and declarative permissions (2.0 beta). | unknown | Server reconciliation | MIT | beta |
| [LiveStore](https://github.com/livestorejs/livestore) | Reactive SQLite state built from a synchronized event log. | no | Event log / provider | Apache-2.0 | beta |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Encrypted P2P framework for RDF, rich text and structured documents; GitHub mirror. | yes | P2P / brokers | MIT OR Apache-2.0 | beta |
| [Verdant](https://github.com/a-type/verdant) | IndexedDB-backed, typed documents with an optional sync server and presence. | yes | HTTP / WebSocket | MIT | beta |

<a id="local-databases"></a>

## Local databases

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Apache PouchDB](https://github.com/apache/pouchdb) | Offline-capable document database with CouchDB replication; incubating at Apache. | no | CouchDB replication | Apache-2.0 | active |
| [Dexie.js](https://github.com/dexie/Dexie.js) | IndexedDB wrapper with live queries and optional Dexie Cloud synchronization. | no | Optional Dexie Cloud | Apache-2.0 (library) | active |
| [Fireproof](https://github.com/fireproof-storage/fireproof) | Embedded document ledger with Merkle CRDTs and encrypted content-addressed sync. | yes | Storage gateways | Apache-2.0 | active |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Peer-replicated event logs, documents and key-value stores on Merkle-CRDTs. | yes | IPFS / libp2p | MIT | active |
| [PGlite](https://github.com/electric-sql/pglite) | PostgreSQL compiled to WebAssembly, with optional durable storage and live queries. | no | Optional Electric read sync | Apache-2.0 (wrapper) | beta |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | On-device object database for JS/TS; community build excludes deprecated Atlas Device Sync. | no | None in community build | Apache-2.0 | active |
| [SQLite](https://sqlite.org/) | Embedded SQL engine and application file format; no built-in runtime replication. | no | None; application-defined | Public domain | active |
| [TinyBase](https://github.com/tinyplex/tinybase) | Reactive key-value/table store with MergeableStore CRDT and persistence adapters. | yes | Synchronizers / adapters | MIT | active |
| [WatermelonDB](https://github.com/Nozbe/WatermelonDB) | Reactive SQLite-oriented database for React and React Native; bring your own sync backend. | no | Push/pull API | MIT | active |

<a id="p2p-networking"></a>

## P2P & networking

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Hypercore](https://github.com/holepunchto/hypercore) | Replicable, signed append-only logs. | no | Log replication | MIT | active |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Peer discovery and encrypted connections using a DHT. | n/a | P2P transport | MIT | active |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC connections addressed by public keys, with NAT traversal. | n/a | Direct / relay | MIT OR Apache-2.0 | active |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Composable transports, peer discovery and stream multiplexing. | n/a | P2P transport | Apache-2.0 OR MIT | active |
| [Kubo (IPFS)](https://github.com/ipfs/kubo) | Go IPFS node for exchanging content-addressed blocks. | no | P2P / Bitswap | MIT; newer MIT OR Apache-2.0 | active |
| [Nostr NIPs](https://github.com/nostr-protocol/nips) | Specifications for signed events shared via relays. | n/a | Client / relay | Public domain | active |
| [PeerJS](https://github.com/peers/peerjs) | A simpler WebRTC API for data and media connections. | n/a | WebRTC / signaling | MIT | active |
| [WebTorrent](https://github.com/webtorrent/webtorrent) | BitTorrent for browsers (WebRTC) and Node.js. | no | P2P file transfer | MIT | active |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Connects Yjs documents over WebRTC; needs signaling. | optional | WebRTC peers | MIT | stale |

<a id="storage-persistence"></a>

## Storage & persistence

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [absurd-sql](https://github.com/jlongster/absurd-sql) | Stores SQLite database blocks in IndexedDB. | no | Local only | MIT | stale |
| [idb](https://github.com/jakearchibald/idb) | Promise-based IndexedDB API with TypeScript support. | no | Local only | ISC | active |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval) | Small async key-value store backed by IndexedDB. | no | Local only | Apache-2.0 | active |
| [Level](https://github.com/Level/level) | Ordered key-value interface for Node.js and browsers. | no | Local only | MIT | active |
| [LightningFS](https://github.com/isomorphic-git/lightning-fs) | Browser filesystem backed by IndexedDB; useful with isomorphic-git. | no | Local only | MIT | active |
| [localForage](https://github.com/localForage/localForage) | Async browser storage with fallbacks to older APIs. | no | Local only | Apache-2.0 | stale |
| [MMKV](https://github.com/Tencent/MMKV) | Memory-mapped key-value storage for mobile and other native platforms. | no | Local only | BSD-3-Clause | active |
| [sql.js](https://github.com/sql-js/sql.js) | In-memory SQLite compiled to WASM; import/export database bytes. | no | Manual export | MIT | active |
| [SQLocal](https://github.com/DallasHoff/sqlocal) | SQLite in a web worker, persisted to OPFS. | no | Local / cross-tab | MIT | active |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM with JavaScript VFS options for browser persistence. | no | Local only | MIT | active |
| [ZenFS](https://github.com/zen-fs/core) | Node-style filesystem with pluggable backends, including browser adapters. | no | Backend-dependent | LGPL-3.0-or-later | active |

<a id="applications"></a>

## Applications

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Actual Budget](https://github.com/actualbudget/actual) | Personal budgeting with a local copy of the budget and optional server sync. | yes | Self-hosted server; optional E2EE | MIT | active |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Offline-capable workspace for documents, databases and whiteboards. | yes | Optional cloud / self-hosted | MIT + AFFiNE EE License | active |
| [Anytype (desktop)](https://github.com/anyproto/anytype-ts) | Encrypted knowledge workspace built on local objects and any-sync. | yes | P2P / sync nodes | ASAL-1.0 | active |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Offline-capable desktop workspace with a Yrs-based collaborative data layer. | yes | AppFlowy Cloud / self-hosted | AGPL-3.0 | active |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Sketching whiteboard with browser autosave and an offline PWA. | unknown | Optional live collaboration | MIT | active |
| [Joplin (clients)](https://github.com/laurent22/joplin) | Offline-first notes and tasks; supports several sync targets and E2EE. | unknown | Optional server / cloud storage | AGPL-3.0-or-later | active |
| [Logseq (DB version)](https://github.com/logseq/logseq) | Outliner and knowledge graph; database version and new RTC sync are experimental. | unknown | RTC (alpha) | AGPL-3.0 | beta |
| [Obsidian](https://github.com/obsidianmd/obsidian-releases) | Local Markdown vaults, with optional built-in or external file sync. | unknown | Optional Sync / file sync | Proprietary | active |
| [SiYuan](https://github.com/siyuan-note/siyuan) | Local personal knowledge base with block references and snapshots. | unknown | Optional cloud sync | AGPL-3.0 | active |
| [Trilium Notes](https://github.com/TriliumNext/Trilium) | Hierarchical notes and personal knowledge graphs; desktop and self-hosted sync. | unknown | Self-hosted sync server | AGPL-3.0 | active |

<a id="developer-tools"></a>

## Developer tools

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) | Network configuration, connectivity diagnostics and space ACL inspection. | n/a | Any-Sync diagnostics | MIT | active |
| [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) | Desktop GUI for inspecting and editing SQLite files. | n/a | Local inspection | MPL-2.0 OR GPL-3.0-or-later | active |
| [Loro Inspector](https://github.com/loro-dev/loro-inspector) | Explore Loro snapshots, document history and the change DAG. | n/a | Document inspection | MIT | stale |
| [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) | Browser DevTools panel for browsing, exporting and editing OPFS files. | n/a | Local inspection | MIT | active |
| [SQLite Viewer](https://github.com/inloop/sqlite-viewer) | Browser-based viewer for SQLite database files. | n/a | Local inspection | Apache-2.0 | stale |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | CLI and Python library for inspecting, importing and transforming SQLite data. | n/a | Local inspection | Apache-2.0 | active |
| [Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger) | Inspect Yjs document contents and presence from the Y-Sweet project. | n/a | Y-Sweet diagnostics | MIT | stale |
| [Yjs Inspector](https://github.com/yjs/yjs-inspector) | Load a document, examine Yjs internals and export a snapshot. | n/a | Document inspection | MIT | active |

<a id="rich-text-editors"></a>

## Rich-text editors

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [BlockNote](https://github.com/TypeCellOS/BlockNote) | React block editor with Yjs collaboration; persistence and providers configurable. | optional | Yjs providers | MPL-2.0; XL GPL-3.0 | active |
| [CKEditor 5](https://github.com/ckeditor/ckeditor5) | Structured editor framework; real-time collaboration is a separate commercial feature. | unknown | Optional collaboration service | GPL-2.0-or-later OR commercial | active |
| [Editor.js](https://github.com/codex-team/editor.js) | Block editor that emits JSON; application owns persistence and synchronization. | no | Application-managed | Apache-2.0 | active |
| [Lexical](https://github.com/meta/lexical) | Extensible editing framework with Yjs integration for collaborative documents. | optional | Yjs integration | MIT | active |
| [Milkdown](https://github.com/Milkdown/milkdown) | Plugin-based WYSIWYG Markdown editor with an optional Yjs binding. | optional | Yjs plugin | MIT | active |
| [Plate](https://github.com/udecode/plate) | Slate-based editor toolkit with Yjs plugin and optional IndexedDB persistence. | optional | Yjs / configurable providers | MIT (core) | active |
| [ProseMirror](https://code.haverbeke.berlin/prosemirror/prosemirror) | Schema-driven editor toolkit; upstream moved off GitHub. | optional | Central steps / CRDT adapters | MIT | active |
| [Quill](https://github.com/slab/quill) | Rich-text editor using Delta; compatible with the y-quill adapter. | optional | External binding | BSD-3-Clause | stale |
| [Remirror](https://github.com/remirror/remirror) | ProseMirror toolkit for React; separate Yjs extension. | optional | Yjs extension | MIT | active |
| [Slate](https://github.com/ianstormtaylor/slate) | React editing framework with a collaboration-ready nested document model. | optional | External binding | MIT | beta |
| [Tiptap](https://github.com/ueberdosis/tiptap) | Headless ProseMirror-based editor with optional Yjs collaboration. | optional | Yjs providers | MIT | active |

<a id="collaborative-ui"></a>

## Collaborative UI

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Automerge ProseMirror](https://github.com/automerge/automerge-prosemirror) | Beta binding for Automerge rich-text documents and ProseMirror schemas. | yes | Automerge transport separate | MIT | beta |
| [Liveblocks](https://github.com/liveblocks/liveblocks) | Collaboration UI, presence and Yjs integration backed by hosted infrastructure. | optional | Hosted service | Apache-2.0; AGPL-3.0-or-later | active |
| [loro-codemirror](https://github.com/loro-dev/loro-codemirror) | CodeMirror 6 integration with Loro state, awareness and undo. | yes | Loro sync separate | MIT | active |
| [loro-prosemirror](https://github.com/loro-dev/loro-prosemirror) | ProseMirror binding for Loro documents and ephemeral cursor state. | yes | Loro sync separate | MIT | active |
| [slate-yjs](https://github.com/slate-yjs/slate-yjs) | Slate/Yjs binding and React utilities for collaborative editors. | yes | Yjs provider separate | MIT | active |
| [tldraw SDK](https://github.com/tldraw/tldraw) | Canvas SDK with local IndexedDB persistence and separate multiplayer sync. | unknown | Local / self-hosted sync | tldraw license | active |
| [y-codemirror.next](https://github.com/yjs/y-codemirror.next) | CodeMirror 6 binding with selections, awareness and shared undo support. | yes | Yjs provider separate | MIT | active |
| [y-monaco](https://github.com/yjs/y-monaco) | Monaco code editor binding for shared text and remote selections. | yes | Yjs provider separate | MIT | stale |
| [y-prosemirror](https://github.com/yjs/y-prosemirror) | Maps ProseMirror documents to Yjs with collaboration-aware cursors and undo. | yes | Yjs provider separate | MIT | active |
| [y-protocols](https://github.com/yjs/y-protocols) | Binary protocols for syncing Yjs state and ephemeral awareness. | optional | Transport separate | MIT | active |
| [y-quill](https://github.com/yjs/y-quill) | Quill binding for shared Y.Text and optional awareness. | yes | Yjs provider separate | MIT | active |

<a id="mobile"></a>

## Mobile

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Brick Offline First](https://github.com/GetDutchie/brick/tree/main/packages/brick_offline_first) | Dart repository combining SQLite with remote data providers and per-request policies. | no | Remote providers | MIT | active |
| [Couchbase Lite (iOS/macOS)](https://github.com/couchbase/couchbase-lite-ios) | Document database with offline writes and replication through Sync Gateway. | no | Sync Gateway | Apache-2.0 | active |
| [Drift](https://github.com/simolus3/drift) | Reactive SQLite persistence for Flutter and Dart. | no | None built in | MIT | active |
| [GRDB.swift](https://github.com/groue/GRDB.swift) | SQLite toolkit for Swift, with migrations and observable queries. | no | None built in | MIT | active |
| [Hive CE](https://github.com/IO-Design-Team/hive_ce) | Pure Dart key-value database, continued from Hive v2. | no | None built in | BSD-3-Clause; Apache-2.0 | active |
| [ObjectBox (Dart)](https://github.com/objectbox/objectbox-dart) | Embedded object database for Flutter; optional separate Sync product. | unknown | Separate commercial sync | Apache-2.0; ObjectBox Binary License | active |
| [OP-SQLite](https://github.com/OP-Engineering/op-sqlite) | SQLite bindings for React Native, with reactive queries and optional build targets. | no | None built in | MIT | active |
| [react-native-mmkv](https://github.com/margelo/react-native-mmkv) | React Native bindings for MMKV's synchronous local key-value storage. | no | None built in | MIT | active |
| [SQLDelight](https://github.com/sqldelight/sqldelight) | Generates type-safe Kotlin APIs from SQL and checks migrations at build time. | no | None built in | Apache-2.0 | active |
| [Store5](https://github.com/MobileNativeFoundation/Store) | Kotlin Multiplatform data layer for coordinating disk, memory and API access. | no | App-defined policies | Apache-2.0 | active |
| [WCDB](https://github.com/Tencent/wcdb) | Cross-platform SQLite/SQLCipher toolkit from WeChat, with object mapping. | no | None built in | BSD-3-Clause | active |

<a id="desktop"></a>

## Desktop

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) | Synchronous Node.js SQLite API with transactions and worker-thread support. | no | None built in | MIT | active |
| [electron-store](https://github.com/sindresorhus/electron-store) | JSON persistence for small Electron settings and app state, not a document database. | no | None built in | MIT | active |
| [go-sqlite3](https://github.com/mattn/go-sqlite3) | CGO-based SQLite driver for Go's database/sql. | no | None built in | MIT | active |
| [LiteDB](https://github.com/litedb-org/LiteDB) | Embedded .NET document store with transactions in a single data file. | no | None built in | MIT | active |
| [lmdb-js](https://github.com/kriszyp/lmdb-js) | Transactional LMDB storage for structured JavaScript values. | no | None built in | MIT; OpenLDAP | active |
| [Microsoft.Data.Sqlite](https://github.com/dotnet/efcore#microsoftdatasqlite) | ADO.NET provider for accessing local SQLite files from .NET. | no | None built in | MIT | active |
| [redb](https://github.com/cberner/redb) | Pure Rust embedded key-value store with ACID transactions. | no | None built in | MIT OR Apache-2.0 | active |
| [rusqlite](https://github.com/rusqlite/rusqlite) | Rust bindings for SQLite, including an optional bundled SQLite build. | no | None built in | MIT | active |
| [SQLite JDBC](https://github.com/xerial/sqlite-jdbc) | Java SQLite driver packaging native libraries for major desktop OSes. | no | None built in | Apache-2.0; BSD-2-Clause | active |
| [SQLite-net](https://github.com/praeclarum/sqlite-net) | Small .NET SQLite wrapper and reflection-based ORM for mobile and desktop. | no | None built in | MIT | active |
| [Tauri SQL plugin](https://github.com/tauri-apps/plugins-workspace/tree/v2/plugins/sql) | SQLx-based database bridge for Tauri; enable SQLite for local storage. | no | None built in | Apache-2.0 OR MIT | active |

<a id="service-workers-pwa"></a>

## Service workers & PWA

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Angular Service Worker](https://github.com/angular/angular) | Basic Angular asset and data caching; upstream accepts only security fixes for this component. | no | None built in | MIT | active |
| [Nuxt PWA](https://github.com/vite-pwa/nuxt) | Nuxt-specific PWA module built on the Vite PWA ecosystem. | no | None built in | MIT | active |
| [pwa-asset-generator](https://github.com/elegantapp/pwa-asset-generator) | Generates install icons and splash assets; does not provide offline storage. | no | None built in | MIT | active |
| [PWABuilder](https://github.com/pwa-builder/PWABuilder) | Tools for validating and packaging installable PWAs across platforms. | no | None built in | MIT | active |
| [Quasar PWA mode](https://github.com/quasarframework/quasar) | PWA build target in Quasar CLI with configurable service worker support. | no | None built in | MIT | active |
| [Service Workers](https://w3c.github.io/ServiceWorker/) | Web platform specification for worker lifecycle, fetch events and cache access. | n/a | Platform API | W3C Software and Document License | active |
| [Serwist](https://github.com/serwist/serwist) | Workbox-derived service worker toolkit with framework integrations. | no | None built in | MIT | active |
| [SvelteKit service workers](https://github.com/sveltejs/kit) | Build-integrated worker entry point with access to generated asset lists. | no | None built in | MIT | active |
| [Vite PWA](https://github.com/vite-pwa/vite-plugin-pwa) | Vite plugin for manifest generation, precaching and service worker registration. | no | None built in | MIT | active |
| [Web App Manifest](https://www.w3.org/TR/appmanifest/) | Specification for web app installation metadata, scope and presentation. | n/a | No replication | W3C Software and Document License | active |
| [Workbox](https://github.com/GoogleChrome/workbox) | Service worker libraries for precaching, routing, runtime caching and failed-request replay. | no | Optional request replay | MIT | active |

<a id="background-sync"></a>

## Background sync

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Android WorkManager](https://github.com/androidx/androidx/tree/androidx-main/work) | Persistent Android work scheduling with network constraints and retry policies. | no | Scheduling only | Apache-2.0 | active |
| [Apple BackgroundTasks](https://developer.apple.com/documentation/backgroundtasks) | Platform guide for scheduling and handling iOS background tasks, including expiration. | n/a | Scheduling only | unknown | active |
| [Background Sync API](https://wicg.github.io/background-sync/spec/) | Draft API for requesting a one-off service worker event when connectivity returns. | n/a | Scheduling only | W3C Community CLA | beta |
| [Capacitor Background Runner](https://github.com/ionic-team/capacitor-background-runner) | Runs event-based JavaScript work outside a Capacitor webview, subject to OS limits. | no | Scheduling only | MIT | active |
| [Expo BackgroundTask](https://github.com/expo/expo/tree/main/packages/expo-background-task) | Deferrable React Native tasks using WorkManager and BGTaskScheduler. | no | Scheduling only | MIT | active |
| [Flutter Workmanager](https://github.com/fluttercommunity/flutter_workmanager) | Flutter plugin for OS-scheduled Dart background work on mobile. | no | Scheduling only | MIT | active |
| [Periodic Background Sync API](https://wicg.github.io/background-sync/spec/PeriodicBackgroundSync-index.html) | Draft API for opportunistic periodic refresh; availability and timing are browser-controlled. | n/a | Scheduling only | W3C Community CLA | beta |
| [React Native NetInfo](https://github.com/react-native-netinfo/react-native-netinfo) | Connection and reachability signals for triggering foreground retries; not a queue. | no | Connectivity signals | MIT | active |
| [react-native-background-fetch](https://github.com/transistorsoft/react-native-background-fetch) | Background fetch callbacks on iOS and Android; delivery is best-effort. | no | Scheduling only | MIT | active |
| [TanStack Query](https://github.com/TanStack/query) | Paused mutations can be persisted and resumed with a persister and default mutation function. | no | API mutations / retry | MIT | active |
| [urql Graphcache](https://github.com/urql-graphql/urql) | Normalized GraphQL cache with optional storage-backed offlineExchange. | no | GraphQL mutations | MIT | active |

<a id="file-sync"></a>

## File sync

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [DataLad](https://github.com/datalad/datalad) | Versioned datasets using Git and git-annex; retrieve file content on demand. | no | Git / annex | MIT | active |
| [git-annex](https://git-annex.branchable.com/) | Git-based file tracking with explicit control over which replicas hold the actual content. | no | Git metadata / content | AGPL-3.0-or-later | active |
| [Mutagen](https://github.com/mutagen-io/mutagen) | Continuous file sync between local and remote development environments. | no | Configurable file sync | MIT + SSPL-1.0 | active |
| [Nextcloud Desktop](https://github.com/nextcloud/desktop) | Keeps selected folders on desktop devices in sync with a Nextcloud server. | no | Server/client folders | GPL-2.0-or-later | active |
| [OneDrive Client for Linux](https://github.com/abraunegg/onedrive) | Unofficial OneDrive client with one- and two-way modes on Linux and BSD. | no | Cloud files | GPL-3.0 | active |
| [ownCloud Desktop](https://github.com/owncloud/client) | Synchronizes local folders with ownCloud Infinite Scale. | no | Server/client folders | GPL-2.0-or-later | active |
| [rclone](https://github.com/rclone/rclone) | Copy or mirror files across cloud backends; separate bisync mode. | no | One-way / bisync | MIT | active |
| [rsync](https://github.com/RsyncProject/rsync) | Delta-based file transfer for mirroring and backups, not automatic two-way merge. | no | One-way | GPL-3.0-or-later | active |
| [Seafile Desktop](https://github.com/haiwen/seafile-client) | Desktop client for syncing Seafile libraries. | no | Server/client files | Apache-2.0 | active |
| [Syncthing](https://github.com/syncthing/syncthing) | Peer-to-peer folder replication with conflict copies for competing edits. | no | P2P files | MPL-2.0 | active |
| [Unison](https://github.com/bcpierce00/unison) | Two-way directory sync with explicit detection of conflicting edits. | no | Two-way (SSH/local) | GPL-3.0 | active |

<a id="object-storage"></a>

## Object storage & blob transfer

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Apache OpenDAL](https://github.com/apache/opendal) | Common file and object-storage API across local and remote services. | no | Storage adapter | Apache-2.0 | active |
| [Ceph Object Gateway](https://github.com/ceph/ceph) | S3 and Swift gateway backed by a Ceph storage cluster. | no | Cluster replication | LGPL-2.1 / LGPL-3.0 + others | active |
| [Garage](https://github.com/deuxfleurs-org/garage) | Self-hosted S3-compatible storage for geographically spread small clusters. | no | Cluster replication | AGPL-3.0 | active |
| [Litestream](https://github.com/benbjohnson/litestream) | Incremental SQLite disaster recovery to local or remote storage; not multi-writer sync. | no | Backup replication | Apache-2.0 | beta |
| [OpenStack Swift](https://github.com/openstack/swift) | Distributed REST object storage; useful for attachment and backup backends. | no | Storage backend | Apache-2.0 | active |
| [Rust object_store](https://github.com/apache/arrow-rs-object-store) | Async Rust crate for local files, memory and cloud object-store APIs. | no | Storage adapter | Apache-2.0 | active |
| [RustFS](https://github.com/rustfs/rustfs) | Rust object storage server with S3-compatible operations. | no | Storage backend | Apache-2.0 | active |
| [S3Proxy](https://github.com/gaul/s3proxy) | Translates S3 requests to other storage backends. | no | Gateway only | Apache-2.0 | active |
| [SeaweedFS](https://github.com/seaweedfs/seaweedfs) | Distributed file and object storage with an S3 endpoint. | no | Storage backend | Apache-2.0 | active |
| [tusd](https://github.com/tus/tusd) | Reference tus server for HTTP uploads that resume after interruption. | no | Resumable upload | MIT | active |
| [Versity S3 Gateway](https://github.com/versity/versitygw) | S3 translation gateway for existing storage backends. | no | Gateway only | Apache-2.0 | active |

<a id="security-encryption"></a>

## Security & encryption

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [age](https://github.com/FiloSottile/age) | File encryption tool and Go library; useful for export and backup archives. | n/a | Encrypted files | BSD-3-Clause | active |
| [Cryptomator](https://github.com/cryptomator/cryptomator) | Client-side file vault for folders synchronized by external storage services. | n/a | Encrypted vault | GPL-3.0 | active |
| [gocryptfs](https://github.com/rfjakob/gocryptfs) | Encrypted overlay filesystem for local files and encrypted remote copies. | n/a | Encrypted filesystem | MIT | active |
| [libsignal](https://github.com/signalapp/libsignal) | Signal protocol implementation; useful reference, external use explicitly unsupported. | n/a | E2EE reference | AGPL-3.0 | active |
| [libsodium](https://github.com/jedisct1/libsodium) | Portable cryptographic library for authenticated encryption, signatures and password hashing. | n/a | Crypto primitives | ISC | active |
| [noble-ciphers](https://github.com/paulmillr/noble-ciphers) | JavaScript implementation of AES, ChaCha and related symmetric ciphers. | n/a | Crypto primitives | MIT | active |
| [OpenMLS](https://github.com/openmls/openmls) | Rust implementation of MLS for asynchronous group message encryption. | n/a | E2EE building block | MIT | active |
| [rustls](https://github.com/rustls/rustls) | TLS implementation in Rust for protecting connections, not data at rest. | n/a | Transport TLS | Apache-2.0 OR MIT OR ISC | active |
| [SQLCipher](https://github.com/sqlcipher/sqlcipher) | SQLite fork with encrypted database pages and integrity checks. | n/a | Local at rest | BSD-3-Clause | active |
| [Tink Java](https://github.com/tink-crypto/tink-java) | High-level crypto APIs with keysets, useful for encrypted local data and messages. | n/a | Crypto toolkit | Apache-2.0 | active |
| [vodozemac](https://github.com/matrix-org/vodozemac) | Rust implementation of Matrix Olm and Megolm cryptographic protocols. | n/a | E2EE building block | Apache-2.0 | active |

<a id="identity-authorization"></a>

## Identity & authorization

| Name | Description | CRDT | Sync | License | Status |
| --- | --- | --- | --- | --- | --- |
| [Cerbos](https://github.com/cerbos/cerbos) | Self-hosted policy decision point for resource and principal permissions. | n/a | Policy service | Apache-2.0 | active |
| [DID Core 1.0](https://www.w3.org/TR/2022/REC-did-core-20220719/) | W3C Recommendation for decentralized identifiers and DID documents; resolution is method-specific. | n/a | Identity specification | W3C Software and Document (2015) | active |
| [did-jwt](https://github.com/decentralized-identity/did-jwt) | Sign and verify JWTs using DID-resolved public keys; connectivity depends on the DID method. | n/a | DID verification | Apache-2.0 | active |
| [Eclipse Biscuit](https://github.com/eclipse-biscuit/biscuit) | Authorization token specification with offline attenuation and public-key verification. | n/a | Capability spec | Apache-2.0 | active |
| [Keycloak](https://github.com/keycloak/keycloak) | Self-hosted identity provider for login and token issuance. | n/a | Identity server | Apache-2.0 | active |
| [Open Policy Agent](https://github.com/open-policy-agent/opa) | General-purpose Rego policy engine; supported policies can be compiled to Wasm. | n/a | Policy evaluation | Apache-2.0 | active |
| [OpenFGA](https://github.com/openfga/openfga) | Relationship-based authorization service for server-side access decisions. | n/a | Authorization server | Apache-2.0 | active |
| [SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn) | Browser and server packages for WebAuthn registration and authentication. | n/a | Client / RP server | MIT | active |
| [SpiceDB](https://github.com/authzed/spicedb) | Relationship and permission database inspired by Zanzibar. | n/a | Authorization server | Apache-2.0 | active |
| [UCAN specification](https://github.com/ucan-wg/spec) | Delegable, publicly verifiable capabilities; includes revocation and invocation specifications. | n/a | Capability spec | Community Specification License 1.0 | active |
| [ucanto](https://github.com/storacha/ucanto) | UCAN-based RPC toolkit for defining capabilities, validating proofs and executing invocations. | n/a | Capability RPC | Apache-2.0 AND MIT | active |

## Contributing

Found something missing or misleading? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs in either English or Russian are welcome.

## License

The catalogue's original material is dedicated to the public domain under [CC0 1.0](LICENSE). Third-party projects retain their own licenses.

The point is to spend less time digging through bookmarks and more time building offline-capable software.
