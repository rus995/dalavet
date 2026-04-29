# DalaVet Telegram Bot

Worker-facing Telegram-бот. Принимает голосовые сообщения и фото, перенаправляет в backend, отдаёт работнику ответ AI-коуча.

## Запуск

```bash
cd bot
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export BOT_TOKEN="..."
export BACKEND_URL="http://localhost:8000"
python bot.py
```

## Как создать токен

1. Открой `@BotFather` в Telegram
2. `/newbot` → имя `DalaVetBot` (или своё)
3. Получи токен → `export BOT_TOKEN=...`

## Возможности (MVP)

- `/start` — онбординг работника, привязка к ферме
- Voice message → отправка в `/voice`, ответ работнику с распознанной задачей
- Photo → отправка в `/photo`, ответ с оценкой/замечаниями
- `/help` — список команд

## Статус

Скаффолд. На хакатоне допиливаются:
- aiogram + WebApp для красивого онбординга
- Inline-кнопки для уточняющих вопросов AI
- Геопривязка фото
