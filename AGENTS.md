# AGENTS.md — инструкции для AI-агентов

Конвенция для любых AI-агентов (Cursor, Claude Code, ChatGPT и т.п.), работающих в этом vault.

- Подробные правила: [.cursor/rules/](.cursor/rules/) (Cursor `.mdc`)
- Краткий справочник: [CLAUDE.md](CLAUDE.md)
- Обзор для человека: [README.md](README.md) · [Home.md](Home.md)
- Гайд: [06_Notes/N001 Vault Guide](06_Notes/N001%20Vault%20Guide.md)

**Это Obsidian vault, не кодовая база.** Заметки, не классы. Markdown + YAML frontmatter.

---

## Главные правила

1. **Ответы пользователю — на языке пользователя** (по умолчанию — английский / язык переписки).
2. **Без коммитов и git push** без явной просьбы пользователя. Sync vault может идти через **Obsidian Git** (Vinzent03) — нативный git под капотом, аутентификация через системный keychain.
3. **Заметки только в папках типов** (см. ниже). В корне — `Home.md`, `README.md`, `CLAUDE.md`, `AGENTS.md`, служебные `_…`.
4. **Не создавать тестовые файлы** (`*test*`, `*spec*`) в vault.
5. **Минимальный diff**, сохранять frontmatter и согласованность `type`/папки/`id`.

---

## Структура vault

| Папка | `type` | Шаблон | Префикс ID |
|-------|--------|--------|------------|
| `00_Inbox` | inbox | `Inbox.md` | **IN** |
| `01_Daily` | daily | `Daily.md` | D (имя файла — дата) |
| `02_People` | person | `Person.md` | P |
| `03_Projects` | project | `Project.md` / `Project Area.md` | **A** |
| `04_Agents` | agent | `Agent.md` | **AG** |
| `05_Tasks` | task | `Task.md` | T |
| `06_Notes` | note | `Note.md` | N |
| `07_Ideas` | idea | `Idea.md` | I |
| `08_Places` | place | `Place.md` | L |
| `09_Meetings` | meeting | `Meeting.md` | M (только рабочие встречи) |
| `17_Activities` | activity | `Activity.md` | **ACT** (личные события и активности) |
| `98_Runs` | run | `Run.md` | **RUN** (создаются автоматически) |

Служебное: `_templates/`, `_meta/`, `_attachments/`, `_import/` (staging, удалять после миграции), `_scripts/`.

В каждой папке типа — `!XX_<type>.base` (Obsidian Bases).

Опциональные переносимые интеграции живут в `_meta/modules/`. Telegram-интерфейс к Claude
Code документирован в `_meta/modules/telegram-claude-cli/README.md`; его секреты и клиентские
MCP-конфиги всегда остаются вне vault.

---

## ID сущностей

- Формат: `{Префикс}{3 цифры}` → `P001`, `A001`, `I038`.
- Имя файла: `{ID} {Название}.md` (кроме daily — `YYYY-MM-DD.md`).
- Счётчик: `_meta/entity-registry.json` → `next.<type>`. **Не откатывается** при удалении.
- Авто-выдача: QuickAdd + Templater (`_templates/scripts/next_entity_id.js`).

---

## Создание заметок

**Только QuickAdd** (`Cmd+P` → QuickAdd → тип → имя), **не** «Create new note from template» Templater — иначе сломается цепочка папка + ID + переименование.

| QuickAdd choice | Папка |
|-----------------|-------|
| Person | `02_People` |
| Project | `03_Projects` |
| Task | `05_Tasks` |
| Note | `06_Notes` |
| Idea | `07_Ideas` |
| Place | `08_Places` |
| Meeting | `09_Meetings` |
| Activity | `17_Activities` |

Дневник — **core daily-notes** + Calendar, не QuickAdd.

---

## First-run onboarding (короткий)

При первом взаимодействии или по запросу «настроить систему» использовать короткий setup:

0. Какой язык основной? (RU / EN / TR / Other)
1. Как тебя зовут?
2. Чем ты в основном занимаешься? (сфера/роль)
3. Где ты живешь? (город/страна)
4. Какие 3 главные зоны сейчас важны?
5. Какие инструменты ты используешь в жизни и работе?

Дефолты без отдельного вопроса:
- язык по умолчанию `ru`, если пользователь не выбрал язык явно,
- планирование по умолчанию `неделя`,
- заметки в Obsidian можно создавать сразу,
- внешние действия только после подтверждения.

Финальный опциональный шаг — подключение канала уведомлений (Telegram): токен бота + chat id, сохраняются вне vault. См. `06_Notes/N005 Inbox & Notifications.md`.

Каноничный сценарий: `06_Notes/N002 Onboarding Setup.md`.

---

## Frontmatter (минимум)

```yaml
id: I038
type: idea
status: active           # general: active, done, todo, archived
lifecycle: resource      # PARA: project | area | resource | archive
created: 2026-05-25
```

Доп. поля по типам — см. [.cursor/rules/entities-frontmatter.mdc](.cursor/rules/entities-frontmatter.mdc).

**Идеи — статусы:** `🧭` backlog, `planned`, `repeat`, `done`, `cancelled`.

---

## Проекты и areas

| Сущность | Что | Lifecycle |
|----------|-----|-----------|
| **area** | большая зона без дедлайна, живёт постоянно | `area` |
| **project** | конкретный трек с outcome | `project`, обычно `parent: [[A00x area]]` |

Папка `03_Projects/` **плоская** — никаких подпапок. Связь через поля `area`, `parent`, теги.

**Поля проекта (frontmatter):**

```yaml
type: project
area: work               # верхнеуровневая зона
parent: "[[A002 Work]]"  # ссылка на area-карточку
external_tracker_url: https://...
external_tracker_id: "..."
repo: https://github.com/...   # репо ВНЕ vault
repo_local: ~/dev/...          # опционально
tags: [work/landing, dev]
```

**Материалы:** `_attachments/projects/{id-lowercase}/` (PDF, презы, экспорты). Папка создаётся **автоматически** при QuickAdd → Project (через `tp.user.ensure_attachments_folder`). 
**Код:** отдельный git **вне vault**, ссылка через `repo`. 
**Встречи:** `09_Meetings/`, `project: "[[A001 ...]]"`.

## Теги

Иерархия через `/` (Obsidian nested tags):

| Уровень | Пример |
|---------|--------|
| Area | `work`, `personal`, `home` |
| Проект | `work/landing`, `work/marketing` |
| Функциональный | `ai`, `dev`, `meeting`, `imported`, `важное` |

Area-теги верхним именем (`work`), подпроекты — lowercase: `work/landing`. Не смешивать с idea-словарём.

---

## Внешние таск-трекеры

Оперативные задачи — во внешнем трекере (Asana / Linear / Jira / ClickUp / GitHub Issues). Vault — каталог сущностей.

Конвенции — [.cursor/rules/external-trackers.mdc](.cursor/rules/external-trackers.mdc).

- В area-карточке `03_Projects/A00x` — `external_tracker_url`, `external_tracker_id`, сервис-specific `*_gid`.
- В задачах `05_Tasks/T{NNN}` — `sync_source`, `external_tracker_url`. Read-only зеркало.
- API-токены — `~/.cursor/mcp.json` или `~/.config/<app>.env`. Не в vault.
- AI не создаёт/закрывает задачи без явной просьбы пользователя.

---

## Content machine

Если пользователь просит помочь с контент-машиной, контент-планом, регулярными публикациями, лидогенерацией через контент или автоматизацией соцсетей — использовать `06_Notes/N006 Content Machine Launch Plan.md` и `.cursor/rules/content-machine.mdc`.

Агент должен действовать как контент-стратег и архитектор автоматизации: сначала проверить цель, аудиторию, оффер, CTA, путь лида, каналы, ревью и метрики; затем предложить MVP-архитектуру, таблицы `Idea Bank` / `Leads`, рубрики, workflow и план на 7/14/30 дней. Не советовать автопубликацию, пока не понятна воронка.

---

## Плагины Obsidian

Templater, Dataview, Tasks, Calendar, QuickAdd, Meta Bind, Linter, Buttons, Cmdr, Folder Notes, Tabs, Auto Link Title.

- **Cmdr ribbon:** Daily Note → core `daily-notes:Open today's daily note`; Meeting → QuickAdd choice Meeting.
- **Mobile vs desktop:** плагины устанавливаются и включаются на каждом устройстве; `workspace.json` и `workspace-mobile.json` — разные. Без запроса не править.
- **AI-плагины (Copilot, text-generator):** API-ключи — в keychain устройства, **не** в git. На каждом устройстве вводить заново.

---

## Вложения и импорт

- Paste → `_attachments/`.
- Проекты: файлы в `_attachments/projects/{id-lowercase}/` (дефолт, плоская структура).
- Идеи с медиа: `_attachments/ideas/{id-lowercase}/`.
- Не класть бинарники рядом с `.md` в `07_Ideas/`.
- `_import/` — staging для миграций (Notion и т.п.), удалять после миграции.
- Скрипты импорта — `_scripts/import_*.py` (запуск из корня vault).

**Опция «папка-проект» (Folder Notes):** по умолчанию структура плоская. Если пользователь просит держать файлы внутри проекта — перевести нужные проекты на Folder Notes (`03_Projects/A00X Название/` + folder note + `_files/`). Только для проектов, только по явной просьбе. Процедура — [[N004 Project Files & Folder Notes]].

### Бинарные медиа и git

`.gitignore` шаблона исключает картинки/PDF/видео/аудио из репо. Текст (`transcript.md` встреч, заметки) — остаётся.

Если локальная папка `_attachments/` разрастается или нужно шарить медиа между устройствами — мигрировать в S3/R2 (см. `_scripts/README.md`).

---

## Inbox и уведомления

`00_Inbox/` — единый канал «агент → человек», цель **inbox-zero**. Запись `IN{NNN} ....md` со `status: open`, `kind` (digest/question/alert/review/note), `requires_response`, `priority`.

- Создание: `_scripts/inbox.py` (helper выдаёт ID, frontmatter, deeplink) или `./_scripts/run.sh inbox-new "Title"`.
- Разбор: ответ в `## Ответ`, затем `status` → `answered`/`done`/`archived`/`cancelled`.
- Авто-архивация: [[AG002 Inbox Archiver]] → `00_Inbox/_archive/YYYY-MM/` (ежедневно).
- Доставка наружу (Telegram): [[AG001 Inbox Telegram Delivery]] — `./_scripts/run.sh inbox-flush`; разовое `./_scripts/run.sh notify "текст"`.
- Конфиг (вне vault, не в git): `~/.config/personal-os.env` (см. `_scripts/personal-os.env.example`). Токены **никогда** не в vault/правилах.
- Просмотр: [[!00_inbox_moc]] + подсветка на [[Home]].

Конвенции — `06_Notes/N005 Inbox & Notifications.md`.

---

## Автоматизация: каталог в `04_Agents/`, логи в `98_Runs/`

Все автоматизации vault — скрипты, GitHub Actions workflows, Obsidian-плагины — каталогизированы в `04_Agents/AG{NNN} ... .md`. Каждая карточка содержит: суть, алгоритм, расписание, как запустить руками, как починить, последние запуски (Dataview по `98_Runs/`).

**Перед началом работы AI агент обязан:**

1. Посмотреть `04_Agents/` — какие автоматизации запущены, какие на паузе.
2. Глянуть `98_Runs/` (последние 5-10 файлов) — что работает, где fail.
3. Если что-то выглядит подозрительно (агент `active`, но последний RUN >24 ч назад) — сказать пользователю.

Команда быстрого статуса:

```bash
ls -1 04_Agents/ | head
ls -lt 98_Runs/ | head -10
```

Конвенции для **создания** карточек агентов и RUN-заметок — [.cursor/rules/agent-cards.mdc](.cursor/rules/agent-cards.mdc).

### Уровень 1 — локальные скрипты (`_scripts/`)

Регулярные задачи запускаются **локально** через macOS LaunchAgent (или cron на Linux). Детерминированные задачи — чистым Python; семантические — через LLM CLI (`claude -p`, OpenAI CLI) поверх Python-контекста.

Единая точка входа: `./_scripts/run.sh <command>`.

Документация — `_scripts/README.md`, установка LaunchAgent — `_scripts/launchd/README.md`.

### Уровень 2 — облачные workflows (опционально)

При необходимости — GitHub Actions / gh-aw как fallback или для тяжёлых LLM-задач. Конвенции:

- Облачные агенты пишут в vault **только через PR**.
- Никакой workflow не пушит напрямую в `main`.
- Все изменения `_meta/entity-registry.json` сериализуются через `concurrency: group: vault-ingest`.

---

## Что AI делать НЕ должен

- Создавать `.md` в корне vault.
- Менять `.obsidian/workspace*.json` без явной просьбы.
- Делать массовые правки заметок без предварительного согласования.
- Ломать Dataview-запросы на `Home.md` и `.base` (поля `type`, `status`).
- Создавать тестовые файлы.
- Коммитить локально без явной просьбы пользователя.
- Создавать/закрывать задачи во внешнем трекере без явной просьбы.
- Класть API-токены в vault или в `.cursor/rules/`.

---

## Changelog системы

При изменении vault automation, агентов, структуры папок или интеграций — **дополняй [CHANGELOG.md](CHANGELOG.md)** (секция сверху, формат Keep a Changelog).

## Когда что читать

| Задача | Куда смотреть |
|--------|---------------|
| Как система развивалась / что уже сделано | [CHANGELOG.md](CHANGELOG.md) |
| Создание / редактирование заметки | `.cursor/rules/create-notes.mdc`, `entities-frontmatter.mdc` |
| Структура vault, ссылки | `.cursor/rules/vault-core.mdc` |
| Файлы проектов, Folder Notes | `06_Notes/N004 Project Files & Folder Notes` |
| Inbox, уведомления, Telegram | `06_Notes/N005 Inbox & Notifications`, `04_Agents/AG001 Inbox Telegram Delivery` |
| Контент-машина, Idea Bank, публикации, лиды | `06_Notes/N006 Content Machine Launch Plan`, `.cursor/rules/content-machine.mdc` |
| Плагины, mobile | `.cursor/rules/obsidian-plugins.mdc` |
| Внешний task tracker | `.cursor/rules/external-trackers.mdc` |
| Импорт данных, скрипты | `.cursor/rules/import-scripts.mdc` |
| Как AI редактирует vault | `.cursor/rules/editing-conventions.mdc` |
| Локальные скрипты, LaunchAgent | `_scripts/README.md`, `_scripts/launchd/README.md` |
| Карточки агентов / автоматизации | `04_Agents/`, `.cursor/rules/agent-cards.mdc` |
| История запусков | `98_Runs/RUN{NNN}_... .md` |
| Обзор для человека | `README.md`, `N001 Vault Guide` |
