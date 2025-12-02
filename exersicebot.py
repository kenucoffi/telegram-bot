from telegram import InlineKeyboardButton,InlineKeyboardMarkup,Update
from telegram.ext import ApplicationBuilder, CallbackQueryHandler ,CommandHandler,ContextTypes

async def feadback(update:Update ,context=ContextTypes.DEFAULT_TYPE):
    feadback_key = [
        [InlineKeyboardButton("👍 Good" , callback_data='1')],
        [InlineKeyboardButton("😐 Okay" ,callback_data='2')],
        [InlineKeyboardButton("👎 Bad" ,callback_data='3')],
    ]
    markup = InlineKeyboardMarkup(feadback_key)
    await update.message.reply_text("how do you rate owr app",reply_markup=markup)
async def handle_fedback(update:Update ,context=ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer("Feadback Recived")

    if query.data == '1':
        await query.edit_message_text("Thank you very much")
    elif query.data == '2':
        await query.edit_message_text("we will try more Thank you for your feadback")
    elif query.data == '3':
        await query.edit_message_text("we will try to improve Thank you for your fead back ")

app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(CommandHandler('feadback',feadback))
app.add_handler(CallbackQueryHandler(handle_fedback))
app.run_polling()

