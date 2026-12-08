<%*
const entityId = await tp.user.next_entity_id("meeting");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: meeting
id: <% entityId %>
status: active
lifecycle: project
project: 
attendees: []
source: manual
tags: [meeting]
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Agenda


## Notes


## Action items
- [ ] 

## Decisions

