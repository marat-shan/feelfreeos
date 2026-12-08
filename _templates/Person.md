<%*
const entityId = await tp.user.next_entity_id("person");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: person
id: <% entityId %>
status: active
lifecycle: area
city: 
importance: 
tags: []
last_contact: <% tp.date.now("YYYY-MM-DD") %>
next_followup: 
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Summary


## Facts


## Related projects


## Places


## Open loops
- [ ] 
