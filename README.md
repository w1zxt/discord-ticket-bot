# discord-ticket-bot

Discord support ticket bot.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Discord-бот поддержки с приватными тикетами. Установка и запуск — команды выше. Демонстрационный проект.

## Limitations / Ограничения
Set DISCORD_TOKEN and SUPPORT_ROLE_ID as environment variables. Invite bot with Manage Channels, View Channels, Send Messages and applications.commands. Live Discord testing required; closing deletes the ticket, no transcripts. / Нужны токен, ID роли и тестовый сервер; закрытие удаляет канал.

[Portfolio](https://w1zxt.github.io/)
