# Changelog

All notable changes to this template are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.3.0] — 2026-12-08

First public release as **feelfreeOS**.

### Changed
- Project renamed to feelfreeOS; local config folder is `~/.config/feelfreeos/`.
- License changed from CC0 to MIT + Commons Clause (author: Marat Shan). Third-party plugin licenses listed in `NOTICE`.
- Rules moved to the visible folder `_meta/rules/*.md`; `.cursor/rules/*.mdc` are symlinks. Obsidian Sync does not sync hidden folders, and Claude Code imports rules from `CLAUDE.md`.
- Personal settings live in `_meta/rules/personal.md` (always applied), not in Cursor account User Rules: one account may be shared by several people.
- Onboarding: 5 questions (language, name, role + 3 zones, city, assistant tone); timezone and date come from the computer. Answers go to `personal.md`. After the questions the agent explains in plain words why a folder of `.md` files works great for agents and people and suggests Obsidian as a viewer. The Telegram step is removed from onboarding (the notification scripts stay).
- RUN notes only on failure, state change or real changes; successful runs — a line in `_meta/cron_logs/` (14-day retention).
- Inbox only for items that need a human response; digests and reports go to Daily or Telegram.
- Optional modules moved from `_modules/` to `_meta/modules/`.

### Added
- Module `_meta/modules/google-workspace/`: simple guide with links to get a Google service account key, safe key storage outside the vault (`~/.config/feelfreeos/`), install steps for macOS and Windows, script `google_api.py` (Sheets read/write/append, Drive list, Docs read). Always-on rule `_meta/rules/google-api.md`: Google Sheets / Drive / Docs only via API. Onboarding offers it as the final step.
- Entity `activity` (prefix `ACT`, folder `17_Activities`): personal events separate from work meetings. Template, base, QuickAdd choice, registry prefix.

## [Unreleased]

### Added
- Optional portable `_meta/modules/telegram-claude-cli/` stack: importable n8n Telegram
  workflow, owner/guest Claude Code sidecars, neutral MCP profiles, Compose/env examples,
  threat model, deployment guide, and demo agent card `AG901`.
- Initial public template extracted from a production Personal OS vault.
- Folder structure, templates, base views, agent docs, and automation skeletons.
- First-run onboarding flow (3 questions + defaults + welcome message) in `06_Notes/N002 Onboarding Setup.md`.
- AI rule for onboarding in `.cursor/rules/onboarding-setup.mdc`.
- Project files guide with opt-in Folder Notes structure in `06_Notes/N004 Project Files & Folder Notes.md`.
- Inbox-to-Telegram delivery channel: `_scripts/notify_telegram.py`, `run.sh notify` / `inbox-flush`, env template `_scripts/personal-os.env.example`, agent card `04_Agents/AG001 Inbox Telegram Delivery.md`, guide `06_Notes/N005 Inbox & Notifications.md`, launchd plist.
- Optional final onboarding step to connect a Telegram notification channel (bot token + chat id, stored outside the vault).
- Full Inbox entity (`type: inbox`, prefix `IN`): template `_templates/Inbox.md`, helper `_scripts/inbox.py` (id + frontmatter + Obsidian deeplink), MOC `00_Inbox/!00_inbox_moc.md`, base `00_Inbox/!00_inbox.base`, example `IN900`, QuickAdd `Inbox` choice.
- Inbox classification model: `kind` (digest/question/alert/review/note), `requires_response`, `priority`, manual statuses (`open`/`answered`/`done`/`archived`/`cancelled`).
- Daily inbox auto-archiver `04_Agents/AG002 Inbox Archiver.md` (`_scripts/cron_inbox_archive.py` → `00_Inbox/_archive/YYYY-MM/`) + launchd plist + `run.sh inbox-archive` / `inbox-new`.
- Home dashboard highlight "📥 Inbox — требуют ответа".
- Push Telegram delivery at creation time via `_cron_common.write_inbox_item()` — any agent's IN record auto-sends to the bot with no per-agent code; `notify_telegram=False` disables it.
- Plain-text inbox message formatter `format_inbox_telegram()` (kind emoji 📋❓🚨🔍📝, "требует ответа", options, agent/priority, deeplink) and resilient `send_telegram()` (Markdown→plain retry on HTTP 400, best-effort).
- Neutral content-machine launch guide in `06_Notes/N006 Content Machine Launch Plan.md`: funnel foundation, Idea Bank, Leads table, workflows, phases, stack, and agent consulting questions.
- Cursor rule `.cursor/rules/content-machine.mdc` so AI agents act as content strategists and automation architects before generating posts.

### Changed
- Onboarding expanded with early profile context: primary language (RU/EN/TR/Other), user sphere/role, and city/country.
- Language behavior clarified: default to `ru` if language question is skipped; switch when user explicitly chooses another language.
- Onboarding now explains the default flat structure and where project files live, with a note that Folder Notes can be enabled later.
- Default project structure stays flat; Folder Notes ("project = folder") is documented as an opt-in for projects only.
- Telegram delivery now keys off inbox `status: open` + `delivered`, prefixes messages by `kind` emoji, flags `requires_response`, and skips `!`-prefixed/archive files.
- Scheduled `inbox-flush` (AG001) is now a fallback; primary delivery is push-at-creation. `get_config()` raises instead of `sys.exit` so delivery stays best-effort.
- `entity-registry.json`: added `inbox` (next 1), bumped `agent` next to 3 for shipped AG001/AG002.
- `entity-registry.json`: note counter moved to `7` after adding `N006`.
