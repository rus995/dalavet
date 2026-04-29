"""
DalaVet Telegram Bot — MVP скаффолд.

Слушает voice/photo от работника фермы, перекидывает в backend, отдаёт ответ.
На хакатоне (18-22 мая 2026) расширяется до полноценной aiogram-state-machine.
"""

import asyncio
import logging
import os

import httpx
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:8000")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def on_start(message: Message) -> None:
    await message.answer(
        "Сәлеметсіз бе! Мен — DalaVet, фермаңыздағы көмекші AI.\n\n"
        "Здравствуйте! Я — DalaVet, AI-помощник вашей фермы.\n\n"
        "Отправьте мне голосовое сообщение или фото — расскажите, что сделали сегодня."
    )


@dp.message(F.voice)
async def on_voice(message: Message) -> None:
    file = await bot.get_file(message.voice.file_id)
    audio_bytes = await bot.download_file(file.file_path)

    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(
            f"{BACKEND_URL}/voice",
            files={"audio": ("voice.ogg", audio_bytes.read(), "audio/ogg")},
            data={
                "farm_id": str(message.chat.id),
                "worker_id": str(message.from_user.id),
                "language_hint": "kz",
            },
        )

    if resp.status_code != 200:
        await message.reply("Қате болды, кейінірек қайталаңыз. (ошибка backend)")
        return

    data = resp.json()
    text = (
        f"Распознал: {data['transcript']}\n"
        f"Задача: {data.get('task_type') or 'не определена'}\n"
        f"Полнота: {int(data['completeness'] * 100)}%"
    )
    if data.get("triggers_vet_ai"):
        text += "\n\n⚠️ Подозреваю проблему — активирую вет-AI."
    await message.reply(text)


@dp.message(F.photo)
async def on_photo(message: Message) -> None:
    largest = message.photo[-1]
    file = await bot.get_file(largest.file_id)
    image_bytes = await bot.download_file(file.file_path)
    task_context = message.caption or "uncategorized"

    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(
            f"{BACKEND_URL}/photo",
            files={"image": ("photo.jpg", image_bytes.read(), "image/jpeg")},
            data={
                "farm_id": str(message.chat.id),
                "worker_id": str(message.from_user.id),
                "task_context": task_context,
            },
        )

    if resp.status_code != 200:
        await message.reply("Қате болды (ошибка backend).")
        return

    data = resp.json()
    text = f"Оценка: {int(data['score'] * 100)}%\n"
    if data.get("issues"):
        text += "Замечания:\n- " + "\n- ".join(data["issues"])
    await message.reply(text)


async def main() -> None:
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN env var is required")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
