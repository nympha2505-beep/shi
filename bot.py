"""Minimal Telegram integration (aiogram 3.x).

Setup:
  1) pip install aiogram==3.13.1
  2) Get token from @BotFather, export TELEGRAM_BOT_TOKEN
  3) python bot.py  -> open the bot on your phone, send /start
"""
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(msg: Message) -> None:
    await msg.answer(
        f"Привет, {msg.from_user.full_name}!\n"
        f"Твой chat_id: <code>{msg.chat.id}</code>",
        parse_mode="HTML",
    )


@dp.message(F.text)
async def echo(msg: Message) -> None:
    await msg.answer(f"Получил: {msg.text}")


async def main() -> None:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    await dp.start_polling(Bot(token))


if __name__ == "__main__":
    asyncio.run(main())
