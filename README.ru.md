# Awesome Local-First

[English](README.md) · **Русский**

[![Catalogue validation](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml/badge.svg)](https://github.com/Onmaynec/awesome-local-first/actions/workflows/validate.yml)
[![License: CC0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Курируемый каталог инструментов и материалов по local-first и offline-first разработке.

Данные на устройстве должны оставаться полезными без сети. Синхронизация — не обязательное условие для работы. Здесь можно сравнить подходы, а не только собрать закладки: у каждой записи есть сведения о конфликтах, синхронизации, лицензии и состоянии проекта.

**181 записей · 18 категорий.**

## Содержание

- [CRDT-библиотеки](#crdt-libraries) (8)
- [Движки синхронизации БД](#sync-engines) (8)
- [Full-stack фреймворки](#full-stack-frameworks) (8)
- [Локальные базы данных](#local-databases) (9)
- [P2P и сети](#p2p-networking) (9)
- [Хранение и сохранность данных](#storage-persistence) (11)
- [Приложения](#applications) (10)
- [Инструменты разработчика](#developer-tools) (8)
- [Редакторы форматированного текста](#rich-text-editors) (11)
- [Компоненты совместной работы](#collaborative-ui) (11)
- [Мобильная разработка](#mobile) (11)
- [Настольная разработка](#desktop) (11)
- [Service Workers и PWA](#service-workers-pwa) (11)
- [Фоновая синхронизация](#background-sync) (11)
- [Синхронизация файлов](#file-sync) (11)
- [Объектные хранилища и передача данных](#object-storage) (11)
- [Безопасность и шифрование](#security-encryption) (11)
- [Идентификация и авторизация](#identity-authorization) (11)
- [Сравнение движков](docs/comparison.ru.md)
- [Шаблоны offline-first](docs/offline-patterns.ru.md)
- [Как дополнить каталог](CONTRIBUTING.md#ru)
- [План развития](ROADMAP.md)

## Обозначения

**CRDT:** yes — встроены, no — не предусмотрены, optional — отдельная интеграция, unknown — не подтверждено, n/a — неприменимо.

**Sync:** модель синхронизации, а не гарантия полноценной офлайн-работы. Лицензия относится к указанному репозиторию или компоненту; сервисы могут иметь другие условия.

**Status:** active — недавняя активность или актуальный материал, beta — экспериментальная стадия или черновик, stale — у проекта не было push более 365 дней, archived — архивирован, dead — ссылка возвращает 404/410. Это ориентиры, не оценка качества.

Источники метаданных доступны в [JSON](data/entries.json). Неизвестные данные обозначаются как unknown.

<a id="crdt-libraries"></a>

## CRDT-библиотеки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | Совместно редактируемые JSON-подобные документы с автоматическим слиянием. | yes | Протокол синхронизации; транспорт отдельно | MIT | active |
| [Collabs](https://github.com/composablesys/collabs) | Композиция совместно редактируемых структур данных в TypeScript. | yes | Своя сеть | Apache-2.0 | stale |
| [Diamond Types](https://github.com/josephg/diamond-types) | Экспериментальная Rust-библиотека для совместного редактирования текста. | yes | Транспорт отдельно | ISC | beta |
| [json-joy](https://github.com/streamich/json-joy) | Реализация JSON CRDT и инструменты редактирования. | yes | Транспорт отдельно | AGPL-3.0-only (json-joy package) | active |
| [Loro](https://github.com/loro-dev/loro) | CRDT для совместной работы с JSON, текстом и историей версий. | yes | Транспорт отдельно | MIT | active |
| [Rust CRDT](https://github.com/rust-crdt/rust-crdt) | Сериализуемые CRDT-примитивы Rust: множества, регистры, счётчики. | yes | Транспорт отдельно | Apache-2.0 | stale |
| [Yjs](https://github.com/yjs/yjs) | Общие типы для текста, массивов и словарей; много интеграций с редакторами. | yes | Провайдеры / P2P | MIT | active |
| [Yrs](https://github.com/y-crdt/y-crdt) | Реализация Yjs на Rust с привязками для других языков. | yes | Провайдеры / свой транспорт | MIT | active |

<a id="sync-engines"></a>

## Движки синхронизации БД

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache CouchDB](https://github.com/apache/couchdb) | Документная JSON-БД с репликацией между независимыми узлами. | no | HTTP-репликация | Apache-2.0 | active |
| [Couchbase Sync Gateway](https://github.com/couchbase/sync_gateway) | Синхронизация и управление доступом для клиентов Couchbase Lite. | no | Клиент/сервер | Mixed incl. BUSL-1.1 | active |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | Расширяет SQLite реплицируемыми таблицами для нескольких авторов. | yes | Транспорт отдельно | MIT | active |
| [Electric](https://github.com/neondatabase/electric) | Передаёт подмножества данных Postgres клиентам; только чтение. | no | Сервер → клиент (HTTP) | Apache-2.0 | active |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | Синхронизация серверной БД с SQLite и клиентская очередь записи. | no | Сервер + очередь записи | Apache-2.0 (service) | active |
| [RxDB](https://github.com/pubkey/rxdb) | Реактивная клиентская БД с настраиваемой push/pull-репликацией. | optional | Свой сервер / плагины | Apache-2.0 (core) | active |
| [Triplit](https://github.com/aspen-cloud/triplit) | Общая база для сервера и клиента с подписками и слиянием полей. | yes | WebSocket, клиент/сервер | AGPL-3.0 | active |
| [Zero](https://github.com/rocicorp/mono) | Реактивные запросы и серверное согласование; после отключения только чтение. | no | Серверное согласование | Apache-2.0 (repo) | active |

<a id="full-stack-frameworks"></a>

## Full-stack фреймворки

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [DXOS](https://github.com/dxos/dxos) | SDK децентрализованных приложений с графовым хранилищем ECHO и совместной работой. | yes | P2P / WebRTC | FSL-1.1-Apache-2.0 | active |
| [Evolu](https://github.com/evoluhq/evolu) | Слой данных на SQLite с шифрованной репликацией изменений и собственными ретрансляторами. | yes | Шифрованные ретрансляторы | MIT | active |
| [GUN](https://github.com/amark/gun) | Децентрализованный граф данных с офлайн-хранением и модулями идентификации и безопасности. | yes | P2P / узлы-ретрансляторы | Zlib OR MIT OR Apache-2.0 | active |
| [Instant](https://github.com/instantdb/instant) | Реляционные запросы, офлайн-кэширование, оптимистичные изменения, авторизация и presence. | unknown | Клиент/сервер | Apache-2.0 | active |
| [Jazz](https://github.com/garden-co/jazz) | Реляционный слой данных с подключаемым офлайн-клиентом и декларативными правами (2.0 beta). | unknown | Серверное согласование | MIT | beta |
| [LiveStore](https://github.com/livestorejs/livestore) | Реактивное состояние SQLite на основе синхронизируемого журнала событий. | no | Журнал событий / провайдер | Apache-2.0 | beta |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Шифрованный P2P-фреймворк для RDF, форматированного текста и документов; зеркало GitHub. | yes | P2P / брокеры | MIT OR Apache-2.0 | beta |
| [Verdant](https://github.com/a-type/verdant) | Типизированные документы в IndexedDB, опциональный сервер синхронизации и presence. | yes | HTTP / WebSocket | MIT | beta |

<a id="local-databases"></a>

## Локальные базы данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache PouchDB](https://github.com/apache/pouchdb) | Документная БД для офлайн-работы с репликацией CouchDB; в инкубаторе Apache. | no | Репликация CouchDB | Apache-2.0 | active |
| [Dexie.js](https://github.com/dexie/Dexie.js) | Обёртка IndexedDB с реактивными запросами; синхронизация через опциональный Dexie Cloud. | no | Опциональный Dexie Cloud | Apache-2.0 (library) | active |
| [Fireproof](https://github.com/fireproof-storage/fireproof) | Встраиваемая документная БД с Merkle CRDT и шифрованной контентно-адресуемой синхронизацией. | yes | Шлюзы хранилищ | Apache-2.0 | active |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Распределённые журналы, документы и key-value хранилища на Merkle CRDT. | yes | IPFS / libp2p | MIT | active |
| [PGlite](https://github.com/electric-sql/pglite) | PostgreSQL в WebAssembly с опциональным постоянным хранилищем и реактивными запросами. | no | Опциональная доставка чтений Electric | Apache-2.0 (wrapper) | beta |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Локальная объектная БД для JS/TS; community-сборка не включает прекращённый Atlas Device Sync. | no | Нет в community-сборке | Apache-2.0 | active |
| [SQLite](https://sqlite.org/) | Встраиваемый SQL-движок и формат файлов приложения; без встроенной сетевой репликации. | no | Нет; реализуется приложением | Public domain | active |
| [TinyBase](https://github.com/tinyplex/tinybase) | Реактивное хранилище таблиц и ключей с CRDT MergeableStore и адаптерами сохранения. | yes | Синхронизаторы / адаптеры | MIT | active |
| [WatermelonDB](https://github.com/Nozbe/WatermelonDB) | Реактивная БД на основе SQLite для React и React Native; нужен собственный сервер синхронизации. | no | Push/pull API | MIT | active |

<a id="p2p-networking"></a>

## P2P и сети

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Hypercore](https://github.com/holepunchto/hypercore) | Реплицируемые подписанные журналы с добавлением в конец. | no | Репликация журнала | MIT | active |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Поиск узлов и шифрованные соединения через DHT. | n/a | P2P-транспорт | MIT | active |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC-соединения по публичным ключам с обходом NAT. | n/a | Прямое / ретранслятор | MIT OR Apache-2.0 | active |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Комбинируемые транспорты, поиск узлов и мультиплексирование потоков. | n/a | P2P-транспорт | Apache-2.0 OR MIT | active |
| [Kubo (IPFS)](https://github.com/ipfs/kubo) | IPFS-узел на Go для обмена контентно-адресуемыми блоками. | no | P2P / Bitswap | MIT; newer MIT OR Apache-2.0 | active |
| [Nostr NIPs](https://github.com/nostr-protocol/nips) | Спецификации подписанных событий, передаваемых через ретрансляторы. | n/a | Клиент / ретранслятор | Public domain | active |
| [PeerJS](https://github.com/peers/peerjs) | Упрощённый API WebRTC для передачи данных и медиа. | n/a | WebRTC / сигнализация | MIT | active |
| [WebTorrent](https://github.com/webtorrent/webtorrent) | BitTorrent для браузеров (WebRTC) и Node.js. | no | P2P-передача файлов | MIT | active |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Соединяет документы Yjs по WebRTC; нужна сигнализация. | optional | WebRTC-узлы | MIT | stale |

<a id="storage-persistence"></a>

## Хранение и сохранность данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [absurd-sql](https://github.com/jlongster/absurd-sql) | Хранит блоки базы SQLite в IndexedDB. | no | Только локально | MIT | stale |
| [idb](https://github.com/jakearchibald/idb) | API IndexedDB на промисах с поддержкой TypeScript. | no | Только локально | ISC | active |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval) | Небольшое асинхронное key-value хранилище на IndexedDB. | no | Только локально | Apache-2.0 | active |
| [Level](https://github.com/Level/level) | Упорядоченное key-value хранилище для Node.js и браузеров. | no | Только локально | MIT | active |
| [LightningFS](https://github.com/isomorphic-git/lightning-fs) | Файловая система браузера на IndexedDB, полезна с isomorphic-git. | no | Только локально | MIT | active |
| [localForage](https://github.com/localForage/localForage) | Асинхронное хранилище браузера с запасными API. | no | Только локально | Apache-2.0 | stale |
| [MMKV](https://github.com/Tencent/MMKV) | Key-value хранилище на mmap для мобильных и других нативных платформ. | no | Только локально | BSD-3-Clause | active |
| [sql.js](https://github.com/sql-js/sql.js) | SQLite в памяти через WASM; импорт и экспорт файла базы. | no | Ручной экспорт | MIT | active |
| [SQLocal](https://github.com/DallasHoff/sqlocal) | SQLite в веб-воркере с сохранением в OPFS. | no | Локально / между вкладками | MIT | active |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM с JavaScript VFS для хранения в браузере. | no | Только локально | MIT | active |
| [ZenFS](https://github.com/zen-fs/core) | Файловая система в стиле Node.js со сменными бэкендами, включая браузер. | no | Зависит от бэкенда | LGPL-3.0-or-later | active |

<a id="applications"></a>

## Приложения

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Actual Budget](https://github.com/actualbudget/actual) | Личный бюджет с локальной копией данных и синхронизацией через сервер. | yes | Свой сервер; опциональное E2EE | MIT | active |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Рабочее пространство для документов, баз и досок с офлайн-режимом. | yes | Облако / свой сервер | MIT + AFFiNE EE License | active |
| [Anytype (desktop)](https://github.com/anyproto/anytype-ts) | Шифрованное пространство знаний на локальных объектах и any-sync. | yes | P2P / узлы синхронизации | ASAL-1.0 | active |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Рабочее пространство с офлайн-режимом и слоем совместных данных на Yrs. | yes | AppFlowy Cloud / свой сервер | AGPL-3.0 | active |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Доска для набросков с автосохранением в браузере и офлайн-PWA. | unknown | Опциональная совместная работа | MIT | active |
| [Joplin (clients)](https://github.com/laurent22/joplin) | Офлайн-заметки и задачи, несколько способов синхронизации и E2EE. | unknown | Сервер / облачное хранилище | AGPL-3.0-or-later | active |
| [Logseq (DB version)](https://github.com/logseq/logseq) | Аутлайнер и граф знаний; версия с БД и новый RTC экспериментальны. | unknown | RTC (alpha) | AGPL-3.0 | beta |
| [Obsidian](https://github.com/obsidianmd/obsidian-releases) | Локальные хранилища Markdown с опциональной встроенной или внешней синхронизацией. | unknown | Опциональная Sync / файлы | Proprietary | active |
| [SiYuan](https://github.com/siyuan-note/siyuan) | Локальная база знаний с блочными ссылками и снимками данных. | unknown | Опциональная облачная синхронизация | AGPL-3.0 | active |
| [Trilium Notes](https://github.com/TriliumNext/Trilium) | Иерархические заметки и граф знаний; настольный клиент и свой сервер синхронизации. | unknown | Свой сервер синхронизации | AGPL-3.0 | active |

<a id="developer-tools"></a>

## Инструменты разработчика

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) | Настройка сети, диагностика соединений и просмотр ACL пространства. | n/a | Диагностика Any-Sync | MIT | active |
| [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) | Настольный интерфейс для просмотра и редактирования файлов SQLite. | n/a | Локальный просмотр | MPL-2.0 OR GPL-3.0-or-later | active |
| [Loro Inspector](https://github.com/loro-dev/loro-inspector) | Просмотр снимков Loro, истории документа и графа изменений. | n/a | Просмотр документа | MIT | stale |
| [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) | Панель DevTools для просмотра, экспорта и редактирования файлов OPFS. | n/a | Локальный просмотр | MIT | active |
| [SQLite Viewer](https://github.com/inloop/sqlite-viewer) | Просмотр файлов SQLite в браузере. | n/a | Локальный просмотр | Apache-2.0 | stale |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | CLI и Python-библиотека для просмотра, импорта и преобразования данных SQLite. | n/a | Локальный просмотр | Apache-2.0 | active |
| [Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger) | Просмотр содержимого Yjs-документов и состояния присутствия в Y-Sweet. | n/a | Диагностика Y-Sweet | MIT | stale |
| [Yjs Inspector](https://github.com/yjs/yjs-inspector) | Загрузка документа, изучение внутреннего состояния Yjs и экспорт снимка. | n/a | Просмотр документа | MIT | active |

<a id="rich-text-editors"></a>

## Редакторы форматированного текста

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [BlockNote](https://github.com/TypeCellOS/BlockNote) | Блочный редактор React с Yjs, настраиваемыми провайдерами и сохранением. | optional | Провайдеры Yjs | MPL-2.0; XL GPL-3.0 | active |
| [CKEditor 5](https://github.com/ckeditor/ckeditor5) | Редактор структурированных документов; совместная работа — отдельная коммерческая функция. | unknown | Опциональный сервис совместной работы | GPL-2.0-or-later OR commercial | active |
| [Editor.js](https://github.com/codex-team/editor.js) | Блочный редактор с JSON-выводом; сохранение и синхронизацию реализует приложение. | no | На стороне приложения | Apache-2.0 | active |
| [Lexical](https://github.com/meta/lexical) | Расширяемый редактор с интеграцией Yjs для совместных документов. | optional | Интеграция Yjs | MIT | active |
| [Milkdown](https://github.com/Milkdown/milkdown) | WYSIWYG-редактор Markdown с плагинами и опциональным Yjs-адаптером. | optional | Плагин Yjs | MIT | active |
| [Plate](https://github.com/udecode/plate) | Редактор на Slate с Yjs-плагином и опциональным хранением IndexedDB. | optional | Yjs / подключаемые провайдеры | MIT (core) | active |
| [ProseMirror](https://code.haverbeke.berlin/prosemirror/prosemirror) | Редактор со схемами документов; разработка переехала с GitHub. | optional | Сервер шагов / CRDT-адаптеры | MIT | active |
| [Quill](https://github.com/slab/quill) | Редактор на модели Delta, совместимый с адаптером y-quill. | optional | Внешний адаптер | BSD-3-Clause | stale |
| [Remirror](https://github.com/remirror/remirror) | Набор инструментов ProseMirror для React с отдельным расширением Yjs. | optional | Расширение Yjs | MIT | active |
| [Slate](https://github.com/ianstormtaylor/slate) | Фреймворк редактирования на React с вложенной моделью для совместной работы. | optional | Внешний адаптер | MIT | beta |
| [Tiptap](https://github.com/ueberdosis/tiptap) | Headless-редактор на ProseMirror с подключаемой совместной работой через Yjs. | optional | Провайдеры Yjs | MIT | active |

<a id="collaborative-ui"></a>

## Компоненты совместной работы

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Automerge ProseMirror](https://github.com/automerge/automerge-prosemirror) | Beta-адаптер форматированных документов Automerge к схемам ProseMirror. | yes | Транспорт Automerge отдельно | MIT | beta |
| [Liveblocks](https://github.com/liveblocks/liveblocks) | Компоненты совместной работы, присутствие и интеграция Yjs с облачным бэкендом. | optional | Облачный сервис | Apache-2.0; AGPL-3.0-or-later | active |
| [loro-codemirror](https://github.com/loro-dev/loro-codemirror) | Интеграция CodeMirror 6 с Loro, присутствием и отменой действий. | yes | Синхронизация Loro отдельно | MIT | active |
| [loro-prosemirror](https://github.com/loro-dev/loro-prosemirror) | Адаптер ProseMirror для документов Loro и временного состояния курсоров. | yes | Синхронизация Loro отдельно | MIT | active |
| [slate-yjs](https://github.com/slate-yjs/slate-yjs) | Адаптер Slate/Yjs и React-утилиты совместного редактирования. | yes | Провайдер Yjs отдельно | MIT | active |
| [tldraw SDK](https://github.com/tldraw/tldraw) | SDK холста с локальным IndexedDB и отдельным многопользовательским sync. | unknown | Локально / свой сервер | tldraw license | active |
| [y-codemirror.next](https://github.com/yjs/y-codemirror.next) | Адаптер CodeMirror 6 с выделениями, присутствием и поддержкой отмены. | yes | Провайдер Yjs отдельно | MIT | active |
| [y-monaco](https://github.com/yjs/y-monaco) | Адаптер редактора Monaco для общего текста и удалённых выделений. | yes | Провайдер Yjs отдельно | MIT | stale |
| [y-prosemirror](https://github.com/yjs/y-prosemirror) | Связывает документы ProseMirror с Yjs, курсорами и отменой действий. | yes | Провайдер Yjs отдельно | MIT | active |
| [y-protocols](https://github.com/yjs/y-protocols) | Двоичные протоколы синхронизации Yjs и временного присутствия. | optional | Транспорт отдельно | MIT | active |
| [y-quill](https://github.com/yjs/y-quill) | Адаптер Quill к общему Y.Text и опциональному присутствию. | yes | Провайдер Yjs отдельно | MIT | active |

<a id="mobile"></a>

## Мобильная разработка

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Brick Offline First](https://github.com/GetDutchie/brick/tree/main/packages/brick_offline_first) | Единый Dart-репозиторий для SQLite и удалённых источников с политиками запросов. | no | Удалённые источники | MIT | active |
| [Couchbase Lite (iOS/macOS)](https://github.com/couchbase/couchbase-lite-ios) | Документная БД с офлайн-записью и репликацией через Sync Gateway. | no | Sync Gateway | Apache-2.0 | active |
| [Drift](https://github.com/simolus3/drift) | Реактивное хранилище SQLite для Flutter и Dart. | no | Нет встроенной | MIT | active |
| [GRDB.swift](https://github.com/groue/GRDB.swift) | SQLite для Swift: миграции и наблюдение за результатами запросов. | no | Нет встроенной | MIT | active |
| [Hive CE](https://github.com/IO-Design-Team/hive_ce) | Лёгкая key-value база на Dart, продолжение Hive v2. | no | Нет встроенной | BSD-3-Clause; Apache-2.0 | active |
| [ObjectBox (Dart)](https://github.com/objectbox/objectbox-dart) | Встраиваемая объектная БД для Flutter; Sync поставляется отдельно. | unknown | Отдельная коммерческая синхронизация | Apache-2.0; ObjectBox Binary License | active |
| [OP-SQLite](https://github.com/OP-Engineering/op-sqlite) | SQLite для React Native с реактивными запросами и вариантами сборки. | no | Нет встроенной | MIT | active |
| [react-native-mmkv](https://github.com/margelo/react-native-mmkv) | React Native-привязка к синхронному локальному key-value хранилищу MMKV. | no | Нет встроенной | MIT | active |
| [SQLDelight](https://github.com/sqldelight/sqldelight) | Генерирует типобезопасный Kotlin API из SQL и проверяет миграции при сборке. | no | Нет встроенной | Apache-2.0 | active |
| [Store5](https://github.com/MobileNativeFoundation/Store) | Слой данных Kotlin Multiplatform для координации диска, памяти и API. | no | Политики приложения | Apache-2.0 | active |
| [WCDB](https://github.com/Tencent/wcdb) | Кроссплатформенный инструментарий SQLite/SQLCipher от WeChat с ORM. | no | Нет встроенной | BSD-3-Clause | active |

<a id="desktop"></a>

## Настольная разработка

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) | Синхронный Node.js API SQLite с транзакциями и поддержкой рабочих потоков. | no | Нет встроенной | MIT | active |
| [electron-store](https://github.com/sindresorhus/electron-store) | JSON-хранилище небольших настроек и состояния Electron; не документная БД. | no | Нет встроенной | MIT | active |
| [go-sqlite3](https://github.com/mattn/go-sqlite3) | SQLite-драйвер на CGO для стандартного Go database/sql. | no | Нет встроенной | MIT | active |
| [LiteDB](https://github.com/litedb-org/LiteDB) | Встраиваемая документная БД .NET с транзакциями в одном файле. | no | Нет встроенной | MIT | active |
| [lmdb-js](https://github.com/kriszyp/lmdb-js) | Транзакционное LMDB-хранилище структурированных JavaScript-значений. | no | Нет встроенной | MIT; OpenLDAP | active |
| [Microsoft.Data.Sqlite](https://github.com/dotnet/efcore#microsoftdatasqlite) | Провайдер ADO.NET для доступа к локальным файлам SQLite из .NET. | no | Нет встроенной | MIT | active |
| [redb](https://github.com/cberner/redb) | Встраиваемая key-value база на Rust с ACID-транзакциями. | no | Нет встроенной | MIT OR Apache-2.0 | active |
| [rusqlite](https://github.com/rusqlite/rusqlite) | Rust-привязки к SQLite, в том числе со встроенной сборкой движка. | no | Нет встроенной | MIT | active |
| [SQLite JDBC](https://github.com/xerial/sqlite-jdbc) | Java-драйвер SQLite с нативными библиотеками для основных настольных ОС. | no | Нет встроенной | Apache-2.0; BSD-2-Clause | active |
| [SQLite-net](https://github.com/praeclarum/sqlite-net) | Компактная .NET-обёртка SQLite и ORM для мобильных и настольных приложений. | no | Нет встроенной | MIT | active |
| [Tauri SQL plugin](https://github.com/tauri-apps/plugins-workspace/tree/v2/plugins/sql) | Мост к БД через SQLx для Tauri; SQLite используется для локального хранения. | no | Нет встроенной | Apache-2.0 OR MIT | active |

<a id="service-workers-pwa"></a>

## Service Workers и PWA

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Angular Service Worker](https://github.com/angular/angular) | Базовое кеширование Angular; для компонента принимаются только исправления безопасности. | no | Нет встроенной | MIT | active |
| [Nuxt PWA](https://github.com/vite-pwa/nuxt) | PWA-модуль для Nuxt на основе экосистемы Vite PWA. | no | Нет встроенной | MIT | active |
| [pwa-asset-generator](https://github.com/elegantapp/pwa-asset-generator) | Генерирует иконки и заставки; офлайн-хранилище не предоставляет. | no | Нет встроенной | MIT | active |
| [PWABuilder](https://github.com/pwa-builder/PWABuilder) | Инструменты проверки и упаковки устанавливаемых PWA для разных платформ. | no | Нет встроенной | MIT | active |
| [Quasar PWA mode](https://github.com/quasarframework/quasar) | PWA-режим сборки Quasar CLI с настраиваемым service worker. | no | Нет встроенной | MIT | active |
| [Service Workers](https://w3c.github.io/ServiceWorker/) | Спецификация веб-платформы: жизненный цикл worker, fetch-события и доступ к кешу. | n/a | API платформы | W3C Software and Document License | active |
| [Serwist](https://github.com/serwist/serwist) | Инструментарий service worker на основе Workbox с интеграциями для фреймворков. | no | Нет встроенной | MIT | active |
| [SvelteKit service workers](https://github.com/sveltejs/kit) | Встроенная в сборку точка входа service worker со списками ресурсов. | no | Нет встроенной | MIT | active |
| [Vite PWA](https://github.com/vite-pwa/vite-plugin-pwa) | Плагин Vite для манифеста, предкеширования и регистрации service worker. | no | Нет встроенной | MIT | active |
| [Web App Manifest](https://www.w3.org/TR/appmanifest/) | Спецификация метаданных установки веб-приложений, области действия и отображения. | n/a | Нет репликации | W3C Software and Document License | active |
| [Workbox](https://github.com/GoogleChrome/workbox) | Библиотеки service worker для предкеширования, маршрутизации, кеша и повторной отправки запросов. | no | Повтор запросов (опционально) | MIT | active |

<a id="background-sync"></a>

## Фоновая синхронизация

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Android WorkManager](https://github.com/androidx/androidx/tree/androidx-main/work) | Долговременное планирование задач Android с сетевыми ограничениями и повторными попытками. | no | Только планирование | Apache-2.0 | active |
| [Apple BackgroundTasks](https://developer.apple.com/documentation/backgroundtasks) | Руководство по планированию и обработке фоновых задач iOS, включая истечение времени. | n/a | Только планирование | unknown | active |
| [Background Sync API](https://wicg.github.io/background-sync/spec/) | Проект API для одиночного события service worker после восстановления сети. | n/a | Только планирование | W3C Community CLA | beta |
| [Capacitor Background Runner](https://github.com/ionic-team/capacitor-background-runner) | Выполняет событийные JavaScript-задачи вне webview Capacitor с ограничениями ОС. | no | Только планирование | MIT | active |
| [Expo BackgroundTask](https://github.com/expo/expo/tree/main/packages/expo-background-task) | Отложенные задачи React Native через WorkManager и BGTaskScheduler. | no | Только планирование | MIT | active |
| [Flutter Workmanager](https://github.com/fluttercommunity/flutter_workmanager) | Flutter-плагин для фоновых Dart-задач по расписанию мобильной ОС. | no | Только планирование | MIT | active |
| [Periodic Background Sync API](https://wicg.github.io/background-sync/spec/PeriodicBackgroundSync-index.html) | Проект API периодического обновления; доступность и время выполнения определяет браузер. | n/a | Только планирование | W3C Community CLA | beta |
| [React Native NetInfo](https://github.com/react-native-netinfo/react-native-netinfo) | Сигналы соединения и доступности сети для повторов на переднем плане; не очередь. | no | Сигналы соединения | MIT | active |
| [react-native-background-fetch](https://github.com/transistorsoft/react-native-background-fetch) | Фоновые вызовы iOS и Android без гарантий времени доставки. | no | Только планирование | MIT | active |
| [TanStack Query](https://github.com/TanStack/query) | Отложенные мутации можно сохранить и возобновить с persister и функцией мутации по умолчанию. | no | Мутации API / повтор | MIT | active |
| [urql Graphcache](https://github.com/urql-graphql/urql) | Нормализованный GraphQL-кеш с offlineExchange и подключаемым хранилищем. | no | Мутации GraphQL | MIT | active |

<a id="file-sync"></a>

## Синхронизация файлов

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [DataLad](https://github.com/datalad/datalad) | Версионирование наборов данных через Git и git-annex, получение содержимого по запросу. | no | Git / annex | MIT | active |
| [git-annex](https://git-annex.branchable.com/) | Учёт файлов через Git с явным управлением репликами, содержащими данные. | no | Метаданные Git / содержимое | AGPL-3.0-or-later | active |
| [Mutagen](https://github.com/mutagen-io/mutagen) | Непрерывная синхронизация файлов между локальной и удалённой средами разработки. | no | Настраиваемая файловая | MIT + SSPL-1.0 | active |
| [Nextcloud Desktop](https://github.com/nextcloud/desktop) | Синхронизация выбранных папок на компьютерах с сервером Nextcloud. | no | Сервер/клиент | GPL-2.0-or-later | active |
| [OneDrive Client for Linux](https://github.com/abraunegg/onedrive) | Неофициальный клиент OneDrive с одно- и двусторонними режимами для Linux и BSD. | no | Облачные файлы | GPL-3.0 | active |
| [ownCloud Desktop](https://github.com/owncloud/client) | Синхронизация локальных папок с ownCloud Infinite Scale. | no | Сервер/клиент | GPL-2.0-or-later | active |
| [rclone](https://github.com/rclone/rclone) | Копирование и зеркалирование файлов между облачными хранилищами; отдельный режим bisync. | no | Односторонняя / bisync | MIT | active |
| [rsync](https://github.com/RsyncProject/rsync) | Передача файлов по дельтам для зеркалирования и резервных копий, без двустороннего слияния. | no | Односторонняя | GPL-3.0-or-later | active |
| [Seafile Desktop](https://github.com/haiwen/seafile-client) | Настольный клиент синхронизации библиотек Seafile. | no | Сервер/клиент | Apache-2.0 | active |
| [Syncthing](https://github.com/syncthing/syncthing) | P2P-репликация папок с конфликтными копиями при одновременных правках. | no | P2P-файлы | MPL-2.0 | active |
| [Unison](https://github.com/bcpierce00/unison) | Двусторонняя синхронизация каталогов с обнаружением конфликтующих правок. | no | Двусторонняя (SSH/локально) | GPL-3.0 | active |

<a id="object-storage"></a>

## Объектные хранилища и передача данных

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Apache OpenDAL](https://github.com/apache/opendal) | Единый API файловых и объектных хранилищ для локальных и удалённых сервисов. | no | Адаптер хранения | Apache-2.0 | active |
| [Ceph Object Gateway](https://github.com/ceph/ceph) | Шлюз S3 и Swift поверх кластера хранения Ceph. | no | Репликация кластера | LGPL-2.1 / LGPL-3.0 + others | active |
| [Garage](https://github.com/deuxfleurs-org/garage) | Самостоятельно развёртываемое S3-хранилище для небольших географически распределённых кластеров. | no | Репликация кластера | AGPL-3.0 | active |
| [Litestream](https://github.com/benbjohnson/litestream) | Инкрементальное резервирование SQLite в локальное или удалённое хранилище; не multi-writer sync. | no | Репликация копии | Apache-2.0 | beta |
| [OpenStack Swift](https://github.com/openstack/swift) | Распределённое REST-хранилище объектов для вложений и резервных копий. | no | Бэкенд хранения | Apache-2.0 | active |
| [Rust object_store](https://github.com/apache/arrow-rs-object-store) | Асинхронный Rust-крейт для локальных файлов, памяти и облачных объектных API. | no | Адаптер хранения | Apache-2.0 | active |
| [RustFS](https://github.com/rustfs/rustfs) | Сервер объектного хранения на Rust с S3-совместимыми операциями. | no | Бэкенд хранения | Apache-2.0 | active |
| [S3Proxy](https://github.com/gaul/s3proxy) | Преобразует запросы S3 для других бэкендов хранения. | no | Только шлюз | Apache-2.0 | active |
| [SeaweedFS](https://github.com/seaweedfs/seaweedfs) | Распределённое файловое и объектное хранилище с S3-интерфейсом. | no | Бэкенд хранения | Apache-2.0 | active |
| [tusd](https://github.com/tus/tusd) | Эталонный сервер tus для HTTP-загрузок с продолжением после обрыва. | no | Возобновляемая загрузка | MIT | active |
| [Versity S3 Gateway](https://github.com/versity/versitygw) | Шлюз преобразования запросов S3 для существующих хранилищ. | no | Только шлюз | Apache-2.0 | active |

<a id="security-encryption"></a>

## Безопасность и шифрование

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [age](https://github.com/FiloSottile/age) | Утилита и Go-библиотека шифрования файлов, в том числе экспортов и бэкапов. | n/a | Шифрованные файлы | BSD-3-Clause | active |
| [Cryptomator](https://github.com/cryptomator/cryptomator) | Клиентское зашифрованное хранилище для папок, синхронизируемых внешними сервисами. | n/a | Шифрованное хранилище | GPL-3.0 | active |
| [gocryptfs](https://github.com/rfjakob/gocryptfs) | Шифрующая файловая система поверх локальных файлов и зашифрованных удалённых копий. | n/a | Шифрованная ФС | MIT | active |
| [libsignal](https://github.com/signalapp/libsignal) | Реализация протокола Signal; полезный пример, использование вне Signal не поддерживается. | n/a | Пример E2EE | AGPL-3.0 | active |
| [libsodium](https://github.com/jedisct1/libsodium) | Переносимая криптобиблиотека для аутентифицированного шифрования, подписей и хеширования паролей. | n/a | Криптопримитивы | ISC | active |
| [noble-ciphers](https://github.com/paulmillr/noble-ciphers) | Реализация AES, ChaCha и других симметричных шифров на JavaScript. | n/a | Криптопримитивы | MIT | active |
| [OpenMLS](https://github.com/openmls/openmls) | Rust-реализация MLS для асинхронного шифрования групповых сообщений. | n/a | Компонент E2EE | MIT | active |
| [rustls](https://github.com/rustls/rustls) | TLS на Rust для защиты соединений, а не данных на диске. | n/a | Транспорт TLS | Apache-2.0 OR MIT OR ISC | active |
| [SQLCipher](https://github.com/sqlcipher/sqlcipher) | Форк SQLite с шифрованием страниц базы и проверкой целостности. | n/a | Локально, на диске | BSD-3-Clause | active |
| [Tink Java](https://github.com/tink-crypto/tink-java) | Высокоуровневые криптографические API и наборы ключей для данных устройства и сообщений. | n/a | Криптоинструментарий | Apache-2.0 | active |
| [vodozemac](https://github.com/matrix-org/vodozemac) | Rust-реализация криптографических протоколов Matrix Olm и Megolm. | n/a | Компонент E2EE | Apache-2.0 | active |

<a id="identity-authorization"></a>

## Идентификация и авторизация

| Название | Описание | CRDT | Sync | Лицензия | Статус |
| --- | --- | --- | --- | --- | --- |
| [Cerbos](https://github.com/cerbos/cerbos) | Самостоятельно развёртываемый движок политик доступа субъектов к ресурсам. | n/a | Сервис политик | Apache-2.0 | active |
| [DID Core 1.0](https://www.w3.org/TR/2022/REC-did-core-20220719/) | Рекомендация W3C по децентрализованным идентификаторам и DID-документам; разрешение зависит от метода. | n/a | Спецификация идентификации | W3C Software and Document (2015) | active |
| [did-jwt](https://github.com/decentralized-identity/did-jwt) | Подпись и проверка JWT с публичными ключами из DID; потребность в сети зависит от DID-метода. | n/a | Проверка DID | Apache-2.0 | active |
| [Eclipse Biscuit](https://github.com/eclipse-biscuit/biscuit) | Спецификация токенов авторизации с офлайн-сужением полномочий и проверкой открытым ключом. | n/a | Спецификация полномочий | Apache-2.0 | active |
| [Keycloak](https://github.com/keycloak/keycloak) | Самостоятельно развёртываемый провайдер идентификации, входа и выпуска токенов. | n/a | Сервер идентификации | Apache-2.0 | active |
| [Open Policy Agent](https://github.com/open-policy-agent/opa) | Универсальный движок политик Rego; поддерживаемые политики компилируются в Wasm. | n/a | Выполнение политик | Apache-2.0 | active |
| [OpenFGA](https://github.com/openfga/openfga) | Сервис авторизации на основе отношений для серверной проверки доступа. | n/a | Сервер авторизации | Apache-2.0 | active |
| [SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn) | Браузерные и серверные пакеты регистрации и аутентификации WebAuthn. | n/a | Клиент / RP-сервер | MIT | active |
| [SpiceDB](https://github.com/authzed/spicedb) | База отношений и разрешений по модели Zanzibar. | n/a | Сервер авторизации | Apache-2.0 | active |
| [UCAN specification](https://github.com/ucan-wg/spec) | Делегируемые публично проверяемые полномочия; спецификации отзыва и вызова. | n/a | Спецификация полномочий | Community Specification License 1.0 | active |
| [ucanto](https://github.com/storacha/ucanto) | RPC-инструментарий UCAN для описания полномочий, проверки доказательств и вызовов. | n/a | RPC полномочий | Apache-2.0 AND MIT | active |

## Участие

Предложите ссылку или исправление — см. [правила](CONTRIBUTING.md#ru). PR на русском или английском приветствуются.

## Лицензия

Содержимое каталога доступно по [CC0 1.0](LICENSE). Условия лицензирования сторонних проектов не меняются.

Хочется, чтобы выбирать архитектуру было проще, чем искать её по закладкам.
