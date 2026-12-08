# Cursor — правила vault Personal OS

Правила для AI лежат в видимой папке **`_meta/rules/*.md`** — её возит Obsidian Sync и видит Claude Code. `.cursor/rules/*.mdc` — симлинки на них, чтобы их находил Cursor. Править — только в `_meta/rules/`. Новое правило = файл `_meta/rules/<имя>.md` + симлинк `.cursor/rules/<имя>.mdc` → `../../_meta/rules/<имя>.md`.

Личные настройки (язык, тон, роль) — в `_meta/rules/personal.md`, **не** в User Rules аккаунта Cursor: аккаунт может быть общим на несколько человек.

Windows: если симлинки не создались, скопировать файлы `_meta/rules/*.md` в `.cursor/rules/` с расширением `.mdc`.

| Файл | Когда применяется |
|------|------------------|
| [personal.mdc](rules/personal.mdc) | Всегда — профиль и тон (заполняет onboarding) |
| [vault-core.mdc](rules/vault-core.mdc) | Всегда |
| [google-api.mdc](rules/google-api.mdc) | Всегда — Google Таблицы, Диск, Документы только по API |
| [create-notes.mdc](rules/create-notes.mdc) | Всегда |
| [entities-frontmatter.mdc](rules/entities-frontmatter.mdc) | Заметки в `01_`…`09_`, `17_` и `98_` |
| [obsidian-plugins.mdc](rules/obsidian-plugins.mdc) | Всегда |
| [import-scripts.mdc](rules/import-scripts.mdc) | `_import/`, `_scripts/` |
| [editing-conventions.mdc](rules/editing-conventions.mdc) | Всегда |
| [agent-cards.mdc](rules/agent-cards.mdc) | `04_Agents/`, `98_Runs/`, `_scripts/` |
| [external-trackers.mdc](rules/external-trackers.mdc) | Когда подключается внешний task tracker |
| [onboarding-setup.mdc](rules/onboarding-setup.mdc) | Первый запуск: 5 вопросов → `personal.md` |
| [content-machine.mdc](rules/content-machine.mdc) | Контент-машина: стратегия, воронка, Idea Bank, публикации, советы агента |

Дублирует и дополняет [AGENTS.md](../AGENTS.md), [CLAUDE.md](../CLAUDE.md), [README.md](../README.md).  
При расхождении приоритет: **конкретное правило в `.mdc`** → AGENTS.md → CLAUDE.md → README.

**Точка входа vault:** [Home.md](../Home.md) · **Гайд:** [N001 Vault Guide](../06_Notes/N001%20Vault%20Guide.md)

## Где хранить секреты

- API-токены / ключи MCP — `~/.cursor/mcp.json` или `~/.config/<app>.env` (за пределами vault).
- В vault никогда не коммитить токены. `.gitignore` уже исключает `*.env`, `credentials/*.json`.
