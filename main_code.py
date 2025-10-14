import telebot
from telebot import types

BOT_TOKEN = ''

bot = telebot.TeleBot(BOT_TOKEN)

country_options = {
    'southamerica_summer_beach_active': ["Колумбия", "Перу", "Бразилия"],
    'southamerica_summer_beach_passive': ["Гайана", "Уругвай", "Аргентина"],
    'southamerica_summer_mountain_climbing': ["Венесуэла", "Перу", "Бразилия"],
    'southamerica_summer_citycultur_historical': ["Колумбия", "Перу", "Аргентина"],
    'southamerica_summer_gastronomics_food': ["Уругвай", "Боливия", "Бразилия"],
    'southamerica_summer_gastronomics_wine': ["Парагвай", "Французская Гвиана", "Бразилия"],
    'southamerica_winter_beach_active': ["Эквадор", "Перу", "Бразилия"],
    'southamerica_winter_beach_passive': ["Гайана", "Французская Гвиана", "Аргентина"],
    'southamerica_winter_mountain_ski': ["Боливия", "Парагвай", "Аргентина"],
    'southamerica_winter_mountain_climbing': ["Боливия", "Перу", "Аргентина"],
    'southamerica_winter_citycultur_historical': ["Боливия", "Перу", "Бразилия"],
    'southamerica_winter_gastronomics_food': ["Эквадор", "Французская Гвиана", "Чили"],
    'southamerica_winter_gastronomics_wine': ["Уругвай", "Боливия", "Аргентина"],
    'southamerica_transition_beach_active': ["Колумбия", "Суринам", "Бразилия"],
    'southamerica_transition_beach_passive': ["Венесуэла", "Уругвай", "Аргентина"],
    'southamerica_transition_mountain_ski': ["Венесуэла", "Перу", "Бразилия"],
    'southamerica_transition_mountain_climbing': ["Боливия", "Парагвай", "Чили"],
    'southamerica_transition_citycultur_historical': ["Эквадор", "Бразилия", "Чили"],
    'southamerica_transition_gastronomics_food': ["Колумбия", "Перу", "Аргентина"],
    'southamerica_transition_gastronomics_wine': ["Венесуэла", "Перу", "Чили"],
    
    'africa_summer_beach_active': ["Сенегал, Зимбабве", "Тунис, Кения", "Танзания, ЮАР"],
    'africa_summer_beach_passive': ["Мозамбик, Кения", "Египет, Мавритания", "Маврикий, Сейшелы"],
    'africa_summer_mountain_climbing': ["Уганда, Эфиопия", "Танзания, Кения", "ЮАР, Марокко"],
    'africa_summer_citycultur_historical': ["Сенегал, Танзания", "Тунис, Камерун", "Марокко, Египет"],
    'africa_summer_citycultur_spiritual': ["Мозамбик, Сенегал", "Эфиопия, Тунис", "ЮАР, Марокко"],
    'africa_summer_gastronomics_food': ["Кения, Тунис", "Танзания, Египет", "ЮАР, Марокко"],
    'africa_summer_gastronomics_wine': ["Намибия, Тунис", "Эфиопия, Танзания", "ЮАР, Египет"],
    'africa_winter_beach_active': ["Гана, Намибия", "Тунис, Марокко", "Танзания, Мадагаскар"],
    'africa_winter_beach_passive': ["Кения, Египет", "Египет, Кот-д'Ивуар", "Маврикий, Сейшелы"],
    'africa_winter_mountain_climbing': ["Уганда, Эфиопия", "Танзания, Кения", "ЮАР, Марокко"],
    'africa_winter_citycultur_historical': ["Сенегал, Намибия", "Зимбабве, Камерун", "Марокко, Кения"],
    'africa_winter_citycultur_spiritual': ["Сенегал, Танзания", "Кот-д'Ивуар, Тунис", "Египет, ЮАР"],
    'africa_winter_gastronomics_food': ["Кения, Тунис", "Танзания, Египет", "ЮАР, Марокко"],
    'africa_winter_gastronomics_wine': ["Намибия, Тунис", "Эфиопия, Танзания", "ЮАР, Египет"],
    'africa_transition_beach_active': ["Кот-д'Ивуар, Сенегал", "Кения, Марокко", "ЮАР, Мадагаскар"],
    'africa_transition_beach_passive': ["Зимбабве, Мавритания", "Зимбабве, Египет", "Маврикий, Сейшелы"],
    'africa_transition_mountain_climbing': ["Уганда, Эфиопия", "Танзания, Кения", "ЮАР, Марокко"],
    'africa_transition_citycultur_historical': ["Танзания, Уганда", "Эфиопия, Тунис", "ЮАР, Египет"],
    'africa_transition_citycultur_spiritual': ["Уганда, Танзания", "Эфиопия, Кот-д'Ивуар", "Египет, Кения"],
    'africa_transition_gastronomics_food': ["Кения, Тунис", "Танзания, Египет", "ЮАР, Марокко"],
    'africa_transition_gastronomics_wine': ["Намибия, Тунис", "Эфиопия, Танзания", "ЮАР, Египет"],
    
    'asia_summer_beach_active': ["Вьетнам, Индонезия", "Таиланд, Филиппины", "ОАЭ, Катар"],
    'asia_summer_beach_passive': ["Шри-Ланка, ГОА(Индия)", "Китай, Азербайджан", "Мальдивы, Сейшелы"],
    'asia_summer_mountain_climbing': ["Индия, Таджикистан", "Непал, Киргизия", "Япония, Бутан"],
    'asia_summer_citycultur_historical': ["Индия, Бангладеш", "Тайвань, Непал", "Япония, Южная Корея"],
    'asia_summer_citycultur_spiritual': ["Оман, Иордания", "Турция, Иран", "Саудовская Аравия, ОАЭ"],
    'asia_summer_gastronomics_food': ["Индия, Филиппины", "Таиланд, Шри-Ланка", "Сингапур, ОАЭ"],
    'asia_summer_gastronomics_wine': ["Индия, Вьетнам", "Малайзия, Южная Корея", "Китай, Гонконг"],
    'asia_winter_beach_active': ["Тайвань, Вьетнам", "Израиль, Таиланд", "ОАЭ, Сингапур"],
    'asia_winter_beach_passive': ["Шри-Ланка, ГОА(Индия)", "Турция, Китай", "Маврикий, Сейшелы"],
    'asia_winter_mountain_ski': ["Азербайджан, Киргизия", "Непал, Монголия", "Япония, Китай"],
    'asia_winter_mountain_climbing': ["Индия, Таджикистан", "Непал, Киргизия", "Япония, Бутан"],
    'asia_winter_citycultur_historical': ["Бангладеш, Лаос", "Филиппины, Тайвань", "Южная Корея, Саудовская Аравия"],
    'asia_winter_citycultur_spiritual': ["Оман, Иордания", "Турция, Иран", "Саудовская Аравия, ОАЭ"],
    'asia_winter_gastronomics_food': ["Индия, Филиппины", "Таиланд, Малайзия", "ОАЭ, Япония"],
    'asia_winter_gastronomics_wine': ["Индия, Непал", "Малайзия, Южная Корея", "Гонконг, Сингапур"],
    'asia_transition_beach_active': ["Вьетнам, Индонезия", "Израиль, Таиланд", "ОАЭ, Сингапур"],
    'asia_transition_beach_passive': ["Шри-Ланка, ГОА(Индия)", "Турция, Китай", "Маврикий, Мальдивы"],
    'asia_transition_mountain_ski': ["Индия, Киргизия", "Непал, Монголия", "Япония, Китай"],
    'asia_transition_mountain_climbing': ["Индия, Таджикистан", "Непал, Киргизия", "Япония, Бутан"],
    'asia_transition_citycultur_historical': ["Индия, Непал", "Китай, Иран", "Сингапур, Япония"],
    'asia_transition_citycultur_spiritual': ["Оман, Иордания", "Турция, Иран", "Саудовская Аравия, ОАЭ"],
    'asia_transition_gastronomics_food': ["Индия, Филиппины", "Малайзия, Шри-Ланка", "Япония, ОАЭ"],
    'asia_transition_gastronomics_wine': ["Индия, Непал", "Малайзия, Южная Корея", "Сингапур, Гонконг"],

     'europe_summer_beach_active': ["Россия, Хорватия", "Турция, Босния и Герцеговина", "Испания, Италия"],
    'europe_summer_beach_passive': ["Румыния, Болгария", "Кипр, Латвия", "Франция, Монако"],
    'europe_summer_mountain_climbing': ["Болгария, Россия", "Испания, Австрия", "Швейцария, Норвегия"],
    'europe_summer_citycultur_historical': ["Румыния, Сербия", "Дания, Словакия", "Швеция, Ирландия"],
    'europe_summer_citycultur_spiritual': ["Северная Македония, Польша", "Литва, Латвия", "Финляндия, Норвегия"],
    'europe_summer_gastronomics_food': ["Албания, Македония", "Кипр, Латвия", "Швейцария, Исландия"],
    'europe_summer_gastronomics_wine': ["Молдова, Сербия", "Латвия, Литва", "Ирландия, Испания"],
    'europe_winter_beach_active': ["Хорватия, Косово", "Турция, Греция", "Испания, Италия"],
    'europe_winter_beach_passive': ["Болгария, Албания", "Черногория, Словения", "Португалия, Мальта"],
    'europe_winter_mountain_ski': ["Болгария, Словакия", "Германия, Италия", "Финляндия, Испания"],
    'europe_winter_mountain_climbing': ["Болгария, Черногория", "Австрия, Италия", "Швейцария, Финляндия"],
    'europe_winter_citycultur_historical': ["Польша, Турция", "Италия, Греция", "Чехия, Бельгия"],
    'europe_winter_citycultur_spiritual': ["Сербия, Польша", "Италия, Австрия", "Франция, Испания"],
    'europe_winter_gastronomics_food': ["Молдова, Босния и Герцеговина", "Италия, Бельгия", "Португалия, Испания"],
    'europe_winter_gastronomics_wine': ["Молдова, Македония", "Италия, Германия", "Франция, Португалия"],
    'europe_transition_beach_active': ["Россия, Косово", "Греция, Босния и Герцеговина", "Испания, Италия"],
    'europe_transition_beach_passive': ["Румыния, Албания", "Кипр, Черногория", "Португалия, Франция"],
    'europe_transition_mountain_ski': ["Россия, Беларусь", "Австрия, Словения", "Чехия, Швейцария"],
    'europe_transition_mountain_climbing': ["Россия, Албания", "Франция, Испания", "Норвегия, Швеция"],
    'europe_transition_citycultur_historical': ["Болгария, Албания", "Франция, Испания", "Великобритания, Португалия"],
     'europe_transition_citycultur_spiritual': ["Сербия, Северная Македония", "Греция, Эстония", "Чехия, Швейцария"],
    'europe_transition_gastronomics_food': ["Молдова, Албания", "Хорватия, Словения", "Чехия, Ирландия"],
    'europe_transition_gastronomics_wine': ["Албания, Сербия", "Австрия, Словакия", "Чехия, Нидерланды"],
    
    'northamerica_summer_beach_active': ["Барбадос", "Канада", "США"],
    'northamerica_summer_beach_passive': ["Гренада", "Сент-Люсия", "Багамы"],
    'northamerica_summer_mountain_climbing': ["Такого города я не нашел(", "Мексика", "США"],
    'northamerica_summer_citycultur_historical': ["Гватемала", "Панама", "Мексика"],
    'northamerica_summer_citycultur_spiritual': ["Сент-Томас", "Куба", "Багамы"],
    'northamerica_summer_gastronomics_food': ["Никарагуа", "Ямайка", "США"],
    'northamerica_summer_gastronomics_wine': ["Тринидад и Тобаго", "Пуэрто-Рико", "Мексика"],
    'northamerica_winter_beach_active': ["Барбадос", "Коста-Рика", "Мексика"],
    'northamerica_winter_beach_passive': ["Гренада", "Сент-Люсия", "Багамы"],
    'northamerica_winter_mountain_ski': ["Такого города я не нашел(", "Мексика", "США"],
    'northamerica_winter_mountain_climbing': ["Такого города я не нашел(", "Мексика", "Канада"],
     'northamerica_winter_citycultur_historical': ["Гаити", "Гренада", "Мексика"],
    'northamerica_winter_citycultur_spiritual': ["Сент-Томас", "Куба", "США"],
    'northamerica_winter_gastronomics_food': ["Гренада", "Куба", "США"],
    'northamerica_winter_gastronomics_wine': ["Гренада", "Ямайка", "Канада"],
    'northamerica_transition_beach_active': ["Барбадос", "Коста-Рика", "США"],
    'northamerica_transition_beach_passive': ["Тринидад и Тобаго", "Бермуды", "Куба"],
     'northamerica_transition_mountain_ski': ["Такого города я не нашел(", "Мексика", "Канада"],
    'northamerica_transition_mountain_climbing': ["Такого города я не нашел(", "Мексика", "Канада"],
    'northamerica_transition_citycultur_historical': ["Никарагуа", "Пуэрто-Рико", "Канада"],
     'northamerica_transition_citycultur_spiritual': ["Сент-Томас", "Ямайка", "США"],
    'northamerica_transition_gastronomics_food': ["Белиз", "Пуэрто-Рико", "Канада"],
    'northamerica_transition_gastronomics_wine': ["Белиз", "Пуэрто-Рико", "США"],

    'oceania_summer_beach_active': ["Ниуэ", "Самоа", "Новая Зеландия"],
    'oceania_summer_beach_passive': ["Тонга", "Кука-Острова", "Фиджи"],
    'oceania_summer_mountain_climbing': ["Соломоновы Острова", "Фиджи", "Новая Зеландия"],
    'oceania_summer_citycultur_historical': ["Кирибати", "Самоа", "Французская Полинезия"],
    'oceania_summer_citycultur_spiritual': ["Маршалловы Острова", "Тонга", "Французская Полинезия"],
    'oceania_summer_gastronomics_food': ["Папуа-Новая Гвинея", "Вануату", "Французская Полинезия"],
    'oceania_summer_gastronomics_wine': ["Тонга", "Самоа", "Французская Полинезия"],
    'oceania_winter_beach_active': ["Кирибати", "Самоа", "Австралия"],
    'oceania_winter_beach_passive': ["Папуа-Новая Гвинея", "Соломоновы Острова", "Французская Полинезия"],
    'oceania_winter_mountain_climbing': ["Папуа-Новая Гвинея", "Фиджи", "Австралия"],
    'oceania_winter_citycultur_historical': ["Тонга", "Фиджи", "Новая Зеландия"],
    'oceania_winter_citycultur_spiritual': ["Кука-Острова", "Папуа-Новая Гвинея", "Австралия"],
    'oceania_winter_gastronomics_food': ["Самоа", "Соломоновы Острова", "Австралия"],
    'oceania_winter_gastronomics_wine': ["Кирибати", "Фиджи", "Австралия"],
    'oceania_transition_beach_active': ["Тувалу", "Вануату", "Палау"],
    'oceania_transition_beach_passive': ["Маршалловы Острова", "Гуам", "Фиджи"],
    'oceania_transition_mountain_climbing': ["Папуа-Новая Гвинея", "Фиджи", "Австралия"],
    'oceania_transition_citycultur_historical': ["Ниуэ", "Вануату", "Австралия"],
    'oceania_transition_citycultur_spiritual': ["Тувалу", "Фиджи", "Новая Зеландия"],
    'oceania_transition_gastronomics_food': ["Тувалу", "Папуа-Новая Гвинея", "Новая Зеландия"],
    'oceania_transition_gastronomics_wine': ["Соломоновы Острова", "Фиджи", "Новая Зеландия"]
}

activity_options = {
    "Пляжный": "beach",
    "Горный": "mountain",
    "Культурно-городской": "citycultur",
    "Гастрономический": "gastronomics"
}

season_options = {
    "Лето": "summer",
    "Зима": "winter",
    "Переходное время года": "transition"
}

subtype_options = {
    "Активный": "active",
    "Пассивный": "passive",
    "Горнолыжный": "ski",
    "Скалолазный": "climbing",
    "Исторический": "historical",
    "Духовный": "spiritual",
    "Еда": "food",
    "Винный тур": "wine"
}

continent_translation = {
    "южная америка": "southamerica",
    "африка": "africa",
    "азия": "asia",
    "европа": "europe",
    "северная америка": "northamerica",
    "океания": "oceania"
}


user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_data[user_id] = {}
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(*["Южная Америка", "Африка", "Азия", "Европа", "Северная Америка", "Океания"])
    bot.send_message(message.chat.id, "Привет! Выбери континент для путешествия:", reply_markup=markup)
    bot.register_next_step_handler(message, process_continent_step)

def process_continent_step(message):
    user_id = message.from_user.id
    selected_continent = message.text.lower()
    user_data[user_id]['continent'] = continent_translation.get(selected_continent, None)
    if user_data[user_id]['continent'] is None:
        bot.send_message(message.chat.id, "Извините, не знаю такого континента. Пожалуйста, попробуйте еще раз.")
        bot.register_next_step_handler(message, start)
        return
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(*["Лето", "Зима", "Переходное время года"])
    bot.send_message(message.chat.id, "Теперь выбери время года:", reply_markup=markup)
    bot.register_next_step_handler(message, process_season_step)

def process_season_step(message):
    user_id = message.from_user.id
    user_data[user_id]['season'] = season_options.get(message.text, None)
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(*["Пляжный", "Горный", "Культурно-городской", "Гастрономический"])
    bot.send_message(message.chat.id, "Какой тип отдыха тебя интересует?", reply_markup=markup)
    bot.register_next_step_handler(message, process_type_step)

def process_type_step(message):
    user_id = message.from_user.id
    user_data[user_id]['type'] = message.text
    selected_type = activity_options.get(message.text, None)
    if selected_type:
        user_data[user_id]['type_en'] = selected_type
        markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        
        if selected_type == "beach":
            markup.add(*[key for key in subtype_options if key in ["Активный", "Пассивный"]])
        elif selected_type == "mountain":
            markup.add(*[key for key in subtype_options if key in ["Горнолыжный", "Скалолазный"]])
        elif selected_type == "citycultur":
           markup.add(*[key for key in subtype_options if key in ["Исторический", "Духовный"]])
        elif selected_type == "gastronomics":
             markup.add(*[key for key in subtype_options if key in ["Еда", "Винный тур"]])

        bot.send_message(message.chat.id, f"Выбери вид типа отдыха", reply_markup=markup)
        bot.register_next_step_handler(message, process_subtype_step)
    else:
        bot.send_message(message.chat.id, "Извините, у меня нет такого типа отдыха. Пожалуйста, попробуйте ещё раз.")
        bot.register_next_step_handler(message, start)

def process_subtype_step(message):
    user_id = message.from_user.id
    if message.text in subtype_options:
        value = subtype_options[message.text]
    user_data[user_id]['subtype'] = value
    markup = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    markup.add(*["Маленький", "Средний", "Большой"])
    bot.send_message(message.chat.id, "И какой у тебя бюджет? (Маленький(меньше 120 тыс.), Средний(от 120 до 220 тыс.), Большой(больше 220 тыс.)) ", reply_markup=markup)
    bot.register_next_step_handler(message, process_budget_step)

def process_budget_step(message):
    user_id = message.from_user.id
    user_data[user_id]['budget'] = message.text.lower()
    
    continent = user_data[user_id].get('continent', '')
    season = user_data[user_id].get('season', '')
    type_of_activity = user_data[user_id].get('type_en', '')
    sub_type = user_data[user_id].get('subtype', '')
    budget_level = user_data[user_id]['budget']
    
    search_key = f"{continent}_{season}_{type_of_activity}_{sub_type}"
    
    print(f"Ключ поиска: {search_key}")
    
    if search_key in country_options:
        country_list = country_options[search_key]
        if budget_level == "маленький":
            country = country_list[0] if len(country_list) > 0 else "не найдено"
        elif budget_level == "средний":
            country = country_list[1] if len(country_list) > 1 else "не найдено"
        elif budget_level == "большой":
            country = country_list[2] if len(country_list) > 2 else "не найдено"
        else:
            country = "не определено"
        if country == "не найдено":
            bot.send_message(message.chat.id, "К сожалению, для таких параметров нет стран. Попробуй поменять критерии")
        else:
            bot.send_message(message.chat.id, f"Для тебя подойдет: {country}!")
    else:
        bot.send_message(message.chat.id, "К сожалению, для таких параметров нет стран. Попробуй поменять критерии")
    
    del user_data[user_id]
    
    markup = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, "Хочешь начать заново? Напиши /start", reply_markup=markup)

bot.polling(none_stop=True)
