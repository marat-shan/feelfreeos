<%*
const entityId = await tp.user.next_entity_id("activity");
const title = tp.file.title;
if (!/^[A-Z]{1,3}\d{3}\s/.test(title)) {
  await tp.file.rename(`${entityId} ${title}`);
}
-%>
---
type: activity
id: <% entityId %>
status: done
lifecycle: resource
date: <% tp.date.now("YYYY-MM-DD") %>
kind: 
place: 
attendees: []
with_me: true
source: сам
idea: 
skill: 
tags: [activity]
created: <% tp.date.now("YYYY-MM-DD") %>
---

# <% tp.file.title.replace(/^[A-Z]{1,3}\d{3}\s+/, "") %>

<!-- kind: баня | поход | спорт | игра | настолки | мафия | шахматы | яхтинг | сапы | движ | встреча | концерт | чай | праздник | поездка | другое (тусовка = движ). Если тебя не было — with_me: false и source (сторис / рассказали / фото / соцсети) -->

## Что было


## Кто был


## Хочу запомнить


## Фото

