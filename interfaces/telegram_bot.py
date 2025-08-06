# interfaces/telegram_bot.py
import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
AUTHORIZED_USERS = {int(os.getenv("TELEGRAM_ADMIN_ID", "0"))}

logger = logging.getLogger("TelegramBot")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in AUTHORIZED_USERS:
        await update.message.reply_text("Unauthorized.")
        return
    await update.message.reply_text("📈 Trading Bot is online.\nUse /run to execute a strategy.")

async def run_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in AUTHORIZED_USERS:
        await update.message.reply_text("Unauthorized.")
        return

    from main import main  # Import runtime
    main()
    await update.message.reply_text("✅ Strategy executed.")

def start_bot():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("run", run_bot))

    logger.info("Telegram bot started.")
    app.run_polling()
