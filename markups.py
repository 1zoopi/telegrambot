from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, \
    InlineKeyboardMarkup


# --- Карты ---
inline_location = InlineKeyboardButton('На карте', callback_data='location')
inline_gis = InlineKeyboardButton('2GIS',url= 'https://go.2gis.com/p8p1x')
inl1 = InlineKeyboardMarkup().add(inline_location, inline_gis)


# ---- Главное меню ---
b1 = KeyboardButton("Об университете")
b2 = KeyboardButton("Последние новости")
b3 = KeyboardButton("Образовательные программы")
b4 = KeyboardButton("Студенческая жизнь")
b5 = KeyboardButton("📞Контакты")

MainMenu = ReplyKeyboardMarkup(resize_keyboard=True,row_width=True).add(b1, b2, b3, b4, b5)


#--- Образовательные программы ---
ob1 = KeyboardButton("Балаквариат")
ob2 = KeyboardButton("Колледж")
ob3 = KeyboardButton("Доктарантура")

program = ReplyKeyboardMarkup(resize_keyboard=True,row_width=True).add(ob2, ob1,ob3)


#--- Балаквариат ---
bl1 = KeyboardButton("Информационные технологии")
bl2 = KeyboardButton("Коммуникации и коммуникационные технологии")
bl3 = KeyboardButton("Механика и металлообработка")
bl4 = KeyboardButton("Воздушный транспорт и технологии")
bl5 = KeyboardButton("Агроинженерия")
bl7 = KeyboardButton("Электротехника и энергетика")
bl8 = KeyboardButton("🔙Главное меню")

baklvr = ReplyKeyboardMarkup(resize_keyboard=True,row_width=True).add(bl1, bl2, bl3, bl4, bl5,bl7,bl8)

#--- Колледж ---
kb1 = KeyboardButton("Техник-электроник")
kb2 = KeyboardButton("Разработчик программного обеспечения")
kb3 = KeyboardButton("Техник-информационных систем")
kb4 = KeyboardButton("Техник-радиотехник")
kb5 = KeyboardButton("Техник-теплотехник")
kb6 = KeyboardButton("Техник-электрик")
kb7 = KeyboardButton("🔙Главное меню")

college = ReplyKeyboardMarkup(resize_keyboard=True).add(kb1, kb2, kb3, kb4, kb5,kb6,kb7)

#--- Докторантура ---
dk1 = KeyboardButton("Радиотехника, электроника и телекоммуникации")
dk2 = KeyboardButton("Электроэнергетика")
dk3 = KeyboardButton("Автоматизация и управление")
dk4 = KeyboardButton("Теплоэнергетика")
dk5 = KeyboardButton("🔙Главное меню")

magistr = ReplyKeyboardMarkup(resize_keyboard=True,row_width=True).add(dk1,dk2,dk3,dk4,dk5)

# --- Клубы ---
kl1 = KeyboardButton("КВН")
kl2 = KeyboardButton("Клуб фотографов")
kl3 = KeyboardButton("Благотворительный клуб")
kl4 = KeyboardButton("Дебатный клуб")
kl5 = KeyboardButton("Музыкальный клуб")
kl6 = KeyboardButton("Танцевальный клуб")
kl7 = KeyboardButton("🔙Главное меню")

clubs = ReplyKeyboardMarkup(resize_keyboard=True,row_width=True).add(kl1,kl2,kl3,kl4,kl5,kl6,kl7)

# --- help ---
s1 = KeyboardButton("🔙Главное меню")

SecondMenu = ReplyKeyboardMarkup(resize_keyboard=True).add(s1)
