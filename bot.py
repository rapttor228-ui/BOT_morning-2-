import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")
print("TOKEN:", BOT_TOKEN)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# /start
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Бот запущен ✅")

# /ping
@dp.message(Command("ping"))
async def ping(message: Message):
    await message.answer("Я жив 👋")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
