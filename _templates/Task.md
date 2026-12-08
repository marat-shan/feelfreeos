<%*
const entityId = await tp.user.next_entity_id("task");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: task
id: <% entityId %>
status: todo
lifecycle: project
priority: medium
due: 
project: 
area: 
sync_source: manual
external_tracker_url:
external_tracker_id:
tags: []
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Description


## Next steps
- [ ] 

## Related

