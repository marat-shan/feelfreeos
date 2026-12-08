---
description: Frontmatter и поля по типам сущностей
globs: "{00_Inbox,01_Daily,02_People,03_Projects,04_Agents,05_Tasks,06_Notes,07_Ideas,08_Places,09_Meetings,98_Runs}/**/*.md"
alwaysApply: false
---

# Frontmatter сущностей

## Минимум (все типы)

```yaml
id: I038
type: idea          # совпадает с папкой
status: active      # см. ниже по типам
lifecycle: resource # project | area | resource | archive
created: 2026-05-25
```

## status

- Общие: `active`, `done`, `todo`, `archived`
- **idea:** `🧭` (backlog), `planned`, `repeat`, `done`, `cancelled`
- **agent:** `active`, `paused`, `archived`, `draft`
- **run:** `ok`, `fail`, `skip`, `partial`
- **inbox:** `open`, `answered`, `done`, `archived`, `cancelled`

## lifecycle (PARA)

- `project` — есть конец/дедлайн
- `area` — поддерживаешь постоянно (зона ответственности, человек, area-проект)
- `resource` — справочник / ресурс
- `archive` — выключено, оставлено для истории

## Доп. поля

| type | поля |
|------|------|
| person | `city`, `importance`, `last_contact`, `next_followup` |
| project | `area`, `parent`, `deadline`, `external_tracker_url`, `external_tracker_id`, `repo`, `repo_local` |
| task | `priority` (high/medium/low), `due`, `project`, `area`, `sync_source`, `external_tracker_url`, `external_tracker_id` |
| place | `city`, `category` |
| note | `topic`, `related_projects` |
| meeting | `project`, `attendees`, `source` (manual/fireflies/zoom/…) — только рабочие встречи |
| activity | `date`, `kind` (баня, поход, спорт, движ, праздник, поездка…), `place`, `attendees`, `with_me` (false — событие без тебя), `source`, `idea`, `skill` |
| idea | `warmth` (hot/warm/medium/cold), `url` |
| agent | `kind`, `schedule`, `entry_point`, `script`, `launchagent`, `secrets`, `last_run`, `last_status` |
| run | `agent`, `started`, `finished`, `duration_sec`, `summary` |
| inbox | `kind` (digest/question/alert/review/note), `requires_response` (bool), `priority` (high/medium/low), `agent`, `source`, `delivered` (bool), `deeplink` |

### Inbox — детали

- Папка `00_Inbox/`, префикс **IN**. Канал «агент → человек», цель inbox-zero.
- `kind` обязателен; `requires_response: true` подсвечивает запись на дашборде.
- `status: open` пока не разобрано; `answered/done/archived/cancelled` — после разбора.
- `delivered` — технический флаг доставки в мессенджер (ставит `notify_telegram.py`), не путать со `status`.
- Создавать через `_scripts/inbox.py` / `run.sh inbox-new`; архивирует [[AG002 Inbox Archiver]].
- Подробно — `06_Notes/N005 Inbox & Notifications.md`.

### Проекты — детали

- `area` — верхнеуровневая зона, совпадает с area-тегом (`work`, `personal`, …).
- `parent` — wikilink на area-карточку или родительский проект: `"[[A002 Work]]"`.
- `lifecycle: area` — для зон без дедлайна; `project` — для конкретных треков с outcome.
- `external_tracker_*` — заполнять, если у проекта есть зеркало во внешней системе (Asana, Linear, ClickUp, Jira). Конкретные id внешних систем хранить только здесь, не в правилах.
- `repo` — публичный URL git-репо; `repo_local` — локальный путь (опционально). Сам репозиторий **вне vault**.

### Задачи — синхронизация с внешними системами

Если задачи зеркалятся из внешнего трекера, дополнительные поля:

```yaml
sync_source: asana          # asana | linear | clickup | jira | github | manual
external_tracker_url: https://...
external_tracker_id: "1234567890"
asana_project_name: "..."   # если sync_source=asana
asana_section: "..."
asana_assignee: "..."
asana_resource_subtype: "..."   # task | milestone
```

Конвенция: автоматически создаются скриптом, человек правит `status` через сам трекер, не файл (read-only зеркало).

## Теги

Иерархия через `/` (nested tags):

- **Area-теги** верхнего уровня: `work`, `personal`, `home`, `travel` и т.п. (по твоим зонам).
- **Проект-теги:** `<AREA>/<project>` в lowercase: `work/landing`, `work/sales`, `home/repair`.
- **Функциональные** (кросс-cutting): `ai`, `dev`, `meeting`, `imported`, `важное`.

Где ставить:
- проект-карточка → свой проект-тег + area-тег: `tags: [work/landing, ai]`;
- встреча/заметка/задача — area или проект-тег + функциональные: `tags: [work/landing, meeting]`;
- идеи — свой словарь тегов (см. ниже), не смешивать с area.

## Идеи — пример словаря тегов (YAML)

Замени под себя:

`вдвоем`, `движ`, `для-меня`, `семья`, `покупка`, `обучение`, `мини-проект`, `группа`, `подарок`.

## Правки

- Сохранять структуру YAML; не удалять `id` / `type`.
- `type` в frontmatter = папка файла.
- Не менять префиксы (`A` для project, `AG` для agent, …) — на них завязаны Dataview и скрипты.
