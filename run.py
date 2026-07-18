import asyncio
from aiogram import Dispatcher
from app.bot_instance import bot

from app.handlers import router
from app.database import init_db


dp = Dispatcher()
    

async def main():
    init_db()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')