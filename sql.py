import sqlite3
from aiogram import Dispatcher



async def IKT(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM IKT;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()
async def ITKI(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM ITKI;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()
async def Metall(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM METALL;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()
async def Air(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM AIR;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()
async def Agro(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM AGRO;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()
async def Electro(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    for ret in cur.execute(f'SELECT * FROM ELECTRO;').fetchall():
        await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()

async def college(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    if message.text == "Техник-электроник":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 1').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Разработчик программного обеспечения":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 2').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Техник-информационных систем":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 3').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Техник-радиотехник":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 4').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Техник-электрик":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 5').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Техник-теплотехник":
        for ret in cur.execute(f'SELECT * FROM college WHERE rowid = 6').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения от {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()

async def masgisters(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    if message.text == "Радиотехника, электроника и телекоммуникации":
        for ret in cur.execute(f'SELECT * FROM phd WHERE rowid = 1').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Электроэнергетика":
        for ret in cur.execute(f'SELECT * FROM phd WHERE rowid = 2').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Автоматизация и управление":
        for ret in cur.execute(f'SELECT * FROM phd WHERE rowid = 3').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения {ret[2]} тенге в год</i>',parse_mode="html")
    elif message.text == "Теплоэнергетика":
        for ret in cur.execute(f'SELECT * FROM phd WHERE rowid = 4').fetchall():
            await message.answer(f'<b>{ret[0]}</b>\n\n{ret[1]}\n\n<i>Cтоимость обучения {ret[2]} тенге в год</i>',parse_mode="html")
    conn.close()


async def clubs(message):
    conn = sqlite3.connect('prices.db')
    cur = conn.cursor()
    if message.text == "КВН":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 1').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    elif message.text == "Клуб фотографов":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 2').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    elif message.text == "Благотворительный клуб":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 3').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    elif message.text == "Дебатный клуб":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 4').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    elif message.text == "Музыкальный клуб":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 5').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    elif message.text == "Танцевальный клуб":
        for ret in cur.execute(f'SELECT * FROM clubs WHERE rowid = 6').fetchall():
            await message.answer_photo(ret[2],caption= f"<b>{ret[0]}</b>\n{ret[1]}",parse_mode="html")
    conn.close()


def register_handlers_baza(dp:Dispatcher):
    dp.register_message_handler(IKT, text='Информационные технологии')
    dp.register_message_handler(ITKI, text='Коммуникации и коммуникационные технологии')
    dp.register_message_handler(Metall, text='Механика и металлообработка')
    dp.register_message_handler(Air, text='Воздушный транспорт и технологии')
    dp.register_message_handler(Agro, text='Агроинженерия')
    dp.register_message_handler(Electro, text='Электротехника и энергетика')
    dp.register_message_handler(college, text='Техник-электроник')
    dp.register_message_handler(college, text='Разработчик программного обеспечения')
    dp.register_message_handler(college, text='Техник-информационных систем')
    dp.register_message_handler(college, text='Техник-радиотехник')
    dp.register_message_handler(college, text='Техник-электрик')
    dp.register_message_handler(college, text='Техник-теплотехник')
    dp.register_message_handler(clubs, text='КВН')
    dp.register_message_handler(clubs, text='Клуб фотографов')
    dp.register_message_handler(clubs, text='Благотворительный клуб')
    dp.register_message_handler(clubs, text='Дебатный клуб')
    dp.register_message_handler(clubs, text='Музыкальный клуб')
    dp.register_message_handler(clubs, text='Танцевальный клуб')
    dp.register_message_handler(masgisters, text='Радиотехника, электроника и телекоммуникации')
    dp.register_message_handler(masgisters, text='Теплоэнергетика')
    dp.register_message_handler(masgisters, text='Автоматизация и управление')
    dp.register_message_handler(masgisters, text='Электроэнергетика')


