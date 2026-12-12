import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

properties = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🏠 Property Dekhein", callback_data="view")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")],
    ]
    await update.message.reply_text(
        "Assalam-o-Alaikum! Virk Property Bot me khush amdeed 🏡\n\nNeeche se select karein:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "view":
        if not properties:
            await q.edit_message_text("Abhi koi property available nahi hai. Baad me check karein.")
        else:
            text = "\n\n".join(properties)
            await q.edit_message_text(text)
    elif q.data == "contact":
        await q.edit_message_text("Contact ke liye WhatsApp karein: 0300-1234567")

async def add(update: Update, context:
