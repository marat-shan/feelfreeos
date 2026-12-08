<%*
const entityId = await tp.user.next_entity_id("project");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
const attachmentsFolder = await tp.user.ensure_attachments_folder("projects", entityId);
-%>
---
type: project
id: <% entityId %>
status: active
lifecycle: project
area:
parent:
deadline:
external_tracker_url:
external_tracker_id:
repo:
repo_local:
tags: []
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]\d{3}\s+/, "") %>

## Суть


---

## Участники

- 

---

## Результат


---

## Вехи проекта

- 
- 
- 

---

## Materials

Вложения: `<% attachmentsFolder %>/`
