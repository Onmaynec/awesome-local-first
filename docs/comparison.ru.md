# Сравнение подходов к синхронизации

[English](comparison.md) · [Каталог](../README.ru.md)

Движок доставки изменений, реплицируемая база и CRDT-библиотека решают разные части задачи.
При выборе определите судьбу офлайн-записи: где она сохраняется, как передаётся,
кто разрешает конфликты.

## Репликация и синхронизация баз данных

| Движок | Локальные данные | Запись без сети | Конфликты | Транспорт / сервер |
| --- | --- | --- | --- | --- |
| [Electric](https://electric.ax/docs/sync/) | Подмножества Postgres | Не предоставляется движком чтения | Отдельный механизм записи приложения | HTTP Shapes; Postgres |
| [PowerSync](https://github.com/powersync-ja/powersync-service) | SQLite | Клиентская очередь | Политика сервера / приложения | PowerSync и поддерживаемая БД |
| [cr-sqlite](https://github.com/vlcn-io/cr-sqlite) | SQLite | Локальные изменения SQLite | Реплицируемые таблицы | Собственный транспорт |
| [Triplit](https://github.com/aspen-cloud/triplit) | Подключаемое хранилище | Да | CRDT, слияние на уровне полей | Сервер Triplit / WebSocket |
| [Zero](https://zero.rocicorp.dev/docs/connection) | Синхронизированные запросы | После отключения запрещена; очередь при кратком восстановлении связи | Серверное согласование | Zero cache + сервер приложения |
| [CouchDB](https://github.com/apache/couchdb) | Документы независимых экземпляров БД | Да, в локальном экземпляре | Конфликты ревизий | HTTP-репликация |
| [RxDB](https://rxdb.info/replication.html) | Локальное документное хранилище | Да | Обработчик конфликтов; опциональный CRDT | Адаптер или собственный push/pull |
| [Sync Gateway](https://github.com/couchbase/sync_gateway) | Couchbase Lite | Локальная клиентская БД | Политика конфликтов компонентов | Sync Gateway / Couchbase Server |

Не все движки — готовая local-first архитектура. Electric отвечает за доставку данных:
стратегию записи нужно реализовать отдельно. Zero документирует ограничения офлайн-режима.

## CRDT-компоненты

| Библиотека | Модель данных | Что потребуется дополнительно |
| --- | --- | --- |
| [Automerge](https://github.com/automerge/automerge) | JSON-подобный документ | Хранение, транспорт, идентификация |
| [Yjs](https://github.com/yjs/yjs) | Общие типы (текст, словари, массивы) | Провайдер и сохранение |
| [Loro](https://github.com/loro-dev/loro) | JSON, текст, история | Слой синхронизации и хранения |
| [Yrs](https://github.com/y-crdt/y-crdt) | Совместимые с Yjs типы на Rust | Привязки и транспорт для платформы |
| [Diamond Types](https://github.com/josephg/diamond-types) | Совместное редактирование текста | Хранение, связь; экспериментальная стадия |

CRDT обеспечивает сходимость структуры данных. Бизнес-ограничения,
конфиденциальность и смысловые конфликты остаются задачей приложения.

## Фреймворки приложений

| Фреймворк | Данные клиента | Запись без сети | Синхронизация / разрешение конфликтов |
| --- | --- | --- | --- |
| [Jazz 2.0](https://jazz.tools/docs/setup/web-client/local-first-client) | Локальная реплика при включении | Да, в режиме local-first | Фоновая отправка; авторизация и согласование на сервере |
| [Evolu](https://www.evolu.dev/docs/relay) | SQLite | Да | CRDT-изменения через шифрованные ретрансляторы; прямой P2P в планах |
| [DXOS](https://dxos.org/echo/) | Графовое хранилище ECHO | Да | P2P-репликация CRDT |
| [Verdant](https://verdant.dev/docs/intro) | Документы IndexedDB | Да | Опциональный сервер, HTTP и WebSocket, метаданные CRDT |
| [LiveStore](https://github.com/livestorejs/livestore) | Реактивная проекция SQLite | Да | Журнал событий, провайдер синхронизации, настраиваемое слияние |
| [Instant](https://github.com/instantdb/instant) | Кэш клиента | Оптимистичные изменения; проверяйте сохранность после перезапуска | Серверная синхронизация и откат |
| [NextGraph](https://github.com/nextgraph-org/nextgraph-rs) | Связанные локальные репозитории | Offline-first (alpha) | Шифрованная P2P-репликация и CRDT |
| [GUN](https://gun.eco/docs/Introduction) | Локальный граф данных | Да, для сохранённых данных графа | Репликация между узлами и разрешение конфликтов |

Тонкий клиент Jazz не является офлайн-БД; локальная запись может быть отклонена
сервером после восстановления связи. DXOS использует source-available лицензию
FSL-1.1-Apache-2.0, а не неограниченную Apache-2.0. Проверьте условия
[лицензии](https://github.com/dxos/dxos/blob/main/LICENSE) для вашего сценария.

## Локальные базы данных и хранилища

| База данных | Модель / хранение | Репликация | Разрешение конфликтов |
| --- | --- | --- | --- |
| [SQLite](https://sqlite.org/) | Реляционная, локальный файл | Отдельный слой приложения | Локальные транзакции; удалённое слияние реализуется приложением |
| [PGlite](https://pglite.dev/docs/sync) | Встраиваемый Postgres / WASM, опциональное хранение | Расширение Electric для чтения (alpha) | Локальные транзакции; для серверной записи нужен отдельный путь |
| [Apache PouchDB](https://pouchdb.apache.org/guides/conflicts.html) | Документы в браузере или Node | Репликация CouchDB | Конфликты ревизий; приложение может изучить конкурирующие версии |
| [TinyBase](https://tinybase.org/guides/synchronization/using-a-mergeablestore/) | Реактивные таблицы и значения, адаптеры сохранения | Синхронизатор | CRDT MergeableStore; нужен совместимый адаптер |
| [WatermelonDB](https://watermelondb.dev/docs/Implementation/SyncImpl) | Реактивные реляционные данные | Pull и push через свой сервер | По умолчанию локальные изменения имеют приоритет на уровне столбцов |
| [Fireproof](https://use-fireproof.com/docs/architecture/core/) | Журнал документов, шифрованные контентно-адресуемые блоки | Шлюзы хранилищ | Merkle CRDT |
| [Dexie.js](https://github.com/dexie/Dexie.js) | IndexedDB | Опциональный Dexie Cloud | Зависит от выбранного слоя синхронизации |
| [Realm JS (community)](https://github.com/realm/realm-js/tree/community) | Локальная объектная БД | Без встроенного Device Sync | Реализуется приложением |
| [OrbitDB](https://github.com/orbitdb/orbitdb) | Журнал событий, документы, key-value | IPFS и libp2p | Журнал операций Merkle CRDT |

Локальная БД полезна и без сети. Обязательно проверяйте сохранение: экземпляр
PGlite в памяти или хранилище TinyBase без соответствующего адаптера не переживёт
перезапуск. В community-сборке Realm нет прекращённого сервиса Atlas Device Sync.

## Сеть и поиск узлов

| Компонент | Сетевая модель | Что остаётся приложению |
| --- | --- | --- |
| [js-libp2p](https://github.com/libp2p/js-libp2p) | Настраиваемые транспорты и поиск узлов | Протокол репликации и постоянное хранение |
| [Hyperswarm](https://github.com/holepunchto/hyperswarm) | Поиск через DHT, шифрованные соединения | Обмен данными и авторизация |
| [Iroh](https://github.com/n0-computer/iroh) | QUIC, прямое соединение или ретранслятор | Протокол приложения и локальное хранение |
| [Kubo](https://github.com/ipfs/kubo) | Контентно-адресуемые блоки IPFS | Закрепление блоков, доступность, слияние изменений |
| [Nostr](https://github.com/nostr-protocol/nips/blob/master/01.md) | Подписанные события через ретрансляторы | Локальный кэш, выбор ретрансляторов, семантика приложения |
| [y-webrtc](https://github.com/yjs/y-webrtc) | Обновления Yjs через WebRTC и сигнализацию | Сохранение Yjs; проверка активности проекта |

Прямое соединение не гарантировано за NAT или строгим межсетевым экраном.
Проверьте работу при недоступном ретрансляторе и после отключения всех узлов.
Контентная адресация подтверждает идентичность блока, но не его доступность.

## Сохранение данных в браузере и на устройстве

| Компонент | Хранение | Что проверить |
| --- | --- | --- |
| [wa-sqlite](https://github.com/rhashimoto/wa-sqlite) | SQLite WASM со сменными VFS | Совместимость, транзакции и блокировки выбранной VFS |
| [SQLocal](https://sqlocal.dev/guide/introduction) | SQLite / OPFS | Поддержку воркеров и браузеров, доступ из нескольких вкладок |
| [sql.js](https://github.com/sql-js/sql.js) | SQLite в памяти | Явный экспорт и повторный импорт для постоянного хранения |
| [idb](https://github.com/jakearchibald/idb) | IndexedDB | Миграции схемы, время жизни транзакций |
| [ZenFS](https://github.com/zen-fs/core) | Файловая система со сменными бэкендами | Требования браузерного адаптера и фактическую сохранность |
| [MMKV](https://github.com/Tencent/MMKV) | Нативное key-value хранилище на mmap | Многопроцессный доступ и резервное копирование на целевой платформе |

Эти хранилища сами по себе не реплицируют записи между устройствами.
У браузерного хранилища есть квоты и риск вытеснения данных. Проверяйте перезапуск, работу
из нескольких вкладок и восстановление после сбоя записи. У старых адаптеров вроде
absurd-sql и localForage учитывайте состояние поддержки, не считая их заведомо сломанными.

## Local-first приложения на практике

| Приложение | Локальные данные | Синхронизация | На что обратить внимание |
| --- | --- | --- | --- |
| [Obsidian](https://obsidian.md/help/Files%2Band%2Bfolders/How%2BObsidian%2Bstores%2Bdata) | Файлы Markdown в папке | Опциональная Sync или файловая синхронизация | Настройки и плагины отдельно от заметок; приложение закрытое |
| [Logseq (DB)](https://github.com/logseq/logseq) | Локальный граф в БД | Экспериментальная RTC | Версия с БД в beta; делайте резервные копии |
| [Anytype](https://github.com/anyproto/anytype-ts) | Локальные шифрованные объекты | P2P и узлы синхронизации | Сохраните данные для восстановления и проверьте экспорт; source-available |
| [Joplin](https://github.com/laurent22/joplin) | Локальные заметки и вложения | Опциональная синхронизация с E2EE | Лицензии клиента и сервера различаются; проверьте конфликты |
| [Actual Budget](https://actualbudget.org/docs/getting-started/sync/) | Локальные данные бюджета | Выбранный сервер Actual; опциональное E2EE | Шифрование синхронизации не шифрует локальный диск; нужны резервные копии |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | Локальные данные рабочего пространства | Опциональный сервер совместной работы | Серверные и нативные компоненты имеют отдельные условия |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | Автосохранение в браузере; офлайн-PWA | Опциональная совместная работа | Экспортируйте важные рисунки, не полагаясь только на браузер |

Область действия лицензии важна: [Obsidian](https://obsidian.md/license) — не
открытый исходный код; ссылка в каталоге ведёт к репозиторию выпусков, а не приложения.
[Anytype desktop](https://github.com/anyproto/anytype-ts/blob/develop/LICENSE.md)
использует ASAL-1.0, [AFFiNE](https://github.com/toeverything/AFFiNE/blob/canary/LICENSE)
сочетает условия MIT и EE, а у [Joplin](https://github.com/laurent22/joplin/blob/dev/LICENSE)
есть отдельные лицензии для некоторых директорий.

## Диагностика local-first приложения

| Симптом | Инструмент или отправная точка |
| --- | --- |
| Реплики Yjs расходятся или общий тип выглядит неверно | [Yjs Inspector](https://github.com/yjs/yjs-inspector) для изучения состояния и снимков |
| Нужно объяснить неожиданное слияние в Loro | [Loro Inspector](https://github.com/loro-dev/loro-inspector) для истории и графа изменений |
| Некорректное состояние документа или присутствия в Y-Sweet | [Исходники Y-Sweet debugger](https://github.com/jamsocket/y-sweet/tree/main/debugger); старая документация перенаправляет |
| После перезапуска пропали данные SQLite | [OPFS Explorer](https://github.com/hasanbayatme/opfs-explorer) для проверки файлов; откройте экспортированную копию в [DB Browser for SQLite](https://github.com/sqlitebrowser/sqlitebrowser) |
| Нужна воспроизводимая проверка локальной БД | [sqlite-utils](https://github.com/simonw/sqlite-utils) для запросов и преобразований скриптом |
| Проблемы с узлами или правами Any-Sync | [Any-Sync Tools](https://github.com/anyproto/any-sync-tools) для диагностики сети и ACL |

Для отладки используйте копию или искусственный тестовый документ. Не загружайте
личные реплики, учётные данные или снимки рабочих баз данных в публичные инспекторы.
Визуализатор помогает объяснить ошибку, но сам по себе не доказывает сходимость реплик.

## Редакторы и компоненты совместной работы

| Редактор | Модель документа | Адаптер совместной работы | Что потребуется |
| --- | --- | --- | --- |
| [ProseMirror](https://github.com/ProseMirror/prosemirror) | Дерево со схемой | Центральный протокол шагов, [Yjs](https://github.com/yjs/y-prosemirror), [Loro](https://github.com/loro-dev/loro-prosemirror) или [Automerge](https://github.com/automerge/automerge-prosemirror) | Транспорт и хранение; разработка переехала с GitHub |
| [Tiptap](https://github.com/ueberdosis/tiptap) | Дерево ProseMirror | Опциональный Yjs | Провайдер, локальное хранение, авторизация |
| [Lexical](https://github.com/meta/lexical) | Состояние редактора и дерево узлов | Опциональная интеграция Yjs | Провайдер и постоянное хранение |
| [Slate](https://docs.slatejs.org/) | Вложенные узлы и операции | [slate-yjs](https://github.com/slate-yjs/slate-yjs) | Хранение и провайдер; API в beta |
| [Quill](https://github.com/slab/quill) | Delta | [y-quill](https://github.com/yjs/y-quill) | Сетевой провайдер и сохранение |
| [BlockNote](https://www.blocknotejs.org/docs/features/collaboration) | Блоки на ProseMirror | Провайдеры Yjs | ID документа, офлайн-провайдер; лицензия XL отличается |
| [Plate](https://platejs.org/docs/yjs) | Дерево Slate | Yjs-плагин с подключаемыми провайдерами | Постоянное хранение и сеть; не дублировать начальное содержимое |
| [tldraw](https://tldraw.dev/docs/persistence) | Записи холста и ресурсы | Локальные вкладки или отдельный multiplayer sync | Выбор хранилища; для production нужна лицензия SDK |

Редактор, CRDT, сеть и постоянное хранение — разные слои. Адаптер Yjs
сам по себе не сохраняет изменения. JSON-экспорт полезен для обмена, но может
потерять историю причинности: для восстановления между устройствами сохраняйте
представление CRDT. Присутствие и курсоры — временное состояние интерфейса,
а не содержимое документа; см. [y-protocols](https://github.com/yjs/y-protocols).

Проверяйте офлайн-редактирование после полного перезапуска, а не только при
кратком разрыве сокета. Используйте стабильные ID документов и согласованные схемы.
Проверьте отмену действий на каждой реплике, восстановление выделения и
форматирование на границе вставки. [Адаптер Automerge](https://github.com/automerge/automerge-prosemirror)
для ProseMirror находится в beta; [Liveblocks](https://github.com/liveblocks/liveblocks)
использует облачную инфраструктуру для удалённой совместной работы.
Работающая демонстрация совместного редактирования не гарантирует offline-first.

## Хранение данных на мобильных и настольных устройствах

Часть библиотек предоставляет только базу данных или языковую обёртку. Это слой
локального хранения, а не движок репликации. Сетевой обмен нужно проектировать отдельно.

| Инструмент | Локальная модель / платформа | Репликация | На что обратить внимание |
| --- | --- | --- | --- |
| [GRDB.swift](https://github.com/groue/GRDB.swift) | SQLite / платформы Apple | Реализует приложение | Наблюдение за транзакциями, миграции, защита БД при фоновом доступе |
| [SQLDelight](https://github.com/sqldelight/sqldelight) | SQL с генерацией Kotlin API / разные платформы | Реализует приложение | Явная схема; особенности драйверов и миграций зависят от платформы |
| [Drift](https://github.com/simolus3/drift) | Реактивный SQLite / Dart и Flutter | Реализует приложение | Управлять соединениями и изолятами; реактивные запросы уведомляют локально |
| [Brick Offline First](https://github.com/GetDutchie/brick/tree/main/packages/brick_offline_first) | Модели в SQLite / Dart | Удалённые провайдеры и политики запросов | Определить, какие записи можно отложить и как разрешать конфликты с сервером |
| [Couchbase Lite](https://docs.couchbase.com/couchbase-lite/current/swift/replication.html) | Документы / SDK iOS и macOS | Репликация Sync Gateway | Обрабатывать конфликты документов и ошибки репликации; проверить условия редакции |
| [ObjectBox](https://objectbox.io/faq/) | Объекты / Flutter, нативная библиотека | Отдельный продукт Sync | Открытый код обёртки не означает открытость ядра или сервиса синхронизации |
| [OP-SQLite](https://github.com/OP-Engineering/op-sqlite) | SQLite / React Native | Зависит от выбранного бэкенда | Выбрать и проверить вариант сборки; реактивные запросы не реплицируют данные |
| [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) | SQLite / Node.js, Electron | Реализует приложение | Длительные синхронные операции вынести из потока интерфейса; проверить нативные модули |
| [Tauri SQL plugin](https://github.com/tauri-apps/plugins-workspace/tree/v2/plugins/sql) | SQLx / Tauri | Реализует приложение | Включить SQLite при сборке, ограничить полномочия фронтенда |
| [Microsoft.Data.Sqlite](https://github.com/dotnet/efcore#microsoftdatasqlite) | SQLite / .NET | Реализует приложение | Низкоуровневый ADO.NET-провайдер; планирование операций, миграции и синхронизация — на стороне приложения |
| [redb](https://github.com/cberner/redb) | Транзакционное key-value хранилище / Rust | Реализует приложение | SQL и согласования реплик нет; продумать эволюцию ключей и схемы |
| [electron-store](https://github.com/sindresorhus/electron-store) | JSON-файл / Electron | Нет | Только небольшие настройки; файл перезаписывается при каждом изменении |

Важна область действия лицензии. [Hive CE](https://github.com/IO-Design-Team/hive_ce/blob/main/LICENSE)
разделяет новые изменения под BSD-3-Clause и ранний код под Apache-2.0.
[WCDB](https://github.com/Tencent/wcdb/blob/master/LICENSE) отделяет свои исходники
и бинарные файлы от сторонних компонентов. В [SQLite JDBC](https://github.com/xerial/sqlite-jdbc/blob/master/LICENSE.zentus)
есть отдельно лицензированный ранний код; [lmdb-js](https://github.com/kriszyp/lmdb-js/blob/master/LICENSE)
поставляется с LMDB под лицензией OpenLDAP. [ObjectBox Sync](https://sync.objectbox.io/sync-client)
нуждается в отдельной библиотеке с поддержкой синхронизации. Для LiteDB
[README проекта](https://github.com/litedb-org/LiteDB) предупреждает, что не стоит
полагаться на текущую реализацию шифрования файла данных.

### Что проверить в жизненном цикле приложения

- Сохранять изменения и очередь ожидающих синхронизации операций (outbox)
  долговременно, по возможности в одной локальной транзакции. Подтверждать
  сохранение только после успешной записи.
- На мобильных ОС не рассчитывать на точный интервал фонового выполнения.
  Возобновлять ожидающие операции при возвращении приложения на передний план.
  Проверить принудительное завершение, перезагрузку, нехватку места и миграцию.
- На настольных ОС хранить данные в стабильной пользовательской директории,
  а не в каталоге установки. Проверить обновление, восстановление после падения
  и одновременную попытку двух процессов открыть или мигрировать одну БД.
- Проверять нативные модули в собранном приложении на всех целевых архитектурах,
  а не только в режиме разработки. Для резервного копирования SQLite использовать
  штатный механизм бэкапа или согласованный снимок, а не простое копирование
  работающей базы.
- Разделять настройки, восстанавливаемый кеш, документы и метаданные репликации.
  Шифрование сетевого соединения не шифрует локальную базу. Отдельно проверить
  хранение ключей и политику резервного копирования.

## Service workers и фоновая работа

| Инструмент | Слой | Ограничение |
| --- | --- | --- |
| [Workbox](https://developer.chrome.com/docs/workbox/modules/workbox-background-sync) | Оболочка, кеш, повтор запросов | Настроить очередь и повторы; HTTP-ошибки могут требовать отдельной обработки |
| [Serwist](https://serwist.pages.dev/) | Worker-инструментарий на основе Workbox | Выбрать политики кеша и обновления worker |
| [Vite PWA](https://vite-pwa-org.netlify.app/guide/) | Интеграция сборки | Предкеширование не сохраняет мутации API |
| [Angular Service Worker](https://angular.dev/ecosystem/service-workers) | Базовое кеширование | Новые возможности не принимаются; только исправления безопасности |
| [TanStack Query](https://tanstack.com/query/latest/docs/framework/react/guides/mutations) | Сохраняемое состояние мутаций | Для восстановления после перезапуска нужна функция мутации по умолчанию |
| [urql Graphcache](https://urql.dev/docs/api/graphcache/) | Нормализованный кеш, offline exchange | Подключить хранилище и обработку конфликтов |
| [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent) / [Expo BackgroundTask](https://docs.expo.dev/versions/latest/sdk/background-task/) | Планирование задач ОС | Время запуска ограничено ОС; хранить очередь и состояние долговременно |

[Шаблоны offline-first](offline-patterns.ru.md) связывают эти слои: очередь
исходящих операций, идемпотентные повторы, обновления service worker и восстановление.

## Файловая синхронизация, блобы и резервные копии

| Инструмент | Что передаётся | Граница конфликтов и восстановления |
| --- | --- | --- |
| [Syncthing](https://docs.syncthing.net/users/syncing) | Файлы между устройствами | Одновременные правки могут дать конфликтные копии, а не слияние документа |
| [Unison](https://github.com/bcpierce00/unison) | Две реплики каталога | Обнаруживает конфликтующие изменения и позволяет их разрешить |
| [rsync](https://github.com/RsyncProject/rsync) / [rclone](https://rclone.org/bisync/) | Передача или зеркалирование файлов | rsync и rclone sync однонаправленные; bisync — отдельный режим со своей процедурой восстановления |
| [Nextcloud Desktop](https://github.com/nextcloud/desktop) / [Seafile Desktop](https://github.com/haiwen/seafile-client) | Локальные файлы и сервер | Клиент и сервер согласуют версии файлов, не отдельные записи базы |
| [git-annex](https://git-annex.branchable.com/walkthrough/syncing/) / [DataLad](https://github.com/datalad/datalad) | Версии метаданных и содержимое файлов | Синхронизация истории Git не означает, что все файлы скачаны |
| [Garage](https://github.com/deuxfleurs-org/garage) / [SeaweedFS](https://github.com/seaweedfs/seaweedfs) / [Ceph RGW](https://docs.ceph.com/en/latest/radosgw/) | Объекты в инфраструктуре хранения | Репликация кластера не заменяет офлайн-синхронизацию приложения |
| [OpenDAL](https://github.com/apache/opendal) / [object_store](https://github.com/apache/arrow-rs-object-store) | Байты через общий API | Адаптеры не задают модель репликации; проверить возможности бэкенда |
| [tusd](https://github.com/tus/tusd) | Возобновляемые загрузки | Продолжает передачу после сбоя; метаданные и удаления обрабатывает приложение |
| [Litestream](https://github.com/benbjohnson/litestream) | Изменения SQLite в реплику восстановления | Бэкап и восстановление, а не слияние изменений независимых SQLite-баз |

Для независимых документов подходит файловая синхронизация, для одновременных
правок внутри документа — БД с моделью конфликтов или CRDT, для крупных
неизменяемых блобов — объектное хранилище. Резервные копии нужны отдельно, вне
обычного цикла репликации и удаления. Не используйте синхронизируемую папку
с открытой SQLite-базой и её служебными файлами как общую БД устройств.
Используйте согласованный экспорт или [SQLite Backup API](https://www.sqlite.org/backup.html).

В [лицензии Mutagen](https://github.com/mutagen-io/mutagen/blob/master/LICENSE)
описан SSPL-компонент стандартных сборок и возможность сборки без него.
[Ceph COPYING](https://github.com/ceph/ceph/blob/main/COPYING) перечисляет лицензии
отдельных компонентов. Лицензия клиента не определяет лицензию сервера или
условия хостинга. Garage и Swift публикуют зеркала на GitHub; сведения о
релизах и сопровождении проверяйте в основных репозиториях.

См. [шаблоны работы с вложениями](offline-patterns.ru.md#attachments-and-large-blobs).

## Безопасность и авторизация

Сначала определите, от какой угрозы защищает каждый слой. Разблокированная
локальная база, недоверенный ретранслятор, посторонний участник и украденная
резервная копия — разные случаи.

| Инструмент | Слой | Какие задачи остаются |
| --- | --- | --- |
| [SQLCipher](https://github.com/sqlcipher/sqlcipher) | Шифрование файлов SQLite | Восстановление ключей, совместный доступ и сетевая авторизация |
| [age](https://github.com/FiloSottile/age) / [Cryptomator](https://github.com/cryptomator/cryptomator) / [gocryptfs](https://github.com/rfjakob/gocryptfs) | Шифрование файлов или виртуальное хранилище | Одновременные правки содержимого, защита разблокированного устройства |
| [libsodium](https://doc.libsodium.org/) / [Tink](https://developers.google.com/tink) | Криптографические компоненты | Формат сообщений, распределение ключей и модель доверия |
| [rustls](https://github.com/rustls/rustls) | TLS-транспорт | Сокрытие данных от конечной точки TLS и шифрование на диске |
| [OpenMLS](https://book.openmls.tech/user_manual/create_key_package.html) / [vodozemac](https://github.com/matrix-org/vodozemac) | Протоколы шифрования сообщений | Идентификация приложения, доставка, хранение состояния протокола и права на документ |
| [UCAN](https://github.com/ucan-wg/spec) / [Biscuit](https://www.biscuitsec.org/docs/why-biscuit/) | Делегируемые проверяемые полномочия | Своевременный отзыв без свежего состояния, шифрование ресурса |
| [DID Core](https://www.w3.org/TR/2022/REC-did-core-20220719/) / [did-jwt](https://github.com/decentralized-identity/did-jwt) | Формат идентификаторов и проверка подписей | Доверие к издателю, свежесть разрешения DID, разрешение на запись |
| [SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn) / [Keycloak](https://github.com/keycloak/keycloak) | Аутентификация и сервис идентификации | Политика офлайн-доступа к уже скачанным данным |
| [OPA](https://www.openpolicyagent.org/docs/wasm) / [Cerbos](https://github.com/cerbos/cerbos) | Вычисление политик | Свежесть входных данных; не все встроенные функции Rego доступны в Wasm |
| [OpenFGA](https://github.com/openfga/openfga) / [SpiceDB](https://github.com/authzed/spicedb) | Сервисы проверки прав на основе отношений | Постоянно доступный независимый источник прав на отключённом клиенте |

Аутентификация устанавливает личность, авторизация выдаёт право на конкретное
действие, а шифрование определяет, кто может получить открытый текст. Подписанная
операция не обязательно разрешена. Сходимость CRDT сама по себе не даёт контроля
доступа.

Некоторые библиотеки — примеры реализации протоколов, а не поддерживаемые
интеграции: [README libsignal](https://github.com/signalapp/libsignal) прямо
указывает, что использование вне Signal не поддерживается. У UCAN также важна
версия протокола: не считайте старую библиотеку ucanto реализацией последней
спецификации без проверки. Исходники SQLCipher Community и коммерческие
интеграции имеют разные условия, как и открытый PDP Cerbos и облачные функции.

См. [шаблоны безопасности и офлайн-авторизации](offline-patterns.ru.md#security-and-offline-authorization).

## Что проверить до выбора

- Создайте записи без сети и перезапустите приложение.
- Измените одну запись на двух устройствах, подключите в разном порядке и сравните результат.
- Повторите эксперимент с удалением, миграцией схемы и истёкшей авторизацией.
- Измерьте рост локального хранилища, восстановление и начальную синхронизацию на реальных данных.

Это качественное сравнение, не бенчмарк. Уточняйте версию и лицензию конкретного компонента
по документации первоисточника.
