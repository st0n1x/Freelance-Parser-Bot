import asyncio
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

import app.keyboards as kb
from app.parsers import kwork_login, kwork_parser, fl_parser
from app.browser import driver
from app.bot_instance import bot
from config import AUTO_BUSINESS_LIST, PROGRAMMING_LIST

router = Router()
parsing_active = False

@router.message(Command('start'))
async def cmd_start(message: Message):
    await message.answer('Нажмите кнопку, чтобы начать',
                         reply_markup=kb.start)
    
@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Бот присылает новые фриланс заявки. Проверка идет автоматически раз в 15 секунд.')
    
@router.message(F.text == 'Начать парсинг')
async def start_parsing(message: Message):
    await message.answer('Входим в систему...')
    await asyncio.to_thread(kwork_login, driver)
    global parsing_active
    parsing_active = True
    await message.answer('Парсинг начался',
                         reply_markup=kb.stop)
    asyncio.create_task(parsing_loop(message.from_user.id))

async def parsing_loop(user_id: int):
    global parsing_active
    while parsing_active:
        try:
            kwork_new_orders = await asyncio.to_thread(kwork_parser, driver)
            fl_prog_new_orders = await asyncio.to_thread(fl_parser, driver, 'programmirovanie', PROGRAMMING_LIST)
            fl_autobusiness_new_orders = await asyncio.to_thread(fl_parser, driver, 'avtomatizaciya-biznesa', AUTO_BUSINESS_LIST)
            new_orders = kwork_new_orders + fl_prog_new_orders + fl_autobusiness_new_orders
            if new_orders:
                for order in new_orders:
                    await bot.send_message(chat_id=user_id, text=(
                        f"{order['task_name']}\n\n"
                        f"{order['task_text']}\n\n"
                        f"Желаемый бюджет:{order['desired_budget']}\n"
                        f"Максимальный бюджет:{order['max_budget']}\n"
                        f"{order['link']}\n"
                        f"{order['site_name']}")
                        )
        except Exception as e:
            print(f'Ошибка: {e}')
        await asyncio.sleep(900)
                
@router.message(F.text == 'Закончить парсинг')
async def stop_parsing(message: Message):
    global parsing_active
    parsing_active = False
    await message.answer('Парсинг остановлен',
                         reply_markup=kb.start)