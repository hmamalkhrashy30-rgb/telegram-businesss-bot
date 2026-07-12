from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = "8623951829:AAGaiazgrgm4bjcqcQWXMeQhhhc4AhzXN4E"

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.business_message:
        msg = update.business_message

        await context.bot.send_message(
            business_connection_id=msg.business_connection_id,
            chat_id=msg.chat.id,
            text="مرحبًا 👋\nشكرًا لتواصلك، سأرد عليك قريبًا."
        )

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, auto_reply))
app.run_polling()
