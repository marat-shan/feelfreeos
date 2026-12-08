---
id: AG901
type: agent
status: draft
lifecycle: area
kind: n8n
schedule: "event-driven — Telegram webhook"
entry_point: "_meta/modules/telegram-claude-cli/docker-compose.example.yml"
script: "_meta/modules/telegram-claude-cli/sidecar/server.py"
launchagent:
secrets: [ANTHROPIC_API_KEY, CLI_SERVICE_TOKEN]
inputs:
  - "Allowed Telegram private chats and Forum topics"
  - "Owner read-write vault or guest read-only vault"
outputs:
  - "Telegram replies and requested result files"
  - "Validated owner changes after explicit write requests"
tags: [agent, demo, telegram, n8n, claude-cli]
created: 2026-09-18
last_run:
last_status:
---

# Telegram Claude CLI

> **TL;DR:** Optional Telegram interface that routes owner and guest requests to isolated Claude Code sidecars.

## Суть

The module keeps transport and credentials in n8n while Claude Code works directly with
the vault. Owner and guest execution are physically separated; write access is granted
only for an explicit current owner request.

## Что делает (алгоритм)

1. Accepts Telegram direct messages and private Forum topics.
2. Applies sender/chat allowlists and builds a tenant-scoped thread memory key.
3. Transcribes voice, stores documents/photos temporarily, and collects albums.
4. Routes owner to a read-write worker and guests to a read-only worker.
5. Polls the asynchronous job and formats Markdown as Telegram HTML.
6. Validates vault entity/frontmatter/registry changes and returns requested result files.

## Внешние инструменты

| Service | Purpose | Secret location |
|---|---|---|
| Telegram | Ingress and replies | n8n credential |
| OpenAI | Whisper transcription | n8n credential |
| Anthropic | Claude Code runtime | deployment env |
| Optional MCP | Client integrations | external JSON config |

## Расписание

Event-driven. The imported n8n workflow owns the Telegram webhook.

## Как запустить вручную

```bash
cd _meta/modules/telegram-claude-cli
docker compose --env-file /secure/path/telegram-cli.env \
  -f docker-compose.example.yml up -d --build
```

Import `n8n/feelfreeos-cli-telegram.workflow.json`, reconnect credentials, smoke-test, then
activate it.

## Как остановить / приостановить

Deactivate the n8n workflow, then:

```bash
docker compose --env-file /secure/path/telegram-cli.env \
  -f docker-compose.example.yml down
```

Keep this card `draft` until the client deployment is verified; use `paused` when a live
deployment is intentionally disabled.

## Как проверить что работает

Run `/help` and `/status`, compare owner/guest `/health`, verify a guest write attempt
produces no diff, then test voice, an album, and a requested result file. See the module
README for the complete smoke sequence.

## Как починить

| Symptom | Action |
|---|---|
| Telegram trigger is silent | Check the one-webhook-per-bot limitation and reactivate the trigger |
| Guest can write | Stop the stack; verify the guest vault mount is `ro` and read MCP is physical read-only |
| Claude session is missing | Let the automatic one-time stale-session recovery run or use owner `/new` |
| Workflow imports with red nodes | Reconnect Telegram/OpenAI credentials and check installed n8n node versions |
| Album yields multiple replies | Keep images within the four-second collection window |

## История изменений

- 2026-09-18 — Added as a neutral, optional demo module; demo 900-range IDs do not alter the registry.

## Последние запуски

```dataview
TABLE WITHOUT ID file.link AS Run, status, started, duration_sec AS "sec", summary
FROM "98_Runs"
WHERE contains(agent, "AG901")
SORT started DESC
LIMIT 10
```
