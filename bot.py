import os
import time
import logging
import random
import telebot

# 1. Setup logging to view outputs easily in Render logs
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 2. Fetch the API Token from Render Environment Variables
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    logging.critical("BOT_TOKEN missing! Please add it to your Render Environment Variables.")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# 3. List of Motivational Quotes (Feel free to add as many as you want!)
QUOTES = [
    "⚡ <b>Remember:</b> The trenches are won by those who show up every single day when no one is watching. Keep pushing.",
    "🚀 <b>Don't stop until you're proud.</b> Small progress every day adds up to big results.",
    "🦾 <b>Discipline</b> is choosing between what you want now and what you want most.",
    "🔥 Your future self is watching you right now through your memories. Make them proud.",
    "📈 If it was easy, everyone would do it. The struggle is where the growth happens.",
    "🎯 Focus on the execution, not the outcome. Build the routine, win the day.",
    "💎 Diamonds are created under pressure. Keep grinding, you are transforming.",
    "🌿 Great things take time. Do not grow weary of doing good, for at the proper time you will reap a harvest if you do not give up."
]

# 4. Handlers
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    user_name = message.from_user.first_name
    welcome_text = (
        f"🔥 <b>Welcome to Y_motivationbot, {user_name}!</b>\n\n"
        "Motivation gets you started. Discipline keeps you going. "
        "I am here to fuel your ambition and keep you focused.\n\n"
        "⚡ Tap <b>/motivate</b> to get a unique spark."
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['motivate'])
def send_motivation(message):
    # Selects a completely random quote from our list
    random_quote = random.choice(QUOTES)
    bot.reply_to(message, random_quote)

# 5. Continuous Background Loop Execution
if __name__ == "__main__":
    logging.info("Y_motivationbot is starting up with dynamic quotes...")
    while True:
        try:
            logging.info("Bot is polling for messages...")
            bot.infinity_polling(timeout=10, long_polling_timeout=5)
        except Exception as e:
            logging.error(f"Bot polling crashed: {e}. Restarting loop in 5 seconds...")
            time.sleep(5)
