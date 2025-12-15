from telebot import types, TeleBot
from glob import iglob 
from library import Library
import os
import sys

API_TOKEN = '7927521781:AAE6BlsEF-3e-o-5CkTIUJ9p9HlWjt53rk8'
bot = TeleBot(API_TOKEN)

users_state = {}
photo = open('Phoebe.jpg', 'rb')

@bot.message_handler(commands=['start', 'hello'])
def start(message):
    bot.send_photo(message.chat.id, photo)
    welcome_message = f'Тебя приветсвует электронная библиотека Фиби\nВыбери:\n/category - список всех категорий книг\n/restart - перезапустить бот'
    bot.send_message(message.chat.id, welcome_message)

@bot.message_handler(commands=['category'])
def category(message):
    keyboard = types.InlineKeyboardMarkup()
    categories = Library().categories('books')
    for category in categories:
        button = types.InlineKeyboardButton(text=category, callback_data=category)
        keyboard.add(button)  
    bot.send_message(message.chat.id, 'Список всех категорий книг', reply_markup=keyboard)
        
@bot.callback_query_handler(func=lambda call: call.data.endswith('book'))
def callback_books(call):
    data = call.data.split('/')
    print(data)
    category = data[0]
    dict_books = Library().books('books/%s' % category)
    book_name = dict_books[int(data[1])]
    for file in iglob(f'books/{category}/{book_name}/*'):
        with open(f'{file}', 'rb') as book:
            bot.send_document(call.message.chat.id, book)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    categories = Library().categories('books')
    print(call.data)
    if call.data in categories:
        dict_books = Library().books('books/%s' % call.data)
        keyboard = types.InlineKeyboardMarkup()
        for book in dict_books:
            button_book = types.InlineKeyboardButton(text=dict_books[book], callback_data=f'{call.data}/{book}/book')
            keyboard.add(button_book)
        bot.send_message(call.message.chat.id, 'Выбор книги для скачивания\n/category - список всех категорий книг', reply_markup=keyboard)

@bot.message_handler(commands=['restart'])
def restart(message):
    bot.send_message(message.chat.id, 'Перезапускаю себя...')
    python = sys.executable
    os.execl(python, python, *sys.argv)

bot.polling()