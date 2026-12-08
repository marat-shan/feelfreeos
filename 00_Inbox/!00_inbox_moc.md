---
type: moc
status: active
lifecycle: area
created: 2026-06-01
tags: [moc, inbox]
---

# 00_Inbox — Map of Content

Единый канал «агент → человек». Все автоматизации пишут сюда; человек разбирает в одном месте. Цель — **inbox-zero**. Табличный список — [[!00_inbox.base|.base]]. Механика — [[N005 Inbox & Notifications]].

---

## Требуют ответа

```dataview
TABLE WITHOUT ID
  file.link AS Запись,
  priority AS Приоритет,
  agent AS Источник,
  created AS Создан
FROM "00_Inbox"
WHERE type = "inbox" AND status = "open" AND requires_response = true
SORT priority ASC, created ASC
```

## FYI (открытые, без ответа)

```dataview
TABLE WITHOUT ID
  file.link AS Запись,
  kind AS Тип,
  agent AS Источник,
  created AS Создан
FROM "00_Inbox"
WHERE type = "inbox" AND status = "open" AND requires_response = false
SORT created DESC
```

## По агенту-источнику

```dataview
TABLE WITHOUT ID
  rows.file.link AS Записи
FROM "00_Inbox"
WHERE type = "inbox" AND status = "open"
GROUP BY choice(agent != null AND agent != "", agent, "— вручную —") AS Источник
SORT Источник ASC
```

## Свежие (7 дней)

```dataview
TABLE WITHOUT ID
  file.link AS Запись,
  kind AS Тип,
  status AS Статус
FROM "00_Inbox"
WHERE type = "inbox" AND created >= date(today) - dur(7 days)
SORT created DESC
```

## Архив

```dataview
TABLE WITHOUT ID
  file.link AS Запись,
  kind AS Тип,
  status AS Статус,
  created AS Создан
FROM "00_Inbox"
WHERE type = "inbox" AND (status = "archived" OR status = "done" OR status = "cancelled")
SORT created DESC
LIMIT 30
```

---

## Конвенции

- Префикс **IN**, файл `IN{NNN} ....md`.
- `kind`: `digest` · `question` · `alert` · `review` · `note`.
- `status`: `open` → `answered` / `done` / `archived` / `cancelled`.
- `requires_response: true` — подсвечивается, ждёт ответа.
- `priority`: `high` / `medium` / `low`.
- Ответ — в секции `## Ответ`; разбор — в задачи `05_Tasks/`.
- Авто-архивация: [[AG002 Inbox Archiver]] переносит закрытые/устаревшие в `00_Inbox/_archive/YYYY-MM/`.
- Доставка наружу (Telegram): [[AG001 Inbox Telegram Delivery]].

## Дублирование в Telegram

Каждая IN-запись после создания **автоматически** уходит в Telegram-бота — это встроено в `write_inbox_item()` (`_scripts/_cron_common.py`). Любой агент (Morning Digest, Meeting Inbox, Finance Recon, AI Map и т.д.), вызывающий этот helper, шлёт уведомление без своего кода.

- Формат сообщения — plain text (`format_inbox_telegram`), чтобы не ломаться на спецсимволах в заголовках:

```
❓ Inbox · question · требует ответа
IN999 Заголовок
<Суть>
Варианты:
- ...
агент: ... · приоритет: ...
Открыть: <deeplink>
```

- Эмодзи по типу: digest 📋 · question ❓ · alert 🚨 · review 🔍 · note 📝.
- Надёжность: `send_telegram()` при ошибке Markdown (HTTP 400) повторяет без разметки; доставка best-effort — сбой Telegram не ломает запись в vault.
- Отключить для конкретной записи: `write_inbox_item(..., notify_telegram=False)`.
- После отправки запись помечается `delivered: true`. Плановый `./_scripts/run.sh inbox-flush` ([[AG001 Inbox Telegram Delivery]]) — fallback для записей, созданных без авто-доставки (ручной QuickAdd) или когда Telegram был недоступен.
- Ключи (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) — только в `~/.config/personal-os.env` (вне vault, вне git).
