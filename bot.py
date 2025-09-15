import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Tokeningiz
TOKEN = "8391309835:AAEpzJS9M3aJCxffYCIwQs4EIeKCzTzOmwM"
bot = telebot.TeleBot(TOKEN)

# Kanal manzili
CHANNEL_LINK = "https://t.me/Geografiya_attestatsiya1"

# Start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    join_btn = InlineKeyboardButton("📢 Kanalga qo‘shilish", url=CHANNEL_LINK)
    check_btn = InlineKeyboardButton("✅ Tekshirish", callback_data="check_sub")
    markup.add(join_btn)
    markup.add(check_btn)
    
    bot.send_message(message.chat.id,
                     "Assalomu alaykum!\n\nBotdan foydalanish uchun avval kanalga obuna bo‘ling 👇",
                     reply_markup=markup)

# Kanalga obuna tekshirish funksiyasi
def check_subscription(user_id):
    try:
        member = bot.get_chat_member("@Geografiya_attestatsiya1", user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

# Callback handler
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "check_sub":
        if check_subscription(call.from_user.id):
            show_menu(call.message.chat.id)
        else:
            bot.answer_callback_query(call.id, "❌ Avval kanalga a'zo bo‘ling!")
    elif "sinf" in call.data:
        show_subjects(call.message.chat.id, call.data)
    elif "_" in call.data:
        grade, subject = call.data.split("_")
        bot.send_message(call.message.chat.id, f"{grade} - {subject} testlari hozircha tayyorlanmoqda... 📖")
    elif call.data == "🎲 Aralash test":
        bot.send_message(call.message.chat.id, "Aralash testlar tayyorlanmoqda... 🎲")
    elif call.data == "back_menu":
        show_menu(call.message.chat.id)

# Asosiy menyu
def show_menu(chat_id):
    markup = InlineKeyboardMarkup(row_width=2)
    classes = ["5-sinf", "6-sinf", "7-sinf", "8-sinf", "9-sinf", "10-sinf", "11-sinf", "🎲 Aralash test"]
    
    buttons = [InlineKeyboardButton(c, callback_data=c) for c in classes]
    markup.add(*buttons)
    
    bot.send_message(chat_id, "📚 Sinfni tanlang:", reply_markup=markup)

# Sinf ichidagi fanlar
def show_subjects(chat_id, grade):
    markup = InlineKeyboardMarkup(row_width=2)
    subjects = ["Matematika", "Ona tili", "Ingliz tili", "Geografiya", "Tarix", "Fizika", "Kimyo", "Biologiya", "Informatika"]
    buttons = [InlineKeyboardButton(s, callback_data=f"{grade}_{s}") for s in subjects]
    
    # Ortga tugmasi
    back_btn = InlineKeyboardButton("⬅️ Ortga", callback_data="back_menu")
    
    markup.add(*buttons)
    markup.add(back_btn)
    
    bot.send_message(chat_id, f"✍️ {grade} fanlaridan birini tanlang:", reply_markup=markup)

bot.polling(none_stop=True)
