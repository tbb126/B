from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import json
import os

# ----- CONFIG -----
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
ADMIN_ID = 123456789  # Replace with your Telegram ID
USERS_FILE = "users.json"

# Load users
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)
else:
    users = []

# ----- HELPERS -----
def save_users():
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# ----- COMMAND HANDLERS -----
def start(update: Update, context: CallbackContext):
    user = update.effective_user
    chat_id = update.effective_chat.id

    # Check new user
    if user.id not in users:
        users.append(user.id)
        save_users()
        # Notify admin
        context.bot.send_message(ADMIN_ID, f"New user started: {user.first_name} (@{user.username}) [{user.id}]")

    # Reply keyboard
    keyboard = [
        ["Start", "Help"],
        ["Refer", "Ok"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)
    context.bot.send_message(chat_id, "Welcome! Choose an option:", reply_markup=reply_markup)

def message_handler(update: Update, context: CallbackContext):
    user = update.effective_user
    chat_id = update.effective_chat.id
    text = update.message.text

    if text == "Start":
        image_url = "https://via.placeholder.com/400x200.png?text=Welcome"  # Replace with your image
        link = f"https://black-brimstone.2host.top/site.php?tg_id={user.id}&username={user.username}&first_name={user.first_name}"
        keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("Open Site", url=link)]])
        context.bot.send_photo(chat_id, image_url, caption="Click below:", reply_markup=keyboard)

    elif text == "Help":
        context.bot.send_message(chat_id, f"Admin ID: {ADMIN_ID}")

    elif text == "Refer":
        ref_link = f"https://black-brimstone.2host.top/site.php?ref={user.id}"
        context.bot.send_message(chat_id, f"Your referral link:\n{ref_link}")

    elif text == "Ok":
        context.bot.send_message(chat_id, "You clicked Ok!")

# ----- MAIN -----
def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, message_handler))

    updater.start_polling()
    print("Bot is running...")
    updater.idle()

if __name__ == "__main__":
    main()