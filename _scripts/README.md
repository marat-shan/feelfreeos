# _scripts

Automation scaffold for the Personal Obsidian OS template.

## Layout

- `run.sh` - single entry point for manual runs.
- `_cron_common.py` - shared helpers for run metadata/logging.
- `cron_example.py` - minimal scheduled job example.
- `import_example.py` - one-off import job example.
- `notify_telegram.py` - Telegram delivery channel (Inbox -> Telegram).
- `personal-os.env.example` - env template for tokens (copy outside git).
- `launchd/` - macOS LaunchAgent examples.

## Quick start

```bash
chmod +x _scripts/run.sh
./_scripts/run.sh doctor
./_scripts/run.sh cron-example
./_scripts/run.sh import-example
```

## Notifications (Telegram)

```bash
cp _scripts/personal-os.env.example ~/.config/personal-os.env
# fill TELEGRAM_BOT_TOKEN (@BotFather) and TELEGRAM_CHAT_ID (@userinfobot)

./_scripts/run.sh notify "Hello from Personal OS"   # one-off message
./_scripts/run.sh inbox-flush                        # deliver 00_Inbox notes
```

See `04_Agents/AG001 Inbox Telegram Delivery.md` and `06_Notes/N005 Inbox & Notifications.md`.

## Principles

- Keep scripts idempotent whenever possible.
- Write run results into `98_Runs/` for scheduled jobs.
- Keep secrets outside the vault (`~/.config/*.env`, `~/.cursor/mcp.json`).
- Every real automation should have a card in `04_Agents/AG{NNN} ...`.

## launchd (macOS)

See `_scripts/launchd/README.md` and `_scripts/launchd/com.personal-os.cron-example.plist`.
