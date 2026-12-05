# Catalogue expansion / Большое обновление

[English](#en) · [Русский](#ru) · [Long-term roadmap / Дорожная карта](../ROADMAP.md)

Working branch: `develop/catalogue-expansion`. Baseline: 71 entries, 8 categories at
`43b3ea21`. The table below describes targets, not results already achieved.

<a id="en"></a>

## English — scope and delivery

The aim is the first launch-ready catalogue rather than another small increment:
around 280 unique entries in 27 populated categories. The original acceptance band
is 250–350 entries and 25–30 categories, with 8–15 entries per published category.
Eleven entries per new category is a planning average, not a reason to include filler.

### P0 — safe development and catalogue integrity

- [ ] Keep changes on the working branch; add a CI trigger for branch pushes so draft work gets validated without writing to main.
- [ ] Tighten the catalogue contract: stable IDs, canonical URLs, duplicate project/URL detection (including redirects and case), valid metadata, both languages, populated sections and working TOC anchors.
- [ ] Record sources for technical claims and license scope separately when they differ; add dates of manual review, especially for resources without GitHub repositories. Preserve existing entry IDs and migrate data without losing information.
- [ ] Distinguish project lifecycle from link health; handle docs, papers and historical resources without misclassifying them as abandoned software. Unknown values remain unknown.
- [ ] Test malformed data, duplicate aliases, missing translations, inconsistent stages, markdown rendering and deterministic catalogue generation.

### P1 — research and catalogue expansion

Each batch includes source review, licensing and maintenance checks, bilingual descriptions,
JSON/README regeneration, tests and a focused commit. Candidates are not entries until verified.

| Batch | Categories | Planned addition | Running target |
| --- | --- | ---: | ---: |
| 5 | Rich-text editors; collaborative UI | +22 | 93 |
| 6 | Mobile; desktop | +22 | 115 |
| 7 | Service workers & PWA; background sync | +22 | 137 |
| 8 | File sync; object storage | +22 | 159 |
| 9 | Security & encryption; identity & authorization | +22 | 181 |
| 10 | Conflict resolution; distributed logs | +22 | 203 |
| 11 | Testing & simulation; reference implementations | +22 | 225 |
| 12 | Research communities; events | +22 | 247 |
| 13 | Papers & books; articles & talks | +22 | 269 |
| 14 | Archived & discontinued | +11 | 280 |

For editors, distinguish a rich-text engine from its collaboration and persistence adapters.
For mobile and desktop, document the storage and lifecycle constraints. For security,
distinguish encryption in transit, end-to-end encryption, local-at-rest encryption
and authorization. For archived entries, record the upstream retirement evidence
and any documented successor. Move existing retired entries rather than duplicate them;
adjust the totals if that improves quality.

### P1 — make the list useful for decisions

- [ ] Expand both comparison documents: conflict model, offline writes, durability, transport, platforms, dependencies, licensing scope and limitations; link to upstream evidence.
- [ ] Add a practical architecture chooser and small reference patterns for offline queues, reconnection, migrations, deleted records, cross-tab behavior, sync failure and recovery.
- [ ] Document how to choose between CRDTs, server reconciliation, operation logs and ordinary local databases; make clear that local caching alone does not establish local-first behavior.
- [ ] Keep the main README concise and navigable; put extended notes in linked docs and expose the machine-readable catalogue.

### P0 — reliable maintenance

- [ ] Extend the link checker to cover source URLs as well as entry links, with bounded retries, timeouts, redirect reporting and rate-limit handling. Confirm 404/410 with GET; distinguish transient and inconclusive results from dead links.
- [ ] Preserve the last known lifecycle state if upstream metadata is unavailable; never automatically remove entries on transient errors.
- [ ] Add reproducible tests for HEAD/GET fallback, failures, redirect handling, deduplication and recovery.
- [ ] Run read-only link checks on the work branch; keep the existing scheduled main workflow and its report/issue behavior isolated from draft changes.
- [ ] Verify deterministic report and data generation, and check that automated maintenance does not overwrite concurrent human edits.

### P2 — release preparation

- [ ] Review all entries and primary sources; flag unresolved issues instead of guessing. Audit duplicates across categories, licenses, status, translations and all documentation links.
- [ ] Confirm every category is populated, both README files are generated from JSON, the test suite passes, and branch CI is green.
- [ ] Prepare a bilingual changelog, release summary and channel-specific outreach drafts. Check community rules; no outreach, tag, release or merge without the owner's approval.
- [ ] Re-read the current main before integration; preserve any legitimate maintenance updates that happened during development. Merge only after explicit approval and rerun main CI, link checker and verify the resulting README counts. Resume scheduled catalogue development after integration.

<a id="ru"></a>

## Русский — план обновления

Цель — не очередное пополнение, а первая полноценная версия каталога для публичного
запуска: ориентир **280 уникальных записей в 27 категориях**. Допустимый итоговый диапазон
по исходному заданию — 250–350 записей и 25–30 категорий, по 8–15 записей в разделе.
Среднее число 11 — для планирования, не для искусственного наполнения.

### P0 — основа и безопасность разработки

- [ ] Работать только в отдельной ветке. Настроить CI для её коммитов без записи в main.
- [ ] Усилить проверку JSON: уникальные ID, канонические URL, дубликаты проектов и ссылок (включая редиректы), метаданные, оба языка, непустые разделы и оглавление.
- [ ] Разделить источники технических сведений и лицензии, если они различаются; добавить даты ручной проверки, особенно для материалов без GitHub-репозитория. Сохранить существующие ID и данные при миграции.
- [ ] Различать состояние проекта, доступность ссылки и тип записи. Для статей и исторических материалов не применять признаки заброшенного ПО. Неизвестные данные обозначать как unknown.
- [ ] Написать тесты на плохие данные, алиасы, отсутствие переводов, несогласованные статусы, разметку и воспроизводимость генерации.

### P1 — исследование и наполнение

Каждый этап — проверка первоисточников, лицензий, актуальности, оригинальные описания EN/RU,
обновление JSON и README, тесты и отдельные коммиты. Примеры ниже — направления, а не утверждённые записи.

| Этап | Новые категории | Прибавка (цель) | Всего (цель) |
| --- | --- | ---: | ---: |
| 5 | Форматированные редакторы и совместный интерфейс | +22 | 93 |
| 6 | Мобильная и настольная разработка | +22 | 115 |
| 7 | Service Workers, PWA и фоновая синхронизация | +22 | 137 |
| 8 | Файловая синхронизация и объектное хранение | +22 | 159 |
| 9 | Безопасность, шифрование, идентификация и авторизация | +22 | 181 |
| 10 | Разрешение конфликтов и распределённые журналы | +22 | 203 |
| 11 | Тестирование, симуляция и эталонные реализации | +22 | 225 |
| 12 | Исследовательские сообщества и мероприятия | +22 | 247 |
| 13 | Научные работы, книги, статьи и доклады | +22 | 269 |
| 14 | Архивные и прекращённые проекты | +11 | 280 |

У редакторов отличать ядро от сетевого и дискового адаптеров. Для мобильных и
настольных инструментов учитывать ограничения хранения и жизненного цикла приложения.
В безопасности разделять транспортное, сквозное и локальное шифрование, а также
авторизацию. Для архивных решений указывать подтверждение прекращения поддержки
и документированную замену. При переносе существующих записей в архив не дублировать
их — плановые числа допустимо уточнить ради качества.

### P1 — практическая ценность каталога

- [ ] Расширить двуязычные сравнительные таблицы: конфликты, офлайн-запись, сохранность, транспорт, платформы, зависимости, область лицензии, ограничения, источники.
- [ ] Добавить руководство по выбору архитектуры и шаблоны решений для очередей, восстановления связи, миграций, удаления, нескольких вкладок и сбоев синхронизации.
- [ ] Пояснить различия CRDT, серверного согласования, журналов операций и обычных локальных БД. Локальный кеш ещё не делает приложение local-first.
- [ ] Сохранить удобную навигацию в README; подробности перенести в связанные документы, а каталог оставить машиночитаемым.

### P0 — автоматизация сопровождения

- [ ] Проверять не только основные URL, но и ссылки-источники. Ограниченные повторные попытки, таймауты, редиректы и обработка лимитов. Подтверждать 404/410 методом GET; временные сбои не считать мёртвыми ссылками.
- [ ] Не менять последний известный статус активности при недоступности GitHub; не удалять автоматически записи из-за временной ошибки.
- [ ] Расширить тесты HEAD/GET, ошибок, редиректов, дубликатов, восстановления.
- [ ] Запускать в рабочей ветке проверку ссылок без автокоммитов в main; сохранить действующее расписание проверки стабильной ветки отдельно от черновой разработки.
- [ ] Проверить воспроизводимость отчёта, данных и защиту от перезаписи параллельных изменений.

### P2 — финальная подготовка к запуску

- [ ] Повторный аудит всех записей и первоисточников, дубликатов, лицензий, статусов, переводов и документации. Открыто отмечать ограничения.
- [ ] Добиться заполнения всех разделов, совпадения обоих README с JSON, успешных тестов и CI рабочей ветки.
- [ ] Подготовить двуязычный changelog, описание версии и черновики анонсов; проверить правила площадок. Никаких внешних публикаций, тегов, релизов или слияний без разрешения владельца.
- [ ] Перед слиянием проверить свежий main и сохранить его легитимные обновления. Объединение только по прямой команде владельца; после него проверить main, CI, отчёт ссылок и итоговые числа. Возобновить регулярное развитие после интеграции.

## Branch progress / Прогресс рабочей ветки

- Batch 5: 93 entries, 10 categories; 22 new projects with separate license sources
  and review dates. Existing 71 records are retained and still due for a metadata audit.
- Added repository-alias checks, metadata validation, resource lifecycle support,
  generated TOC checks and a read-only link check on development branch pushes.
  Source-URL health and redirect detection were left to batch 6.
- Этап 5: 93 записи, 10 категорий; 22 новых проекта с источниками лицензий и датой проверки.
  Исходные 71 запись сохранены, их метаданные предстоит дополнить.
- Добавлены проверки алиасов репозиториев и метаданных, классификация ресурсов,
  проверка оглавления и проверка ссылок без записи в ветку разработки. Проверка
  первоисточников и редиректов перенесена на этап 6.

- Batch 6: 115 entries, 12 categories. Added 11 mobile and 11 desktop tools with
  license scope and review dates; expanded the native-storage comparison and
  lifecycle checklist. Local persistence without replication is explicitly marked.
- Этап 6: 115 записей, 12 категорий. Добавлено по 11 мобильных и настольных
  инструментов с источниками лицензий и датой проверки; дополнены сравнение
  нативных хранилищ и чек-лист жизненного цикла. Локальное хранение без репликации
  явно обозначено.
- Batch 6 maintenance: check distinct source and license URLs, report redirects
  without changing project status, retry transient HTTP errors once, and use
  setup-python v6. Reviewed all nine existing local database entries, including
  the new Apache PouchDB docs address and component-specific license scopes.
  62 original entries and redirect collisions were left for subsequent batches.
- Сопровождение на этапе 6: отдельные проверки источников и лицензий, отчёт
  о редиректах, одна повторная попытка при временной ошибке, setup-python v6.
  Перепроверены все девять исходных записей о локальных БД, включая новый
  адрес документации Apache PouchDB и область действия лицензий. На следующие
  этапы оставлены 62 исходные записи и совпадения адресов после редиректов.

- Batch 7: 137 entries, 14 categories. Service workers/PWA and background sync
  include 22 libraries, integrations and platform references. Added practical
  offline patterns (outbox, retry, upgrades, conflict and recovery scenarios).
- Этап 7: 137 записей, 14 категорий. Service Workers/PWA и фоновая синхронизация:
  22 библиотеки, интеграции и спецификации. Добавлены шаблоны offline-first:
  outbox, повторы, обновления, конфликты и восстановление.
- Batch 7 maintenance: report redirect collisions without automatically merging
  entries. Audited all eight CRDT library records and corrected the json-joy
  package license to AGPL-3.0-only. 54 original entries remain to review.
- Сопровождение на этапе 7: отчёт о совпадающих конечных адресах без
  автоматического объединения. Перепроверены 8 CRDT-библиотек; лицензия
  пакета json-joy исправлена на AGPL-3.0-only. Осталось проверить 54 исходные записи.

- Batch 8: 159 entries, 16 categories. Added 11 file sync tools and 11 object
  storage/transfer tools, distinguishing file replication, storage adapters,
  resumable uploads and backup from multi-writer sync. Expanded comparisons and
  attachment recovery patterns in both languages.
- Этап 8: 159 записей, 16 категорий. По 11 инструментов файловой синхронизации
  и объектного хранения/передачи. Сравнения и шаблоны восстановления вложений
  отделяют репликацию файлов, адаптеры, загрузки и бэкапы от multi-writer sync.
- Batch 8 maintenance: re-reviewed all 11 storage and persistence records,
  adding license sources and package/component scope. 43 original entries
  remain to review. Two previously archived candidate repositories (Maestral
  and MinIO) were not added as active projects.
- Сопровождение на этапе 8: перепроверены все 11 записей о хранении и
  персистентности, добавлены источники лицензий и область действия для
  пакетов и компонентов. Осталось проверить 43 исходные записи. Maestral и
  MinIO не добавлены как активные проекты из-за архивации репозиториев.

- Batch 9: 181 entries, 18 categories. Eleven security/encryption tools and
  eleven identity/authorization tools and specifications. Comparisons distinguish
  transport security, storage encryption, E2EE, authentication, and permission
  checks. Added offline grants, revocation, key lifecycle and reconnect scenarios.
- Этап 9: 181 запись, 18 категорий. По 11 инструментов и спецификаций безопасности
  и авторизации. Сравнения разделяют защиту транспорта, шифрование хранения,
  E2EE, аутентификацию и проверку прав. Добавлены офлайн-разрешения, отзыв,
  жизненный цикл ключей и сценарии восстановления соединения.
- Batch 9 maintenance: revisited all nine P2P records, corrected js-libp2p's
  dual license and Kubo's mixed historical license, and classified NIPs as a
  resource rather than software. Require license evidence for reviewed entries
  and test bilingual comparison-to-guide section links. 34 original records remain to review.
- Сопровождение на этапе 9: перепроверены все 9 записей P2P, уточнены двойная
  лицензия js-libp2p и исторические условия Kubo; NIPs классифицированы как
  спецификации, а не ПО. Проверяем обязательные источники лицензий для записей
  с датой проверки и ссылки из сравнений на разделы двуязычных руководств.
  Осталось проверить 34 исходные записи.

## Completion gates / Критерии готовности

- [ ] 250–350 unique entries / уникальных записей.
- [ ] 25–30 populated categories / наполненных категорий.
- [ ] 8–15 entries per category / записей на категорию.
- [ ] EN/RU parity, verified sources, no duplicate projects / паритет языков, первоисточники, отсутствие дубликатов.
- [ ] Comparison guide, reliable checks, passing tests and branch CI / сравнения, надёжные проверки, зелёный CI.
- [ ] Review report and owner approval before merging into main / отчёт проверки и разрешение владельца на слияние.

Commits record real, tested increments. There is no requirement to manufacture a commit count or history.
Коммиты отражают реальные проверенные изменения; искусственное наполнение истории не требуется.
