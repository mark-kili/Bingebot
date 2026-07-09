import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import config
from handlers import routers

logging.basicConfig(level=logging.INFO)


async def main() -> None:
    bot = Bot(token=config.bot_token)
    dp = Dispatcher()

    for router in routers:
        dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
