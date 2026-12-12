lse:
            timport os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
properties = []

async def start(update, context):
    keyboard = [
        [InlineKeyboardButton("Property Dekhein", callback_data="view")],
        [InlineKeyboardButton("Contact", callback_data="contact")],
    ]
    await update.message.reply_text("Assalam-o-Alaikum! Virk Property Bot me khush amdeed", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update, context):
    q = update.callback_query
    await q.answer()
    if q.data == "view":
        if not properties:
            await q.edit_message_text("Abhi koi property available nahi hai.")
        else:
            await q.edit_message_text("\n\n".join(properties))
    if q.data == "contact":
        await q.edit_message_text("Contact: 0300-1234567")

async def add(update, context):
    if context.args:
        properties.append(" ".join(context.args))
        await update.message.reply_text("Property add ho gayi")
    else:
        await update.message.reply_text("Use: /add 5 Marla Plot Lahore 50 Lakh")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()ext = "\n\n".join(properties)
            awa
