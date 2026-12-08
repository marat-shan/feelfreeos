---
type: inbox
id: IN900
kind: note
status: open
requires_response: false
priority: low
agent: "[[AG900 Example Automation]]"
source: example
delivered: true
created: 2026-06-01
---

# Example inbox record

## Суть
Так выглядит запись inbox, которую кладёт агент. Это постоянный пример: `delivered: true` (не доставляется повторно), `kind: note` + `status: open` (не уезжает в авто-архив). Удалите его, когда разберётесь.

## Контекст
- `kind` задаёт тип: `digest` / `question` / `alert` / `review` / `note`.
- `requires_response: true` подсветит запись в разделе «Требуют ответа» на [[Home]] и в [[!00_inbox_moc]].
- Создавать записи: `./_scripts/run.sh inbox-new "..."` или `python3 _scripts/inbox.py`.
- Подробнее — [[N005 Inbox & Notifications]].

## Варианты ответа
- —

## Ответ
