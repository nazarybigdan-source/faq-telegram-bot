import telebot
from telebot import types

TOKEN = "8302498197:AAHBaMcJZLBawFJS2T9kFFzktCU8Q9T0QNw"

bot = telebot.TeleBot(TOKEN)



@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("💰 Прайс", callback_data="price"),
        types.InlineKeyboardButton("ℹ️ Обо мне", callback_data="about")
    )

    markup.add(
        types.InlineKeyboardButton("📢 Мой канал", url="https://t.me/TITAN48_bot"),
        types.InlineKeyboardButton("🤖 Заказать бота", url="https://t.me/Nazar2299")
    )

    bot.send_message(
        message.chat.id,
        "Привет! 👋\n"
        "Я FAQ-бот.\n\n"
        "Выбери действие ниже 👇",
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "price":
        bot.send_message(
            call.message.chat.id,
            "💰 Прайс:\n"
            "- Простой бот — договорная\n"
            "- FAQ-бот — договорная\n"
            "- Бот + хостинг — договорная"
        )

    elif call.data == "about":
        bot.send_message(
            call.message.chat.id,
            "Я создаю Telegram-ботов 🤖\n"
            "Пишу код + размещаю на хостинге 🚀"
        )



bot.polling()
