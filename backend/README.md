# DalaVet Backend

FastAPI-сервис: AI-мозг платформы. Принимает голос/фото от Telegram-бота, парсит, валидирует, хранит, триггерит Vet-AI и эпид-агрегатор.

## Запуск

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Открой http://localhost:8000/docs — Swagger UI.

## Эндпоинты (MVP)

| Метод | Путь | Назначение |
|---|---|---|
| GET | `/health` | Liveness |
| POST | `/voice` | Принять voice-сообщение, вернуть structured task |
| POST | `/photo` | Принять фото + контекст, вернуть оценку |

## Конфигурация

Переменные окружения — см. `app/config.py`:

- `ALEMPLUS_API_KEY` — ключ AlemPlus LLM
- `WHISPER_MODEL` — STT модель (default `whisper-large-v3`)
- `DATABASE_URL` — PostgreSQL DSN
- `LOG_LEVEL` — DEBUG / INFO / WARNING

## Тесты

```bash
pytest backend/tests
```

## Статус

Скаффолд. На хакатоне (18–22 мая 2026) реализуется:
- интеграция AlemPlus STT/LLM/Vision
- RAG поверх knowledge_base/
- Эпид-агрегатор
- Webhook для Telegram-бота
