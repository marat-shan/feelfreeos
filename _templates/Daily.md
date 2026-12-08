<%*
const entityId = await tp.user.next_entity_id("daily");
-%>
---
type: daily
id: <% entityId %>
tags: [daily]
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.date.now("YYYY-MM-DD, dddd") %>


## Focus today
что главное получилось?

## Tasks
```tasks
not done
(due on or before <% tp.date.now("YYYY-MM-DD") %>) OR (scheduled on or before <% tp.date.now("YYYY-MM-DD") %>)
```

## Notes & Ideas
мысли и идеи

## Highlights
- яркий момент 1

## Thankful
- спасибо кому? за что?



