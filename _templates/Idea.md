<%*
const entityId = await tp.user.next_entity_id("idea");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: idea
id: <% entityId %>
status: 🧭
lifecycle: resource
topic: 
warmth: 
tags: []
url: 
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Idea


## Why it matters


## Next steps
- [ ] 

## Related

