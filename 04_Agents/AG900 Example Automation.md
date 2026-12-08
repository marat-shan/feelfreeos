---
id: AG900
type: agent
status: active
lifecycle: area
kind: cron-python
schedule: "0 * * * *"
entry_point: "./_scripts/run.sh cron-example"
script: _scripts/cron_example.py
launchagent: com.personal-os.cron-example
secrets: []
inputs:
  - "Vault files"
outputs:
  - "98_Runs/RUN900_..._cron-example_ok.md"
tags: [agent, example]
created: 2026-01-01
last_run:
last_status:
---

# Example Automation

> **TL;DR:** Часовой heartbeat-агент для демонстрации структуры.
