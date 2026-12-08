---
type: moc
status: active
lifecycle: area
created: 2026-05-27
tags: [moc]
---

# 03_Projects — Map of Content

Проекты и areas. Табличный список — [[!03_projects.base|.base]].

---

## Areas (зоны)

```dataview
TABLE WITHOUT ID
  file.link AS Area,
  status AS Статус
FROM "03_Projects"
WHERE type = "project" AND lifecycle = "area"
SORT file.name ASC
```

## Активные проекты

```dataview
TABLE WITHOUT ID
  file.link AS Проект,
  area AS Area,
  parent AS Parent,
  deadline AS Дедлайн
FROM "03_Projects"
WHERE type = "project" AND lifecycle = "project" AND status = "active"
SORT deadline ASC
```

## По area

```dataview
TABLE WITHOUT ID
  rows.file.link AS Проекты
FROM "03_Projects"
WHERE type = "project"
GROUP BY choice(area != null AND area != "", area, "— без area —") AS Area
SORT Area ASC
```

## Дерево: подпроекты под area

```dataview
TABLE WITHOUT ID
  rows.file.link AS Подпроекты
FROM "03_Projects"
WHERE type = "project" AND lifecycle = "project"
GROUP BY choice(parent != null AND parent != "", parent, "— без parent —") AS Родитель
SORT Родитель ASC
```

## С внешним трекером

```dataview
TABLE WITHOUT ID
  file.link AS Проект,
  external_tracker_url AS Tracker
FROM "03_Projects"
WHERE type = "project" AND external_tracker_url != null AND external_tracker_url != ""
SORT file.name ASC
```

## С git-репозиторием

```dataview
TABLE WITHOUT ID
  file.link AS Проект,
  repo AS Git
FROM "03_Projects"
WHERE type = "project" AND repo != null AND repo != ""
SORT file.name ASC
```

## Архив

```dataview
LIST FROM "03_Projects"
WHERE type = "project" AND (status = "archived" OR lifecycle = "archive")
SORT file.name ASC
```

---

## Конвенции

- Префикс **A**, плоская папка, без подпапок.
- Area: `lifecycle: area`. Проект: `lifecycle: project` + `parent: "[[A00x …]]"`.
- Внешний трекер: `external_tracker_url`, `external_tracker_id` (см. [[N003 External Trackers]]).
- Git: `repo` (URL), `repo_local` (опционально), репозиторий **вне vault**.
- Материалы: `_attachments/projects/{id-lowercase}/`.
- Теги: `<area>` + `<area>/<project>` (`work`, `work/landing`).
