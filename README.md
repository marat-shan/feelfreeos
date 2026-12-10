# 🧜‍♀️ feelfreeOS

**English** · [Русский](README.ru.md)

![feelfreeOS — a second brain as a graph in Obsidian](https://feelfree.shamar.site/files/feelfreeos-graph.webp)

### 🌐 [Website: feelfree.shamar.site →](https://feelfree.shamar.site/)

### 📄 [What it is and why — presentation (PDF, 11 slides) →](https://feelfree.shamar.site/files/feelfreeos-v1-en.pdf)

Also in Russian: [feelfreeos-v1-ru.pdf](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

## 🧜‍♀️ feelfreeOS is a "magic" folder on your computer — and AI agents love it 💙

A second brain for people who work in Claude Code, Codex and Cursor.

Projects, people, meetings, ideas and notes — in one folder on your computer.

Your AI agent reads it on its own: it knows everything you're working on, files new stuff where it belongs, and you never explain twice.

- **Life and work, one brain.** Family, health, fitness and habits sit right next to your projects, business and new ideas.
- **Local.** Plain `.md` files on your disk. Account banned? Open the folder in another agent and keep going.
- **Any agent.** Claude Code, Codex, Cursor — their rules are already in the folder.
- **Obsidian is optional.** Free, and a nice way to browse your base on desktop and phone.

Author: **Marat** · [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## 🌱 Start in 2 minutes

🩵 **Download.** Green **Code → Download ZIP** button at the top of this page, unzip somewhere handy (Documents or Desktop — as your working folder).

🩵 **Open the folder as a project** in Cursor, Claude Code or Codex.

💜 **Tell the agent:** `set up the system for me`.

The agent asks 5 short questions (language, name, what you do, city, tone) and tailors the base to you.

Then just work: tell the agent about projects, people and meetings — it creates the notes and links them.

**You need:** a Claude, ChatGPT or Cursor subscription (from $20/month). Obsidian is free if you want to browse the base visually. Nothing else.

## 🧠 How your second brain is organized

Your head shouldn't hold everything.

The base splits life and work into **types of things** — people, projects, meetings, ideas: one folder per type, one note per thing.

Every note has a permanent ID and links to others, so the agent finds context in seconds.

| Folder | What lives here | Why it matters |
|---|---|---|
| `00_Inbox` | Questions and alerts from agents that need your answer | One place to check — nothing gets lost in chats |
| `01_Daily` | Daily note: plans, thoughts, results of the day | The entry point: write anything here, the agent files it where it belongs |
| `02_People` | One note per person: who they are, history, agreements | "What did I promise Mike?" — answered in a second |
| `03_Projects` | One note per project: goal, milestones, decisions, files | Order across dozens or hundreds of projects |
| `05_Tasks` | Tasks, or a mirror of your task manager | Your agent sees what's on your plate |
| `06_Notes` | Knowledge: guides, research, how-tos | Learned once — reused forever |
| `07_Ideas` | Ideas, plans, things to try | Ideas stop dying in phone notes |
| `08_Places` | Places: cafes, offices, trips | Context for meetings and plans |
| `09_Meetings` | Work meetings: decisions, who promised what, deadlines | Every call turns into action, not forgotten talk |
| `17_Activities` | Personal events: hikes, birthdays, sports, parties | Personal life kept separate from work |
| `04_Agents` | A card for every automation: what it does, schedule, how to fix | You always know what runs for you |
| `98_Runs` | Run logs — only failures and real changes | Problems are visible, noise is not |

**🐚 Add anything you want.** The base grows with you: ask for a new note type — "add an Energy type" — and your agent sets up the folder, template, IDs and table view.

Recipes, wines, trips, workouts, clients, gift ideas for loved ones — anything you want to keep in order.

Or keep it simple and add a section to an existing type: say, "Kids & dates" in a person's note or "Budget" in a project.

A few examples that aren't in the template but take a minute to add:

| Type | What lives here | Why it matters |
|---|---|---|
| `Energy` | What inspires and recharges you: thoughts, quotes, songs, movies, people | Your own first-aid kit for low-energy days |
| `Media` | Books, movies, courses — with key ideas and takeaways | What you read actually sticks and gets used |
| `MediaFlow` | Saves from social media: reels, posts, threads — with transcripts and audio export | Your saves stop getting lost in bookmarks |
| `Skills` | Skills you're building: languages, sports, tools — with levels | Your agent knows your level, suggests the next step and tracks progress |

## 📦 `_scripts` — the agent keeps and reuses its work

When the agent solves a repeating task (import a table, send a digest, archive old items), it doesn't throw the solution away.

It saves a script to `_scripts/`, adds a card to `04_Agents/` and reuses it next time.

The system gets **better every day**: what took an hour once now runs in seconds.

- `run.sh` — one entry point for all scripts.
- `_cron_common.py` — shared helpers, so every new script is short and consistent.
- `launchd/` — run scripts on a schedule (macOS).
- Examples: `cron_example.py`, `import_example.py`, `inbox.py`, `notify_telegram.py`.

Rules for the agent live in `_meta/rules/`, ready-made modules (Google, Telegram) — in `_meta/modules/`.

## What's inside

- Entity folders (see the table above) with templates and Obsidian Base views.
- Templates in `_templates/` with automatic IDs.
- Registry `_meta/entity-registry.json` for permanent IDs.
- Obsidian Base views (`!XX_*.base`) and a project map.
- AI guidance files: `AGENTS.md`, `CLAUDE.md`, rules in `_meta/rules/` (`.cursor/rules/` are symlinks). Personal settings live in `_meta/rules/personal.md`, not in Cursor account User Rules (accounts can be shared).
- Starter automation kit in `_scripts/` (`run.sh`, schedules, examples).
- Google Sheets / Drive / Docs via API with a service account key — `_meta/modules/google-workspace/` (macOS and Windows).
- Optional Telegram: daily project summaries and analytics right in your messenger — `_meta/modules/telegram-claude-cli/`.

## 💎 Core principles

The base is a **digital mirror of your life.** Your life has people, projects, meetings, places and ideas — and so does the base, object for object. That's why it's easy to grasp, for you and for your agent.

- **Objects, just like the real world.** Person, project, meeting, place — each has its own type, template and fields (think Capacities). Your agent never has to guess where things go or where to look.
- **Atomic notes.** One note, one thing. Short and clear, easy to find, reuse and link. Your agent reads exactly what it needs, not walls of text.
- **Links beat hierarchies.** A meeting links to people and a project, an idea to a place. Open a person — see your entire history with them.
- **PARA: projects, areas, resources, archive.** Projects have a finish line, areas of life (health, family, money) don't. Done? Archived and out of your way.
- **The daily note is your inbox.** Dump thoughts, plans and wins into today's note — your agent routes them to the right objects.
- **Permanent IDs and order.** Every note has an ID (`P012`, `A005`) and `id`, `type`, `status`, `lifecycle`, `created` in frontmatter. Links use the full name with ID: `[[A001 Landing]]`. Notes live only in their typed folders, and your agent watches for duplicates and broken links.

## 💜 Obsidian setup (optional)

Obsidian is a free notes app for Mac, Windows, iPhone and Android.

It opens this same folder and shows your base the nice way: linked notes, the graph, tables, a calendar.

Your agent doesn't need it — it's for you, to browse and edit the base, including from your phone.

1. Open the folder as a vault in Obsidian.
2. Allow community plugins — they are already included in `.obsidian/plugins/`.
3. Verify Templater `user_scripts_folder` = `_templates/scripts`.
4. Use QuickAdd to create new entities.
5. Open `Home.md` as your daily dashboard.

## Key files

- `Home.md` — dashboard (Dataview + Tasks).
- `06_Notes/N001 Vault Guide.md` — guide to the base.
- `06_Notes/N002 Onboarding Setup.md` — first-run setup script.
- `_meta/rules/` — rules for AI agents. Claude Code reads them via `CLAUDE.md`, Codex via `AGENTS.md`, Cursor via `.cursor/rules/`.
- `04_Agents/` + `98_Runs/` — automation catalog and run history.
- `_meta/modules/telegram-claude-cli/` — Telegram: daily project summaries and analytics right in your messenger.

## Author

Marat — [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## License

[MIT + Commons Clause](LICENSE). Source-available: free to use for yourself and in your own work, to modify and to share. Selling the template or paid services built mainly on it (hosting, setup, consulting) is not allowed. Keep the copyright notice with the author's name in every copy.

Bundled Obsidian plugins keep their own licenses — see [NOTICE](NOTICE).
