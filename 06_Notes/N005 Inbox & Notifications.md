---
id: N005
type: note
status: active
lifecycle: resource
topic: notifications
related_projects: []
tags: [guide, inbox, notifications]
created: 2026-06-01
---

# Inbox & Notifications

`00_Inbox/` — единый канал «агент → человек». Все автоматизации пишут сюда, человек разбирает в одном месте. Цель — **inbox-zero**: корень почти всегда пуст, разобранное уходит в архив.

Просмотр — [[!00_inbox_moc|Inbox MOC]] + подсветка на [[Home]].

## Алгоритм

1. **Создание.** Агент (или человек вручную) кладёт запись `IN{NNN} ....md` со `status: open`. Helper `_scripts/inbox.py` выдаёт ID, заполняет frontmatter и генерит `deeplink` для быстрого открытия.
2. **Классификация** по `kind`:
   - `digest` — сводка,
   - `question` — нужен ответ,
   - `alert` — что-то сломалось,
   - `review` — итог проверки,
   - `note` — ручная заметка.
   Плюс `requires_response: true` (ждёт ответа, подсвечивается) и `priority: high|medium|low`.
3. **Разбор человеком.** Читаешь запись, при необходимости открываешь `deeplink`, пишешь ответ в `## Ответ`, разносишь в задачи `05_Tasks/`.
4. **Смена статуса вручную:**
   - `answered` — ответил, без отдельной задачи,
   - `done` — разнёс в задачу/работу,
   - `archived` — прочитал, делать ничего не надо,
   - `cancelled` — неактуально.
5. **Авто-архивация.** Раз в сутки [[AG002 Inbox Archiver]] переносит закрытые и устаревшие записи в `00_Inbox/_archive/YYYY-MM/`. Открытые `digest` старше 7 дней — тоже. `[[wikilinks]]` продолжают работать.

## Структура записи

```yaml
---
type: inbox
id: IN001
kind: question          # digest | question | alert | review | note
status: open            # open | answered | done | archived | cancelled
requires_response: true
priority: high          # high | medium | low
agent: "[[AG010 ...]]"  # источник (или пусто, если вручную)
source: ""              # доп. контекст источника
delivered: false        # тех. флаг доставки в мессенджер
deeplink: "obsidian://open?vault=...&file=..."
created: 2026-06-01
---
```

Тело: `## Суть` · `## Контекст` · `## Варианты ответа` · `## Ответ`.

## Как создавать записи

```python
# из кода агента (Python) — единая точка входа, авто-отправка в Telegram
from _cron_common import write_inbox_item

write_inbox_item(
    title="Approve budget?",
    kind="question",
    requires_response=True,
    priority="high",
    agent="[[AG010 ...]]",
    body="Детали...",
)
```

```bash
# вручную из CLI (тоже шлёт в Telegram; --no-notify отключает)
./_scripts/run.sh inbox-new "Согласовать бюджет"
```

Вручную через QuickAdd: choice **Inbox** (`kind: note` по умолчанию, потом поправить поля).

## Доставка в мессенджер (Telegram)

Авто-отправка встроена в `write_inbox_item()` (`_scripts/_cron_common.py`): **любая** IN-запись от любого агента после создания файла сразу уходит в бота — в самих агентах ничего править не нужно.

- Формат — plain text (`format_inbox_telegram`), чтобы не ломаться на спецсимволах:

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
- Надёжность: `send_telegram()` при ошибке Markdown (HTTP 400) повторяет без разметки; доставка **best-effort** — сбой Telegram не ломает запись в vault.
- Отключить для записи: `write_inbox_item(..., notify_telegram=False)` (или `inbox.py --no-notify`).
- После отправки — `delivered: true` (статус разбора `status` это не меняет).
- Fallback-канал — [[AG001 Inbox Telegram Delivery]] (`./_scripts/run.sh inbox-flush`): добивает записи, созданные без авто-доставки (ручной QuickAdd) или когда Telegram был недоступен.
- Разовое сообщение: `./_scripts/run.sh notify "текст"`.
- Конфиг (вне vault, не в git): `~/.config/personal-os.env` (см. `_scripts/personal-os.env.example`):
  - `TELEGRAM_BOT_TOKEN` — от @BotFather,
  - `TELEGRAM_CHAT_ID` — от @userinfobot.

## Настройка во время onboarding

На финальном (опциональном) шаге setup агент предлагает подключить канал. Если пользователь согласен — присылает токен бота и chat id, агент сохраняет их в `~/.config/personal-os.env` и проверяет тестовым сообщением. См. [[N002 Onboarding Setup]].

## Другие каналы

Базовый канал — Telegram. По той же схеме можно добавить WhatsApp / email / иной мессенджер: отдельный скрипт доставки + своя `AG{NNN}` карточка; конфиг тоже вне vault.
