'''import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import psycopg2

TOKEN = os.getenv('TOKEN')
DB_HOST = os.getenv('DB_HOST')
DB_NAME = os.getenv('DB_NAME')
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')

try:
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST
    )
    cursor = conn.cursor()
    print("Успешное подключение к базе данных")
except Exception as e:
    print(f"Ошибка подключения к базе данных: {e}")
    exit(1)

bot = telebot.TeleBot(TOKEN)


TOKEN = '7565416664:AAHM9XmuYVhwCnS_KiMFKQ3s9P-AiBL6iBM'


@bot.message_handler(commands=['start'])
def start_message(message):
    welcome_text = "Здравствуйте! Добро пожаловать в бота.\n\nВыберите опцию:"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(text="Поиск по ключевым словам", callback_data="option_1"))
    markup.add(InlineKeyboardButton(text="Авторская подборка", callback_data="author_selection"))
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == 'author_selection')
def show_author_menu(call):
    markup = InlineKeyboardMarkup()
    button_names = [
        '1. Полиция', '2. Росгвардия', '3. Маркировка', '4. Сроки годности',
        '5. Товар', '6. Охрана', '7. Подача заявления', '8. Статьи магазинов',
        '9. Статьи граждан', '10. Видеофиксация', '11. Публикация изображений', '12. Закон о защите прав', '13. Личный досмотр'
    ]
    buttons = [InlineKeyboardButton(text=name, callback_data=f"author_{name}") for name in button_names]
    for i in range(0, len(buttons), 3):
        markup.row(*buttons[i:i+3])
    markup.row(InlineKeyboardButton(text="Назад", callback_data="back_to_main"))
    bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == 'back_to_main')
def handle_back_to_main(call):
    bot.answer_callback_query(call.id)
    welcome_text = "Вы вернулись в главное меню.\n\nВыберите опцию:"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(text="Поиск по ключевым словам", callback_data="option_1"))
    markup.add(InlineKeyboardButton(text="Авторская подборка", callback_data="author_selection"))
    bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith('author_'))
def handle_author_menu(call):
    bot.answer_callback_query(call.id)
    item = call.data.split('_', 1)[1]
    if item == 'Полиция':
        markup = InlineKeyboardMarkup()
        police_buttons = [
            ('Полиция1', 'police_1'),
            ('Полиция2', 'police_2'),
            ('Полиция3', 'police_3'),
            ('Полиция4', 'police_4'),
            ('Полиция5', 'police_5'),
            ('Полиция6', 'police_6')
        ]
        for name, callback_data in police_buttons:
            markup.add(InlineKeyboardButton(text=name, callback_data=callback_data))
        markup.row(InlineKeyboardButton(text="Назад", callback_data="back_to_author"))
        bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

    elif item == 'Росгвардия':
        # Создаем 4 новые кнопки для Росгвардии
        markup = InlineKeyboardMarkup()
        rg_buttons = [
            ('Росгвардия1', 'rosgvardiya_1'),
            ('Росгвардия2', 'rosgvardiya_2'),
            ('Росгвардия3', 'rosgvardiya_3'),
            ('Росгвардия4', 'rosgvardiya_4')
        ]
        for name, callback_data in rg_buttons:
            markup.add(InlineKeyboardButton(text=name, callback_data=callback_data))
        markup.row(InlineKeyboardButton(text="Назад", callback_data="back_to_author"))
        bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

    elif item == 'Товар':
        # Новый блок для отображения двух кнопок
        markup = InlineKeyboardMarkup()
        btn1 = InlineKeyboardButton(text="Можно ли попробовать товар до оплаты на кассе?", callback_data="good_1")
        btn2 = InlineKeyboardButton(text="Как сьесть товар и вернуть полную стоимость этого товара? ", callback_data="good_2")
        markup.add(btn1)
        markup.add(btn2)
        markup.add(InlineKeyboardButton(text="Назад", callback_data="back_to_author"))
        bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id,
                                      reply_markup=markup)

    elif item == 'Охрана':
        markup = InlineKeyboardMarkup()
        security_buttons = [
            ('6.1 Закон о частной детективной и охранной деятельности в РФ', 'sec_1'),
            ('6.2 Что грозит охраннику за отсутствие удостоверения?', 'sec_2'),
            ('6.3 Могут ли охранники досматривать сумки?', 'sec_3')
        ]
        for name, callback_data in security_buttons:
            markup.add(InlineKeyboardButton(text=name, callback_data=callback_data))
        markup.row(InlineKeyboardButton(text="Назад", callback_data="back_to_author"))
        bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

    elif item == 'Видеофиксация':
        markup = InlineKeyboardMarkup()
        video_buttons = [
            ('10.1 Видеофиксация граждан', 'video_1'),
            ('10.2 Видеофиксация сотрудников полиции', 'video_2'),
            ('10.3 Видеофиксация в суде', 'video_3')
        ]
        for name, callback_data in video_buttons:
            markup.add(InlineKeyboardButton(text=name, callback_data=callback_data))
        markup.row(InlineKeyboardButton(text="Назад", callback_data="back_to_author"))
        bot.edit_message_reply_markup(chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)

    else:
        # Обработка других пунктов
        bot.send_message(call.message.chat.id, f"Вы выбрали '{item}'.")

@bot.callback_query_handler(func=lambda call: call.data.startswith('police_'))
def handle_police_menu(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"Вы выбрали {call.data}")

@bot.callback_query_handler(func=lambda call: call.data.startswith('rosgvardiya_'))
def handle_rosgvardiya_menu(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"Вы выбрали {call.data}")

@bot.callback_query_handler(func=lambda call: call.data.startswith('good_'))
def handle_goods(call):
    bot.answer_callback_query(call.id)
    if call.data == 'good_1':
        bot.send_message(call.message.chat.id, "1 Пункт")
    elif call.data == 'good_2':
        bot.send_message(call.message.chat.id, "2 Пункт")

@bot.callback_query_handler(func=lambda call: call.data.startswith('sec_'))
def handle_security_menu(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"Вы выбрали {call.data}")

@bot.callback_query_handler(func=lambda call: call.data.startswith('video_'))
def handle_video_menu(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"Вы выбрали {call.data}")

@bot.callback_query_handler(func=lambda call: call.data == 'back_to_author')
def handle_back_to_author(call):
    show_author_menu(call)

# Запуск бота
bot.polling()'''


import requests
from bs4 import BeautifulSoup
import json
import uuid
import re

url = 'https://www.consultant.ru/'  # ваш URL
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    ul_lists = soup.find_all('ul', class_='useful-links__list_dashed')

    results = []

    total_ul = len(ul_lists)

    # Регулярное выражение для извлечения номера из ссылки
    pattern = re.compile(r'/document/cons_doc_LAW_(\d+)/')

    for index, ul in enumerate(ul_lists):
        # Пропускаем последний список
        if index == total_ul - 1:
            continue

        for li in ul.find_all('li'):
            a = li.find('a')
            if a:
                title_raw = a.get_text()
                title_clean = title_raw.replace('\xa0', ' ').strip()
                link = a['href']
                # Попытка извлечь номер из ссылки
                match = pattern.search(link)
                if match:
                    номер = match.group(1)
                else:
                    номер = None  # или оставить пустым, если номер не найден

                # Генерируем уникальный ID
                unique_id = str(uuid.uuid4())

                results.append({
                    'id': unique_id,
                    'Название': title_clean,
                    'Ссылка': link,
                    'Номер': номер
                })

    # Делим список пополам
    mid_point = len(results) // 2
    first_half = results[:mid_point]
    second_half = results[mid_point:]

    # Сохраняем в два файла
    with open('codes.json', 'w', encoding='utf-8') as f1:
        json.dump(first_half, f1, ensure_ascii=False, indent=4)

    with open('laws.json', 'w', encoding='utf-8') as f2:
        json.dump(second_half, f2, ensure_ascii=False, indent=4)

    print('Данные успешно сохранены в файлы codes.json и laws.json')
else:
    print(f'Ошибка при загрузке страницы: {response.status_code}')