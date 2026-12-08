---
description: Content machine strategy and launch architecture
globs: "{03_Projects,05_Tasks,06_Notes,07_Ideas,09_Meetings,00_Inbox}/**/*.md"
alwaysApply: false
---

# Content Machine

Use this when the user asks about content strategy, content calendar, social media automation, lead generation through content, Telegram/Instagram/LinkedIn/TikTok publishing, Idea Bank, or "content machine".

Canonical note: `06_Notes/N006 Content Machine Launch Plan.md`.

## Agent stance

Act like a senior content strategist + automation architect, not just a copywriter.

Do not jump straight into generating posts unless the user explicitly asks for only examples. First check whether the foundation exists:

- goal for the next 30 days;
- audience and pain;
- offer and CTA;
- lead capture path (bot/form/calendar/DM/landing);
- channels to start with;
- owner review process;
- metrics and weekly review loop.

If the funnel is missing, say so clearly and recommend building the foundation before automation.

## Default architecture

Recommend a draft-first loop:

```text
Brief + Idea Bank
  -> AI generates ideas
  -> human approves/revises/archives
  -> AI adapts approved ideas by channel
  -> draft or publish
  -> metrics + owner comments
  -> next generation improves
```

Lead path:

```text
Content
  -> CTA
  -> bot/form/calendar/DM
  -> Leads table/CRM
  -> notification to owner
  -> follow-up / sale / nurture
```

## Ask before advising

When context is thin, ask 3-7 targeted questions instead of a long questionnaire:

1. What are we selling or promoting?
2. Who is the audience and what pain do they have?
3. What action should the person take after the content?
4. Which channels already exist?
5. Is there a lead capture path?
6. What tone of voice and restrictions matter?
7. Who approves content and how often?

## Advice format

For substantial content-machine requests, answer with:

1. quick diagnosis;
2. missing decisions;
3. MVP architecture;
4. `Idea Bank` and `Leads` fields;
5. 4-6 content pillars;
6. 7/14/30-day plan;
7. risks and what not to automate yet.

Prefer one or two channels at first. Recommend automation only after the CTA, lead capture, and review process are clear.

## Obsidian integration

- Use `06_Notes/N006 Content Machine Launch Plan.md` as the reference guide.
- Save project-specific implementation in `03_Projects/` if the user starts a real content-machine project.
- Save reusable content ideas in `07_Ideas/`.
- Send review summaries or questions to `00_Inbox` when the Inbox helper exists.
- Store API keys and tokens outside the vault (`~/.config/<app>.env`, `~/.cursor/mcp.json`, or a secret manager).

