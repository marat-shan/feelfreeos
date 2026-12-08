---
type: home
status: active
created: 2026-05-27
---

# Personal OS Dashboard

## 📥 Inbox — требуют ответа

```dataview
TABLE WITHOUT ID file.link AS Запись, priority AS Приоритет, agent AS Источник
FROM "00_Inbox"
WHERE type = "inbox" AND status = "open" AND requires_response = true
SORT priority ASC, created ASC
```

Весь inbox и FYI — [[!00_inbox_moc|Inbox MOC]].

## Active Projects

```dataview
TABLE status, area, deadline
FROM "03_Projects"
WHERE type = "project" AND status = "active" AND lifecycle = "project"
SORT deadline ASC
```

## People — follow up soon

```dataview
TABLE next_followup, city, importance
FROM "02_People"
WHERE type = "person" AND next_followup != null AND next_followup != "" AND next_followup <= date(today) + dur(7 days)
SORT next_followup ASC
```

## Open Tasks

```tasks
not done
not (path includes _templates)
sort by priority desc
sort by due
limit 20
```

## Recent Notes

```dataview
TABLE type, topic, status
FROM "06_Notes"
WHERE type = "note"
SORT file.mtime DESC
LIMIT 10
```

## Agents Status

```dataview
TABLE status, kind, schedule, last_status, last_run
FROM "04_Agents"
WHERE type = "agent"
SORT id ASC
```

## Recent Runs

```dataview
TABLE agent, status, started, duration_sec, summary
FROM "98_Runs"
WHERE type = "run"
SORT started DESC
LIMIT 10
```

## Base views

- [[00_Inbox/!00_inbox.base]]
- [[01_Daily/!01_daily.base]]
- [[02_People/!02_people.base]]
- [[03_Projects/!03_projects.base]]
- [[04_Agents/!04_agents.base]]
- [[05_Tasks/!05_tasks.base]]
- [[06_Notes/!06_notes.base]]
- [[07_Ideas/!07_ideas.base]]
- [[08_Places/!08_places.base]]
- [[09_Meetings/!09_meetings.base]]
- [[98_Runs/!98_runs.base]]
