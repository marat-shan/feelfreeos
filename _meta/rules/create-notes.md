---
description: Создание заметок — QuickAdd, Templater, ID, папки
alwaysApply: true
---

# Создание заметок

## Единственный правильный путь

**QuickAdd** (`Cmd+P` → QuickAdd → тип → имя).  
**Не** использовать Templater «Create new note from template» — не сработает цепочка папка + ID + переименование.

Templater: *User script functions folder* = `_templates/scripts` (`next_entity_id.js`).

## ID

- Формат: `{Префикс}{3 цифра}` — `P001`, `A001`, `I038`.
- Префиксы: daily **D**, person **P**, project **A**, place **L**, task **T**, note **N**, idea **I**, meeting **M**, agent **AG**, run **RUN**, inbox **IN**.
- Счётчик: `_meta/entity-registry.json` (`next`). При удалении заметки счётчик **не откатывается**.
- Дневник: файл `YYYY-MM-DD.md` в `01_Daily`; `id: D00N` только в frontmatter.

## QuickAdd → папки

| Choice | Папка |
|--------|-------|
| Person | `02_People` |
| Project | `03_Projects` |
| Task | `05_Tasks` |
| Note | `06_Notes` |
| Idea | `07_Ideas` |
| Place | `08_Places` |
| Meeting | `09_Meetings` |
| Activity | `17_Activities` |
| Inbox | `00_Inbox` |

Inbox-записи обычно создают агенты через `_scripts/inbox.py`; QuickAdd choice **Inbox** — для ручного ввода. Механика — [[N005 Inbox & Notifications]].

Дневник: **Calendar** + core **daily-notes** (`01_Daily`, шаблон `_templates/Daily`).

## Cmdr (ribbon)

- **Daily Note** → `daily-notes:Open today's daily note` (не QuickAdd).
- **Meeting** → QuickAdd choice Meeting (`09_Meetings`).

Не привязывать Cmdr к несуществующим `quickadd:choice:…` id.

## Проекты

Один файл `A001 Название.md` в `03_Projects/`. Папка `03_Projects/` **плоская** — без подпапок типа `03_Projects/MyProject/`.

При создании проекта через QuickAdd шаблон **автоматически** создаёт папку вложений `_attachments/projects/{id-lowercase}/` (через user-скрипт `_templates/scripts/ensure_attachments_folder.js`). Ссылка на папку прописывается в секции `## Materials`.

**Опция Folder Notes (по запросу):** если пользователь явно просит держать файлы внутри проекта, проект можно перевести в структуру «папка-проект» (`03_Projects/A00X Название/` + folder note + `_files/`). Дефолт — плоская структура; переход — только для проектов и только по просьбе. Процедура и нюансы — [[N004 Project Files & Folder Notes]].

**Шаблоны тела заметки:**
- `_templates/Project.md` — обычный проект (`lifecycle: project`): Суть · Участники · Результат · Вехи.
- `_templates/Project Area.md` — зона (`lifecycle: area`): Суть зоны · Направления · Подпроекты · Внешние трекеры · Советы · Решения.

QuickAdd по умолчанию использует `Project.md`; area создавать вручную из `Project Area.md` или дублировать существующую area-карточку.

Для остальных типов папка вложений создаётся **лениво** — при первой вставке файла. Принудительно делать `ensure_attachments_folder` в шаблонах **не нужно**, кроме случаев, когда у сущности почти всегда есть медиа.

## User-скрипты Templater

В `_templates/scripts/`:

- `next_entity_id.js` — выдача ID + инкремент `_meta/entity-registry.json`.
- `ensure_attachments_folder.js` — создаёт `_attachments/{group}/{id-lowercase}/`, включая промежуточные уровни.

Подключаются через настройку Templater *User script functions folder* = `_templates/scripts`. Вызов: `<% await tp.user.<имя>(...) %>`.
