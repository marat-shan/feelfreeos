# feelfreeOS

**English** · [Русский](README.ru.md)

### 📄 [What it is and why — presentation (PDF, in Russian) →](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

A second brain for people who work in Claude Code, Codex and Cursor. Projects, people, meetings, ideas and notes live in one folder on your computer. Your AI agent reads it on its own: it knows all your context, files new things in the right place, and you never have to explain twice.

- **Local.** Plain `.md` files on your disk. Account banned? Open the folder in another agent and keep working.
- **Any agent.** Claude Code, Codex, Cursor — the rules for them are already in the folder.
- **Obsidian is optional.** Free, a nice way to browse the base on desktop and phone.

Author: **Marat Shan** · [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## Start in 2 minutes

1. **Download.** Green **Code → Download ZIP** button at the top of this page, unzip anywhere. Or `git clone https://github.com/marat-shan/feelfreeos.git`.
2. **Open the folder** in Cursor, Claude Code or Codex.
3. **Tell the agent:** `set up the system for me`.

The agent asks 5 short questions (language, name, what you do, city, tone) and tailors the base to you. Then just work: tell the agent about projects, people and meetings — it creates the notes and links them.

**You need:** a Claude, ChatGPT or Cursor subscription (from $20/month). Obsidian is free if you want to browse the base visually. Nothing else.

## What is included

- Entity folders: `01_Daily` ... `09_Meetings`, `17_Activities` (personal events), plus `04_Agents` and `98_Runs`.
- Templates in `_templates/` with auto-ID assignment via Templater scripts.
- Registry `_meta/entity-registry.json` for deterministic IDs.
- Obsidian Base views (`!XX_*.base`) and project MOC.
- AI guidance files: `AGENTS.md`, `CLAUDE.md`, rules in `_meta/rules/` (`.cursor/rules/` are symlinks). Personal settings — `_meta/rules/personal.md`, not Cursor account User Rules (accounts can be shared).
- Starter automation scaffold in `_scripts/` (`run.sh`, launchd docs, examples).
- Google Sheets / Drive / Docs via API with a service account key — `_meta/modules/google-workspace/` (macOS and Windows).
- Optional role-separated Telegram → n8n → Claude Code module in `_meta/modules/telegram-claude-cli/`.

## Core principles

- Notes live only in typed folders (not in vault root).
- Every entity has `id`, `type`, `status`, `lifecycle`, `created` in frontmatter.
- Internal references use full wikilinks with IDs: `[[A001 Landing]]`.
- IDs are generated via QuickAdd + Templater + `_meta/entity-registry.json`.

## Obsidian setup (optional)

1. Open the folder as a vault in Obsidian.
2. Allow community plugins — they are already included in `.obsidian/plugins/`.
3. Verify Templater `user_scripts_folder` = `_templates/scripts`.
4. Use QuickAdd choices to create new entities.
5. Open `Home.md` as your daily dashboard.

## Key files

- `Home.md` - dashboard (Dataview + Tasks).
- `06_Notes/N001 Vault Guide.md` - operational guide.
- `06_Notes/N002 Onboarding Setup.md` - first-run setup script.
- `.cursor/rules/` - machine-readable behavior rules for AI agents.
- `04_Agents/` + `98_Runs/` - automation catalog and run history.
- `_meta/modules/telegram-claude-cli/` - optional client deployment with owner/guest isolation.

## Author

Marat Shan — [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## License

[MIT + Commons Clause](LICENSE). Source-available: free to use for yourself and in your own work, to modify and to share. Selling the template or paid services built mainly on it (hosting, setup, consulting) is not allowed. Keep the copyright notice with the author's name in every copy.

Bundled Obsidian plugins keep their own licenses — see [NOTICE](NOTICE).
