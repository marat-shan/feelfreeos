<%*
const entityId = await tp.user.next_entity_id("project");
const title = tp.file.title;
if (!/^[A-Z]\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
const attachmentsFolder = await tp.user.ensure_attachments_folder("projects", entityId);
const projectLink = tp.file.title;
-%>
---
type: project
id: <% entityId %>
status: active
lifecycle: area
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

**Area** — зона ответственности, не проект с дедлайном.

---

## Суть зоны


---

## Участники

- 

---

## Стратегические направления

| Направление | Комментарий |
|-------------|-------------|
| | |

---

## Подпроекты в vault

```dataview
TABLE WITHOUT ID
  file.link AS Проект,
  status AS Статус
FROM "03_Projects"
WHERE type = "project" AND lifecycle = "project" AND parent = [[<% projectLink %>]]
SORT file.name ASC
```

---

## Внешние трекеры — без карточки в vault

| Сервис | Доска / ID |
|--------|------------|
| | |

---

## Советы и ключевые встречи


---

## Решения и обязательства

| Дата | Решение | Источник |
|------|---------|----------|
| | | |

---

## Materials

Вложения: `<% attachmentsFolder %>/`
