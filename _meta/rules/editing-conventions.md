---
description: Как AI редактирует vault — объём, frontmatter, коммиты
alwaysApply: true
---

# Редактирование vault (AI)

## Делать

- Минимальный diff; не трогать несвязанные заметки.
- Сохранять YAML frontmatter и согласованность `type` / папки / `id`.
- Использовать `[[wikilinks]]` с полным именем файла.
- Новые сущности — через описание QuickAdd/Templater или правку шаблонов/registry, не «ручной» файл без ID в корне.

## Не делать

- Заметки в корне (кроме явного запроса).
- Бинарники в `07_Ideas/` — только `_attachments/`.
- Ломать Dataview на `Home.md` и `.base` без запроса.
- Git commit / push без явной просьбы.
- Тестовые `*test*` / `*spec*` файлы в vault.
- Массовое изменение `.obsidian/workspace*.json`, API-ключей Copilot.

## Объём ответов

Пропорционально задаче; для обзора vault ссылаться на `README.md`, `N001 Vault Guide`, `.cursor/README.md`.

## PHP/код

В этом vault нет PHP-приложения; правило PHPDoc из глобальных user rules **не применяется** к markdown-заметкам.
