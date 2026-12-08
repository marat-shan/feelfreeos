---
description: Плагины Obsidian, mobile/desktop, Copilot, Cmdr
alwaysApply: true
---

# Плагины

Включены (`.obsidian/community-plugins.json`): Templater, Dataview, Calendar, QuickAdd, Linter, Cmdr, Meta Bind, Tasks, Folder Notes, Buttons, Copilot, Tabs, Auto Link Title, Better Word Count.

## Dataview + Tasks

- Дашборд: `Home.md`.
- Задачи: чекбоксы `- [ ]` в заметках (Tasks plugin).

## Copilot

- API-ключи: `_keychainOnly: true` — **на каждом устройстве свой Keychain**, sync vault ключи **не переносит**.
- На телефоне: включить плагин, **Set Keys** → Save and Reload; Obsidian **1.11.4+**.
- Ribbon mobile: меню внизу справа (не левая полоска); Настройки → Внешний вид → Ribbon → Open Copilot Chat.
- `disableIndexOnMobile: true` — полный индекс QA на телефоне отключён; чат с ключами работает.

## Mobile vs desktop

- Плагины **устанавливаются и включаются на каждом устройстве**; sync vault ≠ установка.
- **QuickAdd / Templater / Cmdr** — `data.json` в git (см. исключения в `.gitignore`); после pull на iPhone команды `QuickAdd: Note` и ribbon Cmdr появляются без ручной настройки.
- **Copilot, textgenerator, better-word-count** — `data.json` **не** в git (ключи / device-local).
- `workspace.json` (desktop) и `workspace-mobile.json` (телефон) — **разные**; ribbon/панели настраиваются отдельно.
- Не править `.obsidian/workspace*.json` без запроса — личный UI.

## Прочее

- Вложения: paste → `_attachments/`; идеи: `_attachments/ideas/{id-lowercase}/`.
- `_import/` — только staging; удалять после миграции.
