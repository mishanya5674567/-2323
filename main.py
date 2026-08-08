import telebot
import random
from bot_logic import *
import os   
from bot_settings import API_TOKEN

    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot(API_TOKEN)
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!(/hello, /bye, /global_poteplenie, /global_facts, /help, /global_reasons)')

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['global_poteplenie'])
def send_global_poteplenie(message):
    bot.reply_to(message, "Глобальное потепление — это процесс постепенного и длительного повышения средней температуры климатической системы Земли")

@bot.message_handler(commands=['global_facts'])
def send_global_facts(message):
    bot.reply_to(message, facts())

@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "/hello, /bye, /global_poteplenie, /global_facts")

@bot.message_handler(commands=['global_reasons'])
def send_global_reasons(message):
    bot.reply_to(message, reasons())




@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, answer())




bot.polling()