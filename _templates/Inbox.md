<%*
const entityId = await tp.user.next_entity_id("inbox");
const title = tp.file.title;
if (!/^IN\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: inbox
id: <% entityId %>
kind: note
status: open
requires_response: false
priority: medium
agent: 
source: 
delivered: false
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^IN\d{3}\s+/, "") %>

## Суть


## Контекст


## Варианты ответа
- 

## Ответ

