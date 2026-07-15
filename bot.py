import os
from collections import Counter
import telebot

# Read the bot token from Render's environment variables
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is missing!")

bot = telebot.TeleBot(BOT_TOKEN)

# Welcome message when someone starts the bot
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "👋 **Welcome to the Letter Count Bot!**\n\n"
        "Send me any text, and I will instantly analyze it for you. "
        "I will calculate:\n"
        "• Total characters (with spaces)\n"
        "• Total characters (no spaces)\n"
        "• Word count\n"
        "• A breakdown of how many times each letter appears!"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

# Handle all incoming text messages
@bot.message_handler(content_types=['text'])
def analyze_text(message):
    text = message.text
    
    # Core metrics
    char_count_with_spaces = len(text)
    char_count_no_spaces = len(text.replace(" ", ""))
    word_count = len(text.split())
    
    # Calculate character/letter frequency (ignoring spaces and case-insensitive)
    clean_text = "".join(char for char in text.lower() if char.isalnum())
    char_frequencies = Counter(clean_text).most_common(10) # Top 10 most common
    
    freq_breakdown = ""
    if char_frequencies:
        freq_breakdown = "\n\n📊 **Top Letter Frequencies:**\n"
        for char, count in char_frequencies:
            freq_breakdown += f"• `{char}`: {count}\n"

    # Format response
    response = (
        "📝 **Text Analysis Results:**\n"
        "---------------------------\n"
        f"🔢 **Characters (with spaces):** {char_count_with_spaces}\n"
        f"🚫 **Characters (no spaces):** {char_count_no_spaces}\n"
        f"📖 **Word Count:** {word_count}"
        f"{freq_breakdown}"
    )
    
    bot.reply_to(message, response, parse_mode="Markdown")

# Keep the bot continuously listening for messages
if __name__ == "__main__":
    print("Bot is running... Polling for messages.")
    bot.infinity_polling()
