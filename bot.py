


import os

from dotenv import load_dotenv
from google import genai

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not BOT_TOKEN or not GEMINI_API_KEY:
    raise ValueError("Missing BOT_TOKEN or GEMINI_API_KEY in .env")

client = genai.Client(api_key=GEMINI_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! 👋 Welcome to Toolkit AI.\n"
        "I'm now powered by Gemini! Ask me anything."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        response = await client.aio.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=user_message
)

        answer = response.text or "I couldn't generate an answer."
        await update.message.reply_text(answer)

    except Exception as error:
        print("Gemini error:", error)
        await update.message.reply_text(
            "Sorry, I couldn't process that request. Please try again."
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("Toolkit AI is running with Gemini!")
    app.run_polling()

if __name__ == "__main__":
    main()