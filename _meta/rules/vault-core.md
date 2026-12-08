---
description: Структура vault Personal OS, папки, корень, ссылки
alwaysApply: true
---

# Vault — структура и границы

Personal OS — Obsidian vault с типизированными сущностями, не кодовый репозиторий.

## Папки сущностей

| Папка | `type` | Шаблон |
|-------|--------|--------|
| `01_Daily` | daily | `_templates/Daily.md` |
| `02_People` | person | `Person.md` |
| `03_Projects` | project | `Project.md` |
| `04_Agents` | agent | `Agent.md` |
| `05_Tasks` | task | `Task.md` |
| `06_Notes` | note | `Note.md` |
| `07_Ideas` | idea | `Idea.md` |
| `08_Places` | place | `Place.md` |
| `09_Meetings` | meeting | `Meeting.md` (только рабочие встречи) |
| `17_Activities` | activity | `Activity.md` (личные события: баня, поход, ДР, тусовка; в том числе без тебя — `with_me: false`) |
| `98_Runs` | run | `Run.md` (создаются автоматически) |

Служебное: `_templates/`, `_meta/`, `_attachments/`, `_import/` (временно), `_scripts/`.

## Корень vault

В корне только: `Home.md`, `README.md`, `CHANGELOG.md`, `CLAUDE.md`, `AGENTS.md`, служебные `_…`. **Новые заметки — только в папках типов.** При изменении системы — дополнять `CHANGELOG.md`.

## Bases

В каждой папке типа: `!XX_<type>.base` — таблицы Obsidian Bases. Встраивание: `![[!07_ideas.base]]`.

## Ссылки

- Только `[[wikilinks]]` на **полное имя файла** с ID: `[[A001 Project Name]]`, `[[P001 Person Name]]`.
- H1 в теле **без** ID: `# Project Name`, не `# A001 Project Name`.
- Даты: `YYYY-MM-DD`.

## Дашборд

`Home.md` — Dataview/Tasks. Поля `type` и `status` в frontmatter должны быть согласованы, иначе запросы ломаются.

## Git / AI

- Не коммитить без явной просьбы пользователя.
- Не создавать тестовые файлы в vault.
- Отвечать пользователю на языке текущего диалога.
