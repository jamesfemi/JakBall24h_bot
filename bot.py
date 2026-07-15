import os
import sys
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Retrieve the token from environment variables (Railway will provide this)
TOKEN = os.environ.get("TELEGRAM_TOKEN")

if not TOKEN:
    print("Error: TELEGRAM_TOKEN environment variable is missing!")
    sys.exit(1)

# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "👋 Hello! I am your **Letter & Word Count Bot**.\n\n"
        "Send me any text, and I will analyze it for you! I will count:\n"
        "* Total characters (with spaces)\n"
        "* Total characters (without spaces)\n"
        "* Total word count\n"
        "* Top letter frequencies"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")

# Message analyzer handler
async def analyze_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    # 1. Calculations
    char_count_with_spaces = len(text)
    char_count_no_spaces = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
    word_count = len(text.split())
    
    # 2. Letter frequency logic (ignores spaces, punctuation, case-insensitive)
    freq = {}
    for char in text.lower():
        if char.isalpha():
            freq[char] = freq.get(char, 0) + 1
            
    # Sort frequencies to show the most used letters first
    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
    freq_text = "\n".join([f"• **{char.upper()}**: {count} times" for char, count in sorted_freq])
    if not freq_text:
        freq_text = "No letters found."

    # 3. Format response
    response_message = (
        f"📊 **Text Analysis Result:**\n\n"
        f"📝 **Words:** {word_count}\n"
        f"🔤 **Characters (with spaces):** {char_count_with_spaces}\n"
        f"🔠 **Characters (no spaces):** {char_count_no_spaces}\n\n"
        f"🔥 **Top Letter Frequencies:**\n{freq_text}"
    )
    
    await update.message.reply_text(response_message, parse_mode="Markdown")

# Main execution entrypoint
if __name__ == "__main__":
    print("Starting bot...")
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Register handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, analyze_text))
    
    # Start polling Telegram servers for updates
    app.run_polling()
