---
id: AG001
type: agent
status: draft
lifecycle: area
kind: cron-python
schedule: "*/15 * * * *"
entry_point: "./_scripts/run.sh inbox-flush"
script: _scripts/notify_telegram.py
launchagent: com.personal-os.inbox-telegram
secrets: [TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID]
inputs:
  - "00_Inbox/*.md (notes without delivered: true)"
outputs:
  - "Telegram messages to the user"
  - "00_Inbox notes stamped delivered: true"
tags: [agent, inbox, notifications, telegram]
created: 2026-06-01
last_run:
last_status:
---

# Inbox Telegram Delivery

> **TL;DR:** То, что агенты кладут в `00_Inbox/`, доставляется тебе в Telegram, чтобы важное не терялось.

## Суть

Основная доставка — **push в момент создания**: `write_inbox_item()` (`_scripts/_cron_common.py`) сразу шлёт запись в Telegram, в самих агентах кода не нужно. Этот плановый запуск (`inbox-flush`) — **fallback**: добивает записи, созданные без авто-доставки (ручной QuickAdd) или когда Telegram был недоступен.

## Что делает (алгоритм)

1. Читает env (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) из `~/.config/personal-os.env`.
2. Сканирует `00_Inbox/*.md` (служебные `!...` пропускает).
3. Берёт только `type: inbox`, `status: open`, без `delivered: true`.
4. Форматирует plain-text (`format_inbox_telegram`) и шлёт через `send_telegram()` (Markdown→plain на HTTP 400, best-effort).
5. Проставляет `delivered: true`, чтобы не слать повторно.

## Внешние инструменты

| Сервис | Зачем | Где ключ |
|--------|-------|----------|
| Telegram Bot API | доставка сообщений | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (env, вне vault) |

## Расписание

- LaunchAgent `com.personal-os.inbox-telegram`, каждые 15 минут (`*/15 * * * *`) — как страховка.
- Норма: записи приходят мгновенно при создании (push); flush лишь добивает пропущенное.

## Как запустить вручную

```bash
# разовое сообщение
./_scripts/run.sh notify "Тестовое сообщение"

# доставить всё новое из 00_Inbox
./_scripts/run.sh inbox-flush
```

## Как остановить / приостановить

- `launchctl unload -w ~/Library/LaunchAgents/com.personal-os.inbox-telegram.plist`
- или `status: paused` в этом frontmatter.

## Как проверить что работает

- `./_scripts/run.sh notify "ping"` → сообщение пришло в Telegram.
- `launchctl print gui/$(id -u)/com.personal-os.inbox-telegram` — состояние агента.

## Как починить

| Симптом | Что делать |
|---------|-----------|
| `TELEGRAM_*` not set | заполнить `~/.config/personal-os.env` (см. `_scripts/personal-os.env.example`) |
| Telegram API error | проверить токен у @BotFather и chat id у @userinfobot |
| Сообщения дублируются | проверить, что заметки получают `delivered: true` (право на запись) |
| Бот молчит | один раз написать боту `/start` в Telegram |

## История изменений

- 2026-06-01 — создан как канал доставки Inbox → Telegram.
- 2026-06-01 — push-доставка встроена в `write_inbox_item()`; этот агент стал fallback. Plain-text формат + Markdown→plain retry.

## Последние запуски

```dataview
TABLE WITHOUT ID file.link AS Run, status, started, duration_sec AS "sec", summary
FROM "98_Runs"
WHERE contains(agent, "AG001")
SORT started DESC
LIMIT 10
```
