from telebot import TeleBot
from telebot.types import Message , KeyboardButton , ReplyKeyboardMarkup ,ReplyKeyboardRemove
from countryinfo import CountryInfo

def button():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard = KeyboardButton("Country")
    markup.add(keyboard)
    return markup


TOKEN = "8785650719:AAHD8DUnuaSacuv9w1wy0i6BzQoKMHxRBjs"
bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start','help'])
def commands(message:Message):
    chat_id = message.chat.id
    if message.text == '/start':
        bot.send_message(chat_id,f"Salom ", reply_markup=button())

    else:
        bot.send_message(chat_id, f"Yordam uchun @MRU571 ga murojaat qiling! ")




@bot.message_handler(regexp="Country")
def choose_country(message:Message):
    chat_id = message.chat.id
    msg = bot.send_message(chat_id , f"Davlat kiriting" ,reply_markup=ReplyKeyboardRemove())
    bot.register_next_step_handler(msg,country_info)

def country_info(message:Message):
    chat_id = message.chat.id
    country = message.text
    try:
        info = CountryInfo(country).info()
        bot.send_message(chat_id, f" Name: {info['name']}\nCapital: {info['capital']}\nWikipedia: {info['wiki']}\n",
                         reply_markup=button())
    except:
        bot.send_message(chat_id,f"Xatolik", reply_markup=button() )


if __name__ == "__main__":
    print("Bot ishga tushdi")
    bot.infinity_polling()