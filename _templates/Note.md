<%*
const entityId = await tp.user.next_entity_id("note");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: note
id: <% entityId %>
status: active
lifecycle: resource
topic:
related_projects: []
tags: []
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>



