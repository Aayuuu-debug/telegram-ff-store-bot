import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
)

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", "10000"))
RENDER_URL = os.getenv("RENDER_EXTERNAL_URL")

async def start(update: Update, context):
    await update.message.reply_text(
        "🔥 Welcome to GARENA FF STORE! 🎮\n\n"
        "💎 Premium Free Fire Accounts Available!\n\n"
        "Welcome! ❤️"
    )

def main():
    if not TOKEN or not RENDER_URL:
        raise ValueError("BOT_TOKEN or RENDER_EXTERNAL_URL missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=TOKEN,
        webhook_url=f"{RENDER_URL}/{TOKEN}"
    )

if __name__ == "__main__":
    main()
