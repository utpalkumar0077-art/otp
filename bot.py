import telebot
from telebot.types import *

TOKEN = "8719940323:AAG8KOoDAUbgCiATKHQwgwDrHL0ZGVTG9jg"
CHANNEL = "@ff_bro2"
ADMIN_ID = 8941759370

bot = telebot.TeleBot(TOKEN)

users = {}

def get_user(uid):
    if uid not in users:
        users[uid] = {
            "balance": 0,
            "referrals": 0
        }
    return users[uid]

@bot.message_handler(commands=['start'])
def start(message):
    uid = message.from_user.id

    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton(
            "📢 Join Channel",
            url=f"https://t.me/{CHANNEL.replace('@','')}"
        )
    )
    kb.add(
        InlineKeyboardButton(
            "✅ Verify",
            callback_data="verify"
        )
    )

    bot.send_message(
        uid,
        "প্রথমে চ্যানেল Join করুন।",
        reply_markup=kb
    )

@bot.callback_query_handler(func=lambda c: c.data == "verify")
def verify(call):
    uid = call.from_user.id

    try:
        member = bot.get_chat_member(CHANNEL, uid)

        if member.status in ["member", "administrator", "creator"]:
            menu(uid)
        else:
            bot.answer_callback_query(
                call.id,
                "চ্যানেল Join করুন।"
            )

    except:
        bot.answer_callback_query(
            call.id,
            "Join যাচাই করা যায়নি।"
        )

def menu(uid):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("👥 Referral Link")
    kb.row("💰 Balance", "💸 Withdraw")

    bot.send_message(
        uid,
        "মেনু ওপেন হয়েছে।",
        reply_markup=kb
    )

@bot.message_handler(func=lambda m: m.text == "👥 Referral Link")
def ref(message):
    link = f"https://t.me/{bot.get_me().username}?start={message.from_user.id}"

    bot.send_message(
        message.chat.id,
        f"আপনার Referral Link:\n\n{link}"
    )

@bot.message_handler(func=lambda m: m.text == "💰 Balance")
def balance(message):
    data = get_user(message.from_user.id)

    bot.send_message(
        message.chat.id,
        f"Balance: {data['balance']} টাকা\nReferrals: {data['referrals']}"
    )

@bot.message_handler(func=lambda m: m.text == "💸 Withdraw")
def withdraw(message):
    data = get_user(message.from_user.id)

    if data["balance"] < 3:
        bot.send_message(
            message.chat.id,
            "Withdraw করতে কমপক্ষে ৩ টাকা লাগবে।"
        )
        return

    username = message.from_user.username or "No Username"

    bot.send_message(
        ADMIN_ID,
        f"""
💸 Withdraw Request

User ID: {message.from_user.id}
Username: @{username}

Amount: {data['balance']} টাকা
"""
    )

    data["balance"] = 0

    bot.send_message(
        message.chat.id,
        "Withdraw Request পাঠানো হয়েছে।"
    )

bot.infinity_polling()