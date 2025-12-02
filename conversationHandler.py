from telegram import Update
from telegram.ext import ContextTypes,  ConversationHandler, CommandHandler, MessageHandler,ApplicationBuilder,filters

Name,Age = range(2)
async def ask_name(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("What is your name")
    return Name

async def ask_age(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["name"] = update.message.text
    await update.message.reply_text("How old are you")
    return Age 

async def EndofConvesation(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    name = context.user_data['name']
    age = update.message.text
    await update.message.reply_text(f"successfuly sent your name is {name} your age is {age}")
    return  ConversationHandler.END
async def cancle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("conversation canceld")
    return  ConversationHandler.END

hundle_converation =  ConversationHandler(
    entry_points = [CommandHandler("startform" ,ask_name)],
    states = {
       Name: [MessageHandler(filters.TEXT & ~filters.COMMAND ,ask_age)],
       Age: [ MessageHandler(filters.TEXT & ~filters.COMMAND ,EndofConvesation)]
    },
    fallbacks = [CommandHandler("cancel", cancle)]
)

app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()

app.add_handler(hundle_converation)

app.run_polling()
