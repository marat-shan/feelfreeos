# Obsidian Vault — feelfreeOS

Human-readable overview: [README.md](README.md). 
Rules for AI live in `_meta/rules/*.md` (visible folder, synced by Obsidian Sync); `.cursor/rules/*.mdc` are symlinks to them. Edit only `_meta/rules/`. Overview: [.cursor/README.md](.cursor/README.md).

Always-on rules:

- @_meta/rules/personal.md
- @_meta/rules/vault-core.md
- @_meta/rules/create-notes.md
- @_meta/rules/editing-conventions.md
- @_meta/rules/onboarding-setup.md
- @_meta/rules/google-api.md

## Structure

| Folder | Type | Template | Description |
|---|---|---|---|
| 01_Daily | daily | Daily.md | Daily notes, auto-created via Calendar plugin |
| 02_People | person | Person.md | CRM: contacts, followups, facts |
| 03_Projects | project | Project.md / Project Area.md | Active projects with outcomes and next actions |
| 04_Agents | agent | Agent.md | Automation catalog: scripts, workflows, plugins. Each AG{NNN} card contains alg, schedule, how to fix |
| 05_Tasks | task | Task.md | Standalone tasks linked to projects |
| 06_Notes | note | Note.md | Knowledge notes, research, resources |
| 07_Ideas | idea | Idea.md | Ideas, activities, purchases, travel plans |
| 08_Places | place | Place.md | Locations, districts, cities |
| 09_Meetings | meeting | Meeting.md | Work meetings: agenda, action items, decisions |
| 17_Activities | activity | Activity.md | Personal events: sauna, hike, party, birthday (also without you — `with_me: false`) |
| 98_Runs | run | Run.md | Auto-generated run logs from agents. Filename: `RUN{NNN}_YYYY-MM-DD_HH-MM_<agent>_<status>.md` |

Templates live in `_templates/`.

**Bases:** each entity folder has `!XX_<type>.base` (Obsidian Bases plugin) — filtered table views.

## How to create notes

**QuickAdd** is the primary way to create notes (NOT Templater "Create new note from template").

`Cmd+P` -> type "QuickAdd" -> select the type (Person, Project, Task, etc.) -> enter name -> done.

QuickAdd handles naming and folder placement automatically. Each choice maps to a template + target folder.

## Entity IDs (filename prefix)

Every entity has a stable ID in **filename** and **frontmatter** (`id:`):

| Type | Prefix | Example filename |
|------|--------|------------------|
| daily | D | `2026-05-25.md` (date only; `id: D002` in frontmatter) |
| person | P | `P001 Anna.md` |
| project | A | `A001 Landing.md` |
| agent | AG | `AG001 Daily Digest.md` |
| place | L | `L001 Istanbul.md` |
| task | T | `T001 ....md` |
| note | N | `N001 Vault Guide.md` |
| idea | I | `I038 Beach trip November.md` |
| meeting | M | `M001 2026-05-25 Sync....md` |
| activity | ACT | `ACT001 Hike.md` |
| run | RUN | `RUN001_2026-05-26_18-47_digest_ok.md` (auto-generated) |

Next numbers: `_meta/entity-registry.json`. New notes via QuickAdd + Templater auto-assign (`_templates/scripts/next_entity_id.js`).

**Attachments:** `_attachments/{type}/{id-lowercase}/` (e.g. `_attachments/ideas/i038/image.png`). Default paste folder: `_attachments` (Obsidian settings).

**Import staging:** `_import/` — temporary only, delete after migration.

## Frontmatter conventions

Every note has YAML frontmatter with at minimum:
- `id` — entity ID (D001, P001, I038, …)
- `type` — matches the folder (person, project, task, note, place, meeting, idea, daily, agent, run)
- `status` — active, done, todo, archived. For ideas: 🧭 (backlog), planned, repeat, done, cancelled. For agents: active, paused, archived, draft.
- `lifecycle` — PARA category: project (has end date), area (ongoing), resource (reference), archive
- `created` — date in YYYY-MM-DD

Additional fields by type:
- **person**: city, importance, last_contact, next_followup
- **project**: area, parent, deadline, external_tracker_url, external_tracker_id, repo
- **task**: priority (high/medium/low), due, project, area, sync_source, external_tracker_url
- **place**: city, category
- **note**: topic, related_projects
- **meeting**: project, attendees, source
- **idea**: warmth (hot/warm/medium/cold), url
- **agent**: kind, schedule, entry_point, script, launchagent, secrets, last_run, last_status
- **run**: agent, started, finished, duration_sec, summary

Detailed rules: [.cursor/rules/entities-frontmatter.mdc](.cursor/rules/entities-frontmatter.mdc).

## Dataview & Tasks

Home.md is the dashboard — shows active projects, people due for followup, open tasks, recent notes.

Dataview queries filter by `type` and `status` fields. Keep frontmatter consistent or queries break.

Tasks plugin tracks `- [ ]` checkboxes across all files.

## Key plugins

Templater, Dataview, Tasks, Calendar, QuickAdd, Meta Bind, Linter, Buttons, Cmdr, Folder Notes, Auto Link Title.

## Linking

Use `[[wikilinks]]` to connect people, projects, places, notes. The graph builds automatically.

Reference the **full filename including ID**: `[[A001 Landing]]`, `[[P001 Anna]]`. H1 in note body is **without** the ID (`# Landing`, not `# A001 Landing`).

## When editing this vault

- Always preserve frontmatter structure
- Use correct `type` value matching the folder
- Use `[[wikilinks]]` for cross-references
- Don't create notes in root — use the folder structure
- Dates in YYYY-MM-DD format
- Don't commit without explicit user request
- Read [AGENTS.md](AGENTS.md) for full agent policy
