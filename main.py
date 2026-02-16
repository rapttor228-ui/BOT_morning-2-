import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

from config import BOT_TOKEN


async def start_handler(message: Message):
    await message.answer(
        "Привет! 👋\n"
        "Я утренний бот 🌅\n"
        "Скоро буду присылать погоду, шутки и картинки 😄"
    )


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(start_handler, Command("start"))

    print("✅ Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
