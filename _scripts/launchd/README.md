# launchd examples

Install template LaunchAgent (macOS):

```bash
mkdir -p ~/Library/LaunchAgents
cp _scripts/launchd/com.personal-os.cron-example.plist ~/Library/LaunchAgents/
launchctl unload ~/Library/LaunchAgents/com.personal-os.cron-example.plist 2>/dev/null || true
launchctl load -w ~/Library/LaunchAgents/com.personal-os.cron-example.plist
```

Check status:

```bash
launchctl print gui/$(id -u)/com.personal-os.cron-example
```

Disable:

```bash
launchctl unload -w ~/Library/LaunchAgents/com.personal-os.cron-example.plist
```
