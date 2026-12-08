# feelfreeOS

### 📄 [Что это и зачем — презентация (PDF, 11 слайдов) →](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

**Русский** · [English](#english)

Второй мозг для тех, кто работает в Claude Code, Codex и Cursor. Проекты, люди, встречи, идеи и заметки — в одной папке на вашем компьютере. ИИ-агент читает её сам: он в курсе всех ваших дел, раскладывает новое по местам, и объяснять заново не нужно.

- **Всё локально.** Обычные файлы `.md` на вашем диске. Заблокировали аккаунт — открыли папку в другом агенте и работаете дальше.
- **Любой агент.** Claude Code, Codex, Cursor — правила для них уже лежат в папке.
- **Obsidian — по желанию.** Бесплатно, удобно смотреть базу с компьютера и телефона.

Презентация: [feelfreeos-v1-ru.pdf](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf) · Автор: **Марат Шан** · [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## Запуск за 2 минуты

1. **Скачать.** Зелёная кнопка **Code → Download ZIP** вверху страницы, распаковать в удобное место. Или `git clone https://github.com/marat-shan/feelfreeos.git`.
2. **Открыть папку** в Cursor, Claude Code или Codex.
3. **Написать агенту:** `настрой систему под меня`.

Агент задаст 5 коротких вопросов (язык, имя, чем занимаетесь, город, тон общения) и настроит базу под вас. Дальше просто работайте: пишите агенту про проекты, людей, встречи — он сам заведёт заметки и свяжет их между собой.

**Что нужно:** подписка Claude, ChatGPT или Cursor (от $20 в месяц). Obsidian — бесплатно, если хотите смотреть базу глазами. Больше ничего.

---

<a id="english"></a>

**English**

### 📄 [What it is and why — presentation (PDF, in Russian) →](https://feelfree.shamar.site/files/feelfreeos-v1-ru.pdf)

A second brain for people who work in Claude Code, Codex and Cursor. Projects, people, meetings, ideas and notes live in one folder on your computer. Your AI agent reads it on its own: it knows all your context, files new things in the right place, and you never have to explain twice.

- **Local.** Plain `.md` files on your disk. Account banned? Open the folder in another agent and keep working.
- **Any agent.** Claude Code, Codex, Cursor — the rules for them are already in the folder.
- **Obsidian is optional.** Free, a nice way to browse the base on desktop and phone.

## Start in 2 minutes

1. **Download.** Green **Code → Download ZIP** button at the top of this page, unzip anywhere. Or `git clone https://github.com/marat-shan/feelfreeos.git`.
2. **Open the folder** in Cursor, Claude Code or Codex.
3. **Tell the agent:** `set up the system for me`.

The agent asks 5 short questions (language, name, what you do, city, tone) and tailors the base to you. Then just work: tell the agent about projects, people and meetings — it creates the notes and links them.

**You need:** a Claude, ChatGPT or Cursor subscription (from $20/month). Obsidian is free if you want to browse the base visually. Nothing else.

---

## What is included

- Entity folders: `01_Daily` ... `09_Meetings`, `17_Activities` (personal events), plus `04_Agents` and `98_Runs`.
- Templates in `_templates/` with auto-ID assignment via Templater scripts.
- Registry `_meta/entity-registry.json` for deterministic IDs.
- Obsidian Base views (`!XX_*.base`) and project MOC.
- AI guidance files: `AGENTS.md`, `CLAUDE.md`, rules in `_meta/rules/` (`.cursor/rules/` are symlinks). Personal settings — `_meta/rules/personal.md`, not Cursor account User Rules (accounts can be shared).
- Starter automation scaffold in `_scripts/` (`run.sh`, launchd docs, examples).
- Google Sheets / Drive / Docs via API with a service account key — `_meta/modules/google-workspace/` (macOS and Windows).
- Optional role-separated Telegram → n8n → Claude Code module in
  `_meta/modules/telegram-claude-cli/`.

## Core principles

- Notes live only in typed folders (not in vault root).
- Every entity has `id`, `type`, `status`, `lifecycle`, `created` in frontmatter.
- Internal references use full wikilinks with IDs: `[[A001 Landing]]`.
- IDs are generated via QuickAdd + Templater + `_meta/entity-registry.json`.

## Obsidian setup (optional)

1. Open the folder as a vault in Obsidian.
2. Allow community plugins — they are already included in `.obsidian/plugins/`.
3. Verify Templater `user_scripts_folder` = `_templates/scripts`.
4. Use QuickAdd choices to create new entities.
5. Open `Home.md` as your daily dashboard.

## Key files

- `Home.md` - dashboard (Dataview + Tasks).
- `06_Notes/N001 Vault Guide.md` - operational guide.
- `06_Notes/N002 Onboarding Setup.md` - first-run setup script (language + profile + tools + defaults).
- `.cursor/rules/` - machine-readable behavior rules for AI agents.
- `04_Agents/` + `98_Runs/` - automation catalog and run history.
- `_meta/modules/telegram-claude-cli/` - optional client deployment with owner/guest isolation.

## Author

Marat Shan — [Instagram @marat.shan](https://www.instagram.com/marat.shan/)

## License

[MIT + Commons Clause](LICENSE). Source-available: free to use for yourself and in your own work, to modify and to share. Selling the template or paid services built mainly on it (hosting, setup, consulting) is not allowed. Keep the copyright notice with the author's name in every copy.

Бесплатно для себя и своей работы, можно менять и делиться. Продавать шаблон или платные услуги на его основе нельзя. Указание автора обязательно.

Bundled Obsidian plugins keep their own licenses — see [NOTICE](NOTICE).
