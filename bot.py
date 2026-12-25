# pip install aiogram
import asyncio, os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (Message, InlineKeyboardMarkup,
                           InlineKeyboardButton, WebAppInfo)

URL = "https://ТВОЙ_НИК.github.io/flower/"   # сюда ссылку на index.html (только https)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(m: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="открыть", web_app=WebAppInfo(url=URL))
    ]])
    await m.answer("<i>Маше</i> 🌸", parse_mode="HTML", reply_markup=kb)

async def main():
    await dp.start_polling(Bot(os.environ["BOT_TOKEN"]))

asyncio.run(main())
