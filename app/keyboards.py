from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

start = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Начать парсинг')]
],
resize_keyboard=True)

stop = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Закончить парсинг')]
],
resize_keyboard=True)