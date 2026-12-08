---
id: AG002
type: agent
status: draft
lifecycle: area
kind: cron-python
schedule: "0 3 * * *"
entry_point: "./_scripts/run.sh inbox-archive"
script: _scripts/cron_inbox_archive.py
launchagent: com.personal-os.inbox-archive
secrets: []
inputs:
  - "00_Inbox/*.md"
outputs:
  - "00_Inbox/_archive/YYYY-MM/*.md (moved)"
tags: [agent, inbox, automation]
created: 2026-06-01
last_run:
last_status:
---

# Inbox Archiver

> **TL;DR:** Держит `00_Inbox` близким к inbox-zero: закрытые и устаревшие записи уезжают в `_archive/YYYY-MM/`.

## Суть

Корень `00_Inbox` должен быть почти пустым — только то, что требует внимания. Этот агент раз в сутки убирает разобранное и протухшие сводки, чтобы дашборд оставался релевантным. Wikilinks продолжают работать (Obsidian резолвит по имени файла).

## Что делает (алгоритм)

1. Сканирует `00_Inbox/*.md` (служебные `!...` и `_archive/` пропускает).
2. Архивирует записи со `status`: `done` / `archived` / `cancelled` / `answered`.
3. Архивирует открытые `kind: digest` старше 7 дней.
4. Перемещает в `00_Inbox/_archive/{YYYY-MM}/` по месяцу из `created`.

## Внешние инструменты

| Сервис | Зачем | Где ключ |
|--------|-------|----------|
| — | работает только с файлами vault | — |

## Расписание

- LaunchAgent `com.personal-os.inbox-archive`, ежедневно 03:00 (`0 3 * * *`).
- Норма: в корне `00_Inbox` остаются только открытые актуальные записи.

## Как запустить вручную

```bash
./_scripts/run.sh inbox-archive
```

## Как остановить / приостановить

- `launchctl unload -w ~/Library/LaunchAgents/com.personal-os.inbox-archive.plist`
- или `status: paused` в этом frontmatter.

## Как проверить что работает

- `./_scripts/run.sh inbox-archive` → вывод `archived=N`.
- `ls 00_Inbox/_archive/` — появляются папки по месяцам.

## Как починить

| Симптом | Что делать |
|---------|-----------|
| Ничего не архивируется | проверить, что у записей есть `status`/`created` во frontmatter |
| Архивирует лишнее | проверить статусы; открытые не-digest не трогаются |
| Сломались ссылки | не должны — Obsidian резолвит по имени; проверить дубликаты имён |

## История изменений

- 2026-06-01 — создан.

## Последние запуски

```dataview
TABLE WITHOUT ID file.link AS Run, status, started, duration_sec AS "sec", summary
FROM "98_Runs"
WHERE contains(agent, "AG002")
SORT started DESC
LIMIT 10
```
