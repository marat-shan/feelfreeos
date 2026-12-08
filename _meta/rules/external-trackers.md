---
description: Как описать внешний task tracker (Asana / Linear / Jira / ClickUp / GitHub) для AI
alwaysApply: false
---

# Внешние таск-трекеры

Personal OS в Obsidian, оперативные задачи — во внешнем трекере (Asana, Linear, Jira, ClickUp и т.п.). Vault — каталог сущностей, трекер — поток задач.

## Конвенция

1. **Один трекер на одну зону жизни** (например, личный — Asana, рабочий — Linear). Не плодить.
2. Каждой доске в vault соответствует **area-карточка** в `03_Projects/A00x` (`lifecycle: area`) с полями:
   - `external_tracker_url` — URL доски/проекта в трекере
   - `external_tracker_id` — стабильный ID (gid, slug, project id)
   - сервис-specific поля при необходимости (`asana_project_gid`, `linear_team_id`, …)
3. Задачи синхронизируются в `05_Tasks/T{NNN}` **read-only** скриптом (`_scripts/cron_*.py`). Человек правит задачу в трекере, не в файле. Поле `sync_source` = название сервиса.
4. В заметках сущностей — `[[wikilink на T{NNN}]]` или permalink на задачу в трекере. Без автосинка двух источников.

## Что AI должен знать про конкретный трекер

Для каждого подключённого трекера создай отдельный файл правила (например, `.cursor/rules/asana-mcp.mdc`, `.cursor/rules/linear-mcp.mdc`) или единый `integrations.md` в `06_Notes/N00x` со структурой:

| Поле | Что писать |
|------|-----------|
| MCP / API | как AI обращается к трекеру (имя MCP-сервера, env-переменная с токеном) |
| Workspaces | список ID, имён, к чему привязаны (личное / работа) |
| Доски | таблица: имя доски, gid, workspace, area-карточка в vault |
| Секции/статусы | конвенция: куда класть новые задачи (Inbox / Focus / week NN), какой статус закрывает |
| Что AI можно делать без подтверждения | например: смотреть, читать. Создание/закрытие — только по явной просьбе. |
| Что AI делать нельзя | смешивать workspaces, плодить дубли, выкладывать токены |

## Хранение секретов

- API-токены — **только** в `~/.cursor/mcp.json` (MCP) или `~/.config/<app>.env` (cron-скрипты).
- В vault — **никогда** (даже зашифровано).
- В git — никогда. `.gitignore` должен исключать локальные env-файлы.

## AI policy

- Не создавать/закрывать задачи во внешнем трекере без явной просьбы.
- Не смешивать рабочую и личную доску (gid одного workspace не должен попасть в другой).
- При создании задачи через MCP всегда указывать секцию явно — не полагаться на default.
- При сомнении в workspace — спросить, не угадывать.

## Пример: Asana через MCP

В `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "asana": {
      "command": "npx",
      "args": ["-y", "@roychri/mcp-server-asana"],
      "env": {
        "ASANA_ACCESS_TOKEN": "<PAT>"
      }
    }
  }
}
```

Инструменты — с префиксом `asana_…` (`asana_list_workspaces`, `asana_search_tasks`, `asana_create_task`, `asana_update_task`).

Один PAT может видеть несколько workspaces — это нормально, не нужно делать несколько MCP-серверов.

Перед использованием — `asana_list_workspaces` чтобы получить gid'ы, дальше сохранить их в area-карточки vault, **не в правила**.
