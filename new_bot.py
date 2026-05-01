
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

TOKEN = "8202579706:AAHpuhKx7Hpct_mxo3saMSI0zMRhAM06zoc"
test={
            {"question":"Python dasturida ekranga chiqarish uchun qaysi funksiya ishlatiladi?",
         "options":["echo()","print()","write()"], "answer":1},
         {"question":"qaysi biri dasturlsh tili emas ? ",
         "options":["HTML","PHP","GITHUB"], "aneswer":1},
         {"question":"Python dasturida qaysi biri true va false qiymatni qaytaradi ? ",
         "options":["int","bool","str"], "answer":2},
         {"question":"Python dasturida qaysi list qaysi qafus bilan yoziladi?",
         "options":["{}","()","[]"], "answer":1},
         {"question":"Python dasturida qaysi biri kitub honalarni chaqirish da ishlatiladi ?",
         "options":["def","input","import"], "answer":3},
}


user_data = {}

def start(update: Update, context: CallbackContext):
    user_id = update.message.from_user.id
    user_data[user_id] = {"index": 0, "score": 0}
    send_question(update, context)

def send_question(update, context):
    user_id = update.message.from_user.id
    index = user_data[user_id]["index"]

    if index >= len(test):
        update.message.reply_text(
            f" Test tugadi!\n Ball: {user_data[user_id]['score']} / {len(test)}")
        return

    q = test[index]
    keyboard = ReplyKeyboardMarkup([[opt] for opt in q["options"]], resize_keyboard=True)
    update.message.reply_text(q["question"], reply_markup=keyboard)

def answer(update: Update, context: CallbackContext):
    user_id = update.message.from_user.id
    text = update.message.text
    index = user_data[user_id]["index"]

    if text == test[index]["answer"]:
        user_data[user_id]["score"] += 1
        update.message.reply_text(" To‘g‘ri!")
    else:
        update.message.reply_text(" Noto‘g‘ri!")

    user_data[user_id]["index"] += 1
    send_question(update, context)

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, answer))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
