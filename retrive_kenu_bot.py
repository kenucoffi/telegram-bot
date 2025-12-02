from telegram import Update
from telegram.ext import CommandHandler,ApplicationBuilder,ContextTypes

import sqlite3
from db import init_db

async def retrive_data(update:Update,context:ContextTypes.DEFAULT_TYPE):
    connect = sqlite3.connect("user.db")
    cursor = connect.cursor()
    cursor.execute("select * from users_form")
    results = cursor.fetchall()
    for result in results:
        await update.message.reply_text(f"{result}")
    connect.commit()
    connect.close()
init_db()
app = ApplicationBuilder().token("7810941425:AAGclw2jBnT1SPDPbqLUzXytu-LXBhwyKl8").build()
app.add_handler(CommandHandler("data",retrive_data))
app.run_polling()
