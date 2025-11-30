# bot.py
import json
from datetime import datetime
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

# Путь к файлу гороскопа (в корне проекта)
WEEKLY_FILE = "weekly_horoscope.json"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("♈ Овен", callback_data="Овен"),
         InlineKeyboardButton("♉ Телец", callback_data="Телец"),
         InlineKeyboardButton("♊ Близнецы", callback_data="Близнецы"),
         InlineKeyboardButton("♋ Рак", callback_data="Рак")],
        [InlineKeyboardButton("♌ Лев", callback_data="Лев"),
         InlineKeyboardButton("♍ Дева", callback_data="Дева"),
         InlineKeyboardButton("♎ Весы", callback_data="Весы"),
         InlineKeyboardButton("♏ Скорпион", callback_data="Скорпион")],
        [InlineKeyboardButton("♐ Стрелец", callback_data="Стрелец"),
         InlineKeyboardButton("♑ Козерог", callback_data="Козерог"),
         InlineKeyboardButton("♒ Водолей", callback_data="Водолей"),
         InlineKeyboardButton("♓ Рыбы", callback_data="Рыбы")],
        [InlineKeyboardButton("🔄 Обновить", callback_data="refresh")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🔮 Выбери свой знак, жертва звёзд.\n«Звёзды шутят, а ты — жертва»",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    sign = query.data
    if sign == "refresh":
        await start(query, context)
        return

    today = datetime.now().strftime("%Y-%m-%d")
    try:
        with open(WEEKLY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        horoscope = data.get(today, {}).get(sign, "Гороскоп сбежал с котом. Загляни завтра!")
    except FileNotFoundError:
        horoscope = "⚠️ Астролог спит. Или его уволили."

    keyboard = [[InlineKeyboardButton("⬅️ Назад", callback_data="refresh")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        text=f"✨ **{sign}**, {datetime.now().strftime('%d.%m.%Y')}\n\n{horoscope}\n\n🐾 *«Звёзды шутят, а ты — жертва»*",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    token = os.environ.get("8425398700:AAGwI2zoxhRT0ry2AiF3du4iGrPBvWn053c")
    if not token:
        raise ValueError("8425398700:AAGwI2zoxhRT0ry2AiF3du4iGrPBvWn053c")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("🚀 Бот запущен на Railway!")
    app.run_polling()