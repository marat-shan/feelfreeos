---
description: How to write Agent cards (04_Agents/AG{NNN}) and Run logs (98_Runs/RUN{NNN})
globs: 04_Agents/**/*.md, 98_Runs/**/*.md, _scripts/**/*.py
alwaysApply: false
---

# Карточки агентов и run-логи

`04_Agents/` — папка-каталог автоматизаций vault (cron-скриптов, gh-aw workflows, плагинов, ручных импортов). Каждая автоматизация = один файл `AG{NNN} Имя.md`. `98_Runs/` — журнал запусков, файлы создаются автоматически скриптами.

## Когда создавать карточку агента

Создавай новую `AG{NNN}` карточку **всегда**, когда в репозитории появляется:

- Любой скрипт в `_scripts/cron_*.py` или `_scripts/import_*.py`.
- Любой GitHub Actions workflow.
- Любой Obsidian-плагин, который вмешивается в данные (Obsidian Git, Templater hooks).
- Любой регулярно запускаемый процесс (LaunchAgent / cron / GitHub Actions cron).

Не создавай карточку для:

- Одноразовых ad-hoc скриптов в чате (если они не сохранены в `_scripts/`).
- Пользовательских команд Obsidian, не меняющих данные.

## Имя файла и ID

- Формат: `AG{NNN} Short Title.md` где NNN — три цифры с ведущими нулями.
- Следующий ID берётся из `_meta/entity-registry.json` → `next.agent` и инкрементируется.
- Title — короткий, человеческий, без префиксов. Примеры: `Fireflies Ingest`, `Morning Digest`, `Weekly Review`, `Obsidian Git Sync`.
- В H1 заметки — **без ID** (`# Fireflies Ingest`, не `# AG001 Fireflies Ingest`).

## Frontmatter — обязательные поля

```yaml
---
id: AG001                           # уникальный
type: agent                         # фиксированный
status: active                      # active | paused | archived | draft
lifecycle: area                     # все агенты — area (постоянная зона)
kind: cron-python                   # см. таблицу kind ниже
schedule: "*/30 * * * *"            # cron-выражение или описание расписания
entry_point: "./_scripts/run.sh fireflies"  # как запустить руками
script: _scripts/cron_fireflies.py  # путь к основному коду (относительный)
launchagent: com.you.obsidian-fireflies      # label LaunchAgent (или пусто)
secrets: [FIREFLIES_API_KEY]        # список имён переменных, без значений
inputs:                              # что агент читает
  - "Fireflies GraphQL API"
outputs:                             # что агент пишет
  - "09_Meetings/M{NNN} ... .md"
  - "98_Runs/RUN{NNN}_... .md"
tags: [agent, automation]
created: YYYY-MM-DD
last_run:                            # обновляется автоматически (или пусто)
last_status:                         # ok | fail | skip (последний run)
---
```

### Значения `kind`

| kind | Где живёт | Планировщик |
|------|-----------|-------------|
| `cron-python` | `_scripts/cron_*.py` | LaunchAgent на macOS |
| `cron-python-llm` | `_scripts/cron_*.py` + LLM CLI (Claude/OpenAI) | LaunchAgent на macOS |
| `gh-action` | `.github/workflows/*.yml` | GitHub Actions cron |
| `obsidian-plugin` | плагин Obsidian | сам плагин |
| `manual` | `_scripts/*.py` | руками по требованию |
| `n8n` | n8n workflow | n8n scheduler |

### Значения `status`

- `active` — работает регулярно, ожидаемый RUN сегодня/на этой неделе.
- `paused` — временно отключён, но настройки сохранены.
- `archived` — выполнил свою задачу (например, разовая миграция), оставлен на всякий случай.
- `draft` — карточка есть, агент ещё не запущен в продакшн.

## Структура тела карточки (обязательная)

Каждая `AG{NNN}` нота должна иметь эти секции в этом порядке:

```markdown
# {Имя}

> **TL;DR:** одно предложение что делает и зачем.

## Суть
Почему агент нужен. Какую проблему решает. Если это LLM-агент — почему именно LLM, а не Python (и наоборот). Если уместно — стоимость одного прогона.

## Что делает (алгоритм)
Пошаговый план. 3-10 шагов. Каждый шаг — одно действие.

## Внешние инструменты
Таблица: сервис | зачем | где ключ.

## Расписание
Cron-выражение, LaunchAgent label / GitHub Actions workflow filename, частота. Что является "нормой".

## Как запустить вручную
Команды для копипасты.

## Как остановить / приостановить
Команды для копипасты. Включая «как поменять status в frontmatter».

## Как проверить что работает
Команды диагностики (logs, launchctl print, gh run list, ls последних артефактов). Что считать "нормой".

## Как починить
Таблица: симптом | действие. Минимум 3-5 строк типовых проблем.

## История изменений
Список `YYYY-MM-DD — событие`. Обновляй при любой существенной правке.

## Последние запуски
Dataview-блок, читающий `98_Runs/` по полю `agent`:

\`\`\`dataview
TABLE WITHOUT ID file.link AS Run, status, started, duration_sec AS "sec", summary
FROM "98_Runs"
WHERE contains(agent, "AG001")
SORT started DESC
LIMIT 10
\`\`\`
```

## Тон и стиль

- **Русский** в Сути и Истории; **английский** в командах и технических примерах.
- Не дублируй документацию из `_scripts/README.md` — давай **специфичное** для этого агента.
- В "Как починить" — реальные симптомы которые наблюдались, не выдуманные.

## Run-логи (98_Runs/)

Файлы `RUN{NNN}_YYYY-MM-DD_HH-MM_<agent_slug>_<status>.md` создаются **только** скриптами, не руками. Формат имени: `_` как разделитель, `-` внутри даты/времени (двоеточия запрещены macOS).

Когда писать RUN — **только когда человеку есть что увидеть**:

- ошибка (`fail`) или смена состояния (агент снова заработал после сбоя);
- ingestion-задача реально что-то создала или изменила (created/updated > 0).

Успешные и пустые запуски (`ok` без изменений, `skip`) RUN-заметку **не создают** — только строку в лог `_meta/cron_logs/<agent>.log`. RUN на каждый запуск быстро превращается в сотни файлов, которые никто не читает, а Obsidian Sync возит их на все устройства.

Ретеншн: RUN — 30 дней, логи `_meta/cron_logs/` — 14 дней. Старое удаляется скриптом автоматически.

## Inbox — только то, где нужен ответ человека

В `00_Inbox/` агент пишет вопрос, решение или тревогу, на которые человек должен отреагировать. Дайджесты, отчёты и «всё хорошо» туда не пишутся — их место в дневнике (`01_Daily/`) или в мессенджере (Telegram). Иначе Inbox копит сотни записей без ответа и перестаёт работать.

## Когда меняешь существующего агента

- Обнови `## История изменений` в `AG{NNN}`.
- Если поменялся `entry_point` / `script` / `schedule` — обнови соответствующие поля frontmatter.
- Если агент стал `archived` — оставь карточку, не удаляй (она — документация).

## Когда удаляешь агента

- НЕ удаляй карточку — переведи `status: archived`.
- Удалить можно только если карточка была `draft` и так и не вышла в работу.
- ID в registry не откатывается даже при удалении.

## Связь со скриптом

- В docstring скрипта (Python) — ссылка на карточку: `См. 04_Agents/AG001 Fireflies Ingest.md`.
- В заголовке workflow `.yml` — комментарий: `# См. 04_Agents/AG002 Morning Digest.md`.
