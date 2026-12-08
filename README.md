# feelfreeOS

**English** · [Русский](README.ru.md)

![feelfreeOS — a second brain as a graph in Obsidian](https://feelfree.shamar.site/files/feelfreeos-graph.gif)

### 📄 [What it is and why — presentation (PDF, 11 slides) →](https://feelfree.shamar.site/files/feelfreeos-v1-en.pdf)

Also in Russian: [feelfreeos-v1-ru.pdf](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

A second brain for people who work in Claude Code, Codex and Cursor. Projects, people, meetings, ideas and notes live in one folder on your computer. Your AI agent reads it on its own: it knows all your context, files new things in the right place, and you never have to explain twice.

- **Local.** Plain `.md` files on your disk. Account banned? Open the folder in another agent and keep working.
- **Any agent.** Claude Code, Codex, Cursor — the rules for them are already in the folder.
- **Obsidian is optional.** Free, a nice way to browse the base on desktop and phone.
- **Life and work, one brain.** Family, health, fitness and habits sit right next to your projects, business and new ideas.

Author: **Marat Shan** · [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## Start in 2 minutes

1. **Download.** Green **Code → Download ZIP** button at the top of this page, unzip anywhere. Or `git clone https://github.com/marat-shan/feelfreeos.git`.
2. **Open the folder** in Cursor, Claude Code or Codex.
3. **Tell the agent:** `set up the system for me`.

The agent asks 5 short questions (language, name, what you do, city, tone) and tailors the base to you. Then just work: tell the agent about projects, people and meetings — it creates the notes and links them.

**You need:** a Claude, ChatGPT or Cursor subscription (from $20/month). Obsidian is free if you want to browse the base visually. Nothing else.

## How your second brain is organized

Your head shouldn't hold everything. The base splits life and work into **types of things** — people, projects, meetings, ideas — one folder per type, one note per thing. Every note has a permanent ID and links to others, so the agent finds context in seconds instead of you re-explaining it.

| Folder | What lives here | Why it matters |
|---|---|---|
| `00_Inbox` | Questions and alerts from agents that need your answer | One place to check — nothing gets lost in chats |
| `01_Daily` | Daily note: plans, thoughts, results of the day | The entry point: write anything here, the agent files it where it belongs |
| `02_People` | One note per person: who they are, history, agreements | "What did I promise Oleg?" — answered in a second |
| `03_Projects` | One note per project: goal, milestones, decisions, files | Order across dozens or hundreds of projects |
| `05_Tasks` | Tasks, or a mirror of your task manager | Agent sees what's on your plate |
| `06_Notes` | Knowledge: guides, research, how-tos | Learned once — reused forever |
| `07_Ideas` | Ideas, plans, things to try | Ideas stop dying in phone notes |
| `08_Places` | Places: cafes, offices, trips | Context for meetings and plans |
| `09_Meetings` | Work meetings: decisions, who promised what, deadlines | Every call turns into actions, not forgotten talk |
| `17_Activities` | Personal events: hikes, birthdays, sports, parties | Personal life kept separate from work |
| `04_Agents` | A card for every automation: what it does, schedule, how to fix | You always know what runs for you |
| `98_Runs` | Run logs — only failures and real changes | Problems are visible, noise is not |

**Easy to add.** These types aren't in the template yet, but your agent sets up any of them from one request ("add an Energy type"): folder, template, IDs and table view.

| Type | What lives here | Why it matters |
|---|---|---|
| `Energy` | What inspires and recharges you: thoughts, quotes, songs, movies, people | Your own first-aid kit for low-energy days |
| `Media` | Books, movies, courses — with key ideas and takeaways | What you read actually sticks and gets used |
| `MediaFlow` | Saves from social media: reels, posts, threads | Set up auto-export of your saves — no more graveyard of bookmarks |
| `Skills` | Skills you're building: languages, sports, tools — with levels | Your agent knows your level, suggests the next step and tracks progress |

## `_scripts` — the agent keeps and reuses its work

When the agent solves a repeating task (import a table, send a digest, archive old items), it doesn't throw the solution away. It saves a script to `_scripts/`, adds a card to `04_Agents/` and reuses it next time. The system gets **better every day**: what took an hour once now runs in seconds.

- `run.sh` — one entry point for all scripts.
- `_cron_common.py` — shared helpers, so every new script is short and consistent.
- `launchd/` — run scripts on a schedule (macOS).
- Examples: `cron_example.py`, `import_example.py`, `inbox.py`, `notify_telegram.py`.

Rules for the agent live in `_meta/rules/`, ready-made modules (Google, Telegram) — in `_meta/modules/`.

## What is included

- Entity folders (see the table above) with templates and Obsidian Base views.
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
