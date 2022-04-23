from aiogram import Bot
from aiogram.dispatcher import Dispatcher
from aiogram.utils import executor

import sql
import handlers

from config import TOKEN
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)



sql.register_handlers_baza(dp)
handlers.register_handlers_osnova(dp)



if __name__ == '__main__':
    print("started ok")
    executor.start_polling(dp,skip_updates=True)
