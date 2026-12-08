---
id: RUN___
type: run
agent: "[[AG___]]"
status: ok
started:
finished:
duration_sec:
summary:
created:
tags: [run]
---

# Run summary

Шаблон создаётся **автоматически** скриптами в `_scripts/`. Не правь руками.

Поля:

- `agent`: wikilink на карточку агента в `04_Agents/`
- `status`: `ok` | `fail` | `skip` | `partial`
- `started` / `finished`: ISO 8601 в локальной timezone
- `duration_sec`: число секунд
- `summary`: одна строка вроде `created=1 updated=1 skipped=3`

В теле — что было сделано, ссылки на созданные сущности, ошибки если были.
