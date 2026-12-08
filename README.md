# feelfreeOS

A second brain for people who work in Claude Code, Codex and Cursor: all your projects, people, meetings and notes in one local folder of Markdown files that any AI agent understands. Obsidian is an optional free viewer on desktop and phone.

Второй мозг для тех, кто работает в Claude Code, Codex и Cursor: проекты, люди, встречи и заметки — в одной локальной папке Markdown-файлов, которую понимает любой ИИ-агент. Obsidian — бесплатный просмотр с компьютера и телефона.

Author: **Marat Shan** · [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

Presentation (RU, PDF): [feelfreeos-v1-ru.pdf](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

## What is included

- Entity folders: `01_Daily` ... `09_Meetings`, `17_Activities` (personal events), plus `04_Agents` and `98_Runs`.
- Templates in `_templates/` with auto-ID assignment via Templater scripts.
- Registry `_meta/entity-registry.json` for deterministic IDs.
- Obsidian Base views (`!XX_*.base`) and project MOC.
- AI guidance files: `AGENTS.md`, `CLAUDE.md`, rules in `_meta/rules/` (`.cursor/rules/` are symlinks). Personal settings — `_meta/rules/personal.md`, not Cursor account User Rules (accounts can be shared).
- Starter automation scaffold in `_scripts/` (`run.sh`, launchd docs, examples).
- Google Sheets / Drive / Docs via API with a service account key — `_meta/modules/google-workspace/` (macOS and Windows).
- Optional role-separated Telegram → n8n → Claude Code module in
  `_meta/modules/telegram-claude-cli/`.

## Core principles

- Notes live only in typed folders (not in vault root).
- Every entity has `id`, `type`, `status`, `lifecycle`, `created` in frontmatter.
- Internal references use full wikilinks with IDs: `[[A001 Landing]]`.
- IDs are generated via QuickAdd + Templater + `_meta/entity-registry.json`.

## Quick start

1. Open vault in Obsidian.
2. Install/enable community plugins listed in `.obsidian/community-plugins.json`.
3. Verify Templater `user_scripts_folder` = `_templates/scripts`.
4. Open the folder in Cursor (or Claude Code) and write «настрой систему под меня» — the agent asks 5 questions and fills `_meta/rules/personal.md`.
5. Use QuickAdd choices to create new entities.
6. Open `Home.md` as your daily dashboard.

## Key files

- `Home.md` - dashboard (Dataview + Tasks).
- `06_Notes/N001 Vault Guide.md` - operational guide.
- `06_Notes/N002 Onboarding Setup.md` - first-run setup script (language + profile + tools + defaults).
- `.cursor/rules/` - machine-readable behavior rules for AI agents.
- `04_Agents/` + `98_Runs/` - automation catalog and run history.
- `_meta/modules/telegram-claude-cli/` - optional client deployment with owner/guest isolation.

## Author

Marat Shan — [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## License

[MIT + Commons Clause](LICENSE). Source-available: free to use for yourself and in your own work, to modify and to share. Selling the template or paid services built mainly on it (hosting, setup, consulting) is not allowed. Keep the copyright notice with the author's name in every copy.

Бесплатно для себя и своей работы, можно менять и делиться. Продавать шаблон или платные услуги на его основе нельзя. Указание автора обязательно.

Bundled Obsidian plugins keep their own licenses — see [NOTICE](NOTICE).
