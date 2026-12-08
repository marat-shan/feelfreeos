# Модуль «Google Таблицы, Диск и Документы»

Агент работает с Google Таблицами, Диском и Документами **по API через сервисный ключ** — без браузера, без ручных выгрузок в CSV. Работает на macOS и Windows.

## Для человека: как получить ключ (10 минут, один раз)

1. **Создать проект** — https://console.cloud.google.com/projectcreate → любое имя (например `feelfreeos`) → «Создать». Сверху проверить, что выбран именно он.
2. **Включить API** — открыть каждую ссылку и нажать «Включить» (Enable):
   - Таблицы: https://console.cloud.google.com/apis/library/sheets.googleapis.com
   - Диск: https://console.cloud.google.com/apis/library/drive.googleapis.com
   - Документы: https://console.cloud.google.com/apis/library/docs.googleapis.com
3. **Создать сервисный аккаунт** — https://console.cloud.google.com/apis/credentials → «Создать учётные данные» (Create credentials) → «Сервисный аккаунт» (Service account) → имя, например `feelfreeos-agent` → «Готово». Роли выдавать не нужно.
4. **Скачать ключ** — в списке «Сервисные аккаунты» на той же странице нажать на созданный аккаунт → вкладка «Ключи» (Keys) → «Добавить ключ» → «Создать новый ключ» → **JSON** → «Создать». Файл `….json` скачается в «Загрузки».
5. **Дать доступ к таблицам** — скопировать почту сервисного аккаунта (вида `feelfreeos-agent@<проект>.iam.gserviceaccount.com`) и в нужной таблице, папке или документе нажать «Настройки доступа» → вставить эту почту → «Редактор». Без этого шага агент получит ошибку 403.

Дальше написать агенту:

> У меня в загрузках лежит сервисный ключ гугл, сохрани его безопасно и используй ВСЕГДА по api при доступе к гугл таблицам и гугл диску, документам, и сохрани это правило в курсор. Установи все необходимые инструменты.

Ключ — это пароль к твоим данным: не пересылай его в чаты и не клади в базу знаний.

## Для агента: что сделать по этой фразе

1. **Найти ключ** в «Загрузках» (`~/Downloads` на macOS, `%USERPROFILE%\Downloads` на Windows): JSON с полем `"type": "service_account"`. Если ключей несколько — спросить, какой.
2. **Сохранить безопасно, вне базы знаний:**
   - macOS: `~/.config/feelfreeos/google-service-account.json`, права `chmod 600`, папка `chmod 700`.
   - Windows: `%USERPROFILE%\.config\feelfreeos\google-service-account.json`.
   - Скопировать, проверить, что копия читается, и **удалить оригинал из «Загрузок»**.
   - Ключ никогда не класть в vault, в правила, в git и не выводить его содержимое в чат. Можно показывать только `client_email`.
3. **Установить инструменты** (один раз):
   - Python 3.10+. Проверка: `python3 --version` (macOS) / `py --version` (Windows). Нет — macOS: `xcode-select --install` или https://www.python.org/downloads/ ; Windows: `winget install Python.Python.3.12` или https://www.python.org/downloads/ (галочка «Add python.exe to PATH»).
   - Окружение и библиотеки:
     - macOS: `python3 -m venv ~/.config/feelfreeos/venv && ~/.config/feelfreeos/venv/bin/pip install -r _meta/modules/google-workspace/requirements.txt`
     - Windows (PowerShell): `py -m venv $HOME\.config\feelfreeos\venv; & $HOME\.config\feelfreeos\venv\Scripts\pip.exe install -r _meta/modules/google-workspace/requirements.txt`
4. **Проверить:** `whoami` скрипта показывает почту сервисного аккаунта; если человек дал ссылку на таблицу — прочитать её `sheet-read`.
5. **Правило:** `_meta/rules/google-api.md` уже есть в базе (и симлинк `.cursor/rules/google-api.mdc`). Убедиться, что симлинк на месте (на Windows — копия файла с расширением `.mdc`), и сказать человеку, что правило действует.
6. **Сказать человеку** почту сервисного аккаунта и напомнить шаг 5 инструкции: дать ей доступ к нужным таблицам и папкам.

## Скрипт

Python окружения модуля:

- macOS: `~/.config/feelfreeos/venv/bin/python`
- Windows: `$HOME\.config\feelfreeos\venv\Scripts\python.exe`

```text
<python> _meta/modules/google-workspace/google_api.py whoami
<python> _meta/modules/google-workspace/google_api.py sheet-info  <ссылка или id таблицы>
<python> _meta/modules/google-workspace/google_api.py sheet-read  <таблица> ["Лист1!A1:D20"]
<python> _meta/modules/google-workspace/google_api.py sheet-write <таблица> "Лист1!A1" '[["a","b"],[1,2]]'
<python> _meta/modules/google-workspace/google_api.py sheet-append <таблица> "Лист1!A1" '[["строка", 1]]'
<python> _meta/modules/google-workspace/google_api.py drive-ls   [ссылка или id папки]
<python> _meta/modules/google-workspace/google_api.py doc-read   <ссылка или id документа>
```

Путь к ключу можно переопределить переменной `GOOGLE_SERVICE_ACCOUNT_FILE`. Для задач, которых нет в скрипте, агент пишет свой код на тех же библиотеках (`google-api-python-client`, `google-auth`) с этим же ключом.

## Частые ошибки

| Симптом | Что сделать |
|---|---|
| `403 The caller does not have permission` | Таблица не расшарена на почту сервисного аккаунта — шаг 5 |
| `403 … API has not been used in project` | Не включён API — шаг 2, подождать 1–2 минуты |
| `404 Requested entity was not found` | Неверный id или ссылка; проверить, что это таблица, а не файл Excel на Диске |
| Файл Excel (`.xlsx`) на Диске не читается как таблица | Открыть в Google Таблицах → «Файл» → «Сохранить как Google Таблицу» |
