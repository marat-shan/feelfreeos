<%*
const entityId = await tp.user.next_entity_id("place");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: place
id: <% entityId %>
status: active
lifecycle: resource
city: 
category: 
tags: []
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Notes


## People connected


## Good for


## Memories

