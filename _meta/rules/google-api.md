---
description: Google Sheets / Drive / Docs — only via API with the service account key
alwaysApply: true
---

# Google Таблицы, Диск, Документы — только по API

- К Google Таблицам, Диску и Документам агент обращается **всегда по API** через сервисный ключ. Не через браузер, не скачиванием CSV/XLSX вручную и не просьбой «скопируй данные в чат».
- Ключ: `~/.config/feelfreeos/google-service-account.json` (Windows: `%USERPROFILE%\.config\feelfreeos\google-service-account.json`) или путь из `GOOGLE_SERVICE_ACCOUNT_FILE`. Только вне vault; содержимое ключа не выводить, не копировать в заметки и git.
- Инструмент: `_meta/modules/google-workspace/google_api.py` (команды и Python окружения — в `_meta/modules/google-workspace/README.md`). Для нестандартных задач — свой код на `google-api-python-client` с тем же ключом.
- Ключа или библиотек нет — предложить подключить модуль по `_meta/modules/google-workspace/README.md`.
- Ошибка 403 — попросить человека расшарить таблицу/папку на почту сервисного аккаунта (`google_api.py whoami`) с правами «Редактор».
- Запись в чужие и важные таблицы — только после подтверждения человека; перед массовой перезаписью — сохранить копию диапазона.
