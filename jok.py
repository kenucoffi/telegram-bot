import requests
from telegram import Update
from telegram.ext import CommandHandler,ApplicationBuilder ,ContextTypes

async def ask_jok(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    try:
        request = requests.get("https://official-joke-api.appspot.com/random_joke")
        data = request.json()
        jok = f" {data['setup']} \n \n {data['punchline']}"    
    except Exception as e:
        jok = "sorry i cant fetch jok right now"

    await update.message.reply_text(jok)

app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(CommandHandler('jock',ask_jok))
app.run_polling()
