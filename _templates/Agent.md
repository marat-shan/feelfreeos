<%*
const id = await tp.user.next_entity_id('agent');
const fileTitle = tp.file.title.replace(/^untitled.*$/i, '').trim() || 'Untitled Agent';
const stem = `${id} ${fileTitle}`;
await tp.file.rename(stem);
const today = tp.date.now('YYYY-MM-DD');
-%>
---
id: <% id %>
type: agent
status: draft
lifecycle: area
kind: manual
schedule:
entry_point:
script:
launchagent:
secrets: []
inputs:
outputs:
tags: [agent]
created: <% today %>
last_run:
last_status:
---

# <% fileTitle %>

> **TL;DR:** одно предложение что делает агент и зачем.

## Суть

Что делает агент. Зачем нужен. Какую проблему решает.

## Что делает (алгоритм)

1. Шаг 1
2. Шаг 2
3. Шаг 3

## Внешние инструменты

| Сервис | Зачем | Где ключ |
|--------|-------|----------|
| External API | … | `API_TOKEN` |

## Расписание

- Когда срабатывает (cron / event / manual)
- Где зарегистрирован планировщик (LaunchAgent label / GitHub Actions workflow / нет)

## Как запустить вручную

```bash
./_scripts/run.sh <command>
```

## Как остановить / приостановить

- Способ 1: …
- Способ 2: …

## Как проверить что работает

- Где смотреть статус (`launchctl print`, GitHub Actions UI, `tail -f` лога)
- Что считать нормой (созданы файлы / нет ошибок / последний RUN не старше N дней)

## Как починить

| Симптом | Что делать |
|---------|-----------|
| Не находит API-ключ | Проверь `~/.cursor/mcp.json` или env |
| Push конфликт | `git pull --rebase --autostash` вручную |
| Прошёл день без запусков | `launchctl print gui/$(id -u)/<label>` — состояние LaunchAgent |

## История изменений

- YYYY-MM-DD — создан

## Последние запуски

```dataview
TABLE WITHOUT ID file.link AS Run, status, started, duration_sec AS "sec", summary
FROM "98_Runs"
WHERE contains(agent, "<% id %>")
SORT started DESC
LIMIT 10
```
