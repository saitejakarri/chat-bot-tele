from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

import os
TOKEN = os.getenv("BOT_TOKEN")


waiting_users = []
active_chats = {}

def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "👋 Welcome to Anonymous Chat!\n"
        "Use /connect to find a partner and /disconnect to leave."
    )

def connect(update: Update, context: CallbackContext):
    user_id = update.message.chat_id

    if user_id in active_chats:
        update.message.reply_text("⚠️ You're already chatting! Use /disconnect first.")
        return

    if waiting_users and user_id not in waiting_users:
        partner_id = waiting_users.pop(0)
        active_chats[user_id] = partner_id
        active_chats[partner_id] = user_id

        context.bot.send_message(partner_id, "✅ You’re now connected! Say hi 👋")
        update.message.reply_text("✅ You’re now connected! Say hi 👋")
    else:
        if user_id not in waiting_users:
            waiting_users.append(user_id)
        update.message.reply_text("⏳ Waiting for a chat partner...")

def disconnect(update: Update, context: CallbackContext):
    user_id = update.message.chat_id

    if user_id in active_chats:
        partner_id = active_chats.pop(user_id)
        active_chats.pop(partner_id, None)
        context.bot.send_message(partner_id, "❌ Your partner left the chat.")
        update.message.reply_text("❌ You left the chat.")
    else:
        if user_id in waiting_users:
            waiting_users.remove(user_id)
        update.message.reply_text("⚠️ You're not in a chat.")

def relay(update: Update, context: CallbackContext):
    user_id = update.message.chat_id
    if user_id in active_chats:
        partner_id = active_chats[user_id]
        context.bot.send_message(partner_id, update.message.text)
    else:
        update.message.reply_text("⚠️ You’re not connected. Use /connect to find someone.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("connect", connect))
    dp.add_handler(CommandHandler("disconnect", disconnect))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, relay))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
