import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Set BOT_TOKEN environment variable")

dp = Dispatcher()

def menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Найти iPhone на Avito", url="https://www.avito.ru/chechnya/telefony?q=iPhone")],
        [InlineKeyboardButton(text="🔎 Все телефоны", url="https://www.avito.ru/chechnya/telefony?q=телефон")]
    ])

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Ассаламу алейкум! Это бот для поиска iPhone в Чечне.\n\n"
        "Пока бот открывает актуальный поиск Avito. Выбирай объявление и проверяй "
        "состояние телефона у продавца: бот пока не отслеживает новые объявления автоматически.",
        reply_markup=menu()
    )

@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer("Нажми кнопку ниже, чтобы открыть поиск iPhone на Avito.", reply_markup=menu())

async def main():
    bot = Bot(TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
