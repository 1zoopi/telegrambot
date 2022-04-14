from aiogram import types
from aiogram.dispatcher import Dispatcher
import markups as key

from bs4 import BeautifulSoup
import requests

async def process_start_command(message: types.Message):
    await message.reply("Добро пожаловать, {0.first_name}!\nЯ бот помощник абитуриента.".format(message.from_user), reply_markup=key.MainMenu)


async def process_help_command(message: types.Message):
    await message.reply("Если вознкли проблемы попробуй:\nОчистить чат,отписаться и снова подписаться,а также пропиши"
                        " команду /start",reply_markup=key.SecondMenu)

async def parser(message: types.message):

    url = "https://aues.edu.kz/ru/site/admissions/"
    request = requests.get(url)
    soup = BeautifulSoup(request.text, "html.parser")

    all_links = soup.find_all("div", class_="addmission_news_part")
    for link in all_links:
        url = "https://aues.edu.kz/ru" + link.a["href"]
        request = requests.get(url)
        soup = BeautifulSoup(request.text, "html.parser")

        nam = soup.find('div', class_="container col-md-10 ever_news")
        img = "https://aues.edu.kz" + nam.img['src']
        title = nam.img['alt']
        await message.answer_photo(img,
                             caption="<b>" + title + "</b>\n<i>"f"</i>\n<a href='{url}'>Ссылка на статью</a>",
                             parse_mode="html")

        if all_links.index(link) == 4:
            break

    if len(all_links) == 0:
        await message.answer(message.chat.id, "Ничего не найдено")

async def process_callback_kb1btn1(callback: types.CallbackQuery):
    await callback.bot.send_location(callback.from_user.id,43.234552978381586, 76.93095316556801)
    await callback.answer('Выведена карта')



async def messeges (message: types.Message):
    if message.text == 'Об университете':
        await message.answer("Алматинский университет энергетики и связи имени Гумарбека Даукеева имеет 45-летнюю историю"
                             ". С самого своего основания он зарекомендовал себя как вуз с высоким качеством подготовки."
                             " Эту высокую планку АУЭС держит и по сей день, а диплом АУЭС является знаком качества в "
                             "области подготовки кадров для наукоемких, высокотехнологичных и стратегически важных"
                             " отраслей экономики таких, как: энергетика, телекоммуникации и космическая отрасль.")
        await message.answer_photo('https://aues.edu.kz/admin/web/uploads/personal-documents/1613642015_FSHN65.jpg',caption="Для иногородних студентов имеется три комфортабельных общежития на 1660 мест с уютными"
                             " комнатами со своими душевыми, оборудованными бытовыми комнатами.Общежития расположены "
                             "недалеко от университета. Общежитие № 1 – примерно 500 метров, а общежития № 2 и  3 – "
                             "в 3 остановках от учебных корпусов В университете"
                             " несколько спортивных и тренажерных залов, 3 футбольных поля.")
        await message.answer_video('https://clck.ru/eoeAr')
    elif message.text == 'Студенческая жизнь':
        await message.answer("Студенческая жизнь в AUES всегда очень насыщенная и интересная.  Университет"
                             " предоставляет для учащихся все возможности для профессионального роста, самореализации "
                             " общественной деятельности, творчестве и спорте.Студенты могут не просто участвовать в мероприятиях,"
                             " но и стать организатором событий городского, республиканского и международного масштаба! "
                             "Студенческие годы в AUES – это время открытий, новых знаний и знакомств,"
                             " ярких эмоций и обретения крепкой дружбы на долгие, долгие годы.",reply_markup=key.clubs)
    elif message.text == '📞Контакты':
        await message.answer("АУЭС — Алматинский университет энергетики и связи им.Гумарбека Даукеева\nРежим работы: По будням с 9:00 до 18:00\nТелефон: +7(727)3231175"
                             "\nАдрес: г.Алматы, ул.Байтурсынова 126/1,050013\nE-mail: aues@aues.kz", reply_markup = key.inl1)
    elif message.text == ("Образовательные программы"):
        await message.answer("Балаквариат или колледж?",reply_markup = key.program)
    elif message.text == ("Балаквариат"):
        await message.answer("Выберите интересующие направление",reply_markup= key.baklvr)
    elif message.text == ("Колледж"):
        await message.answer("Выберите интересующие направление",reply_markup= key.college)
    elif message.text == ("Доктарантура"):
        await message.answer("Выберите интересующие направление",reply_markup= key.magistr)
    elif message.text == "🔙Главное меню":
        await message.reply('Переходим в  главное меню',reply_markup=key.MainMenu)
    else:
        await message.answer("Я тебя не понимаю")

def register_handlers_osnova(dp:Dispatcher):
    dp.register_message_handler(process_start_command, commands='start')
    dp.register_message_handler(parser, text='Последние новости')
    dp.register_callback_query_handler(process_callback_kb1btn1,text='location')
    dp.register_message_handler(process_help_command,commands='help')
    dp.register_message_handler(messeges) #Всегда в конце списка!