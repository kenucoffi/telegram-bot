from telegram import Update ,InlineKeyboardButton,InlineKeyboardMarkup # Handles message content
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler,filters, ContextTypes,CallbackQueryHandler  # Bot tools

# Function that handles the /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I'm kenisa tetemke.")  # Bot replies
async def help(update:Update,context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("what can i help you")
async def about(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("you are in about page")
async def echo(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"you sey {update.message.text} right")
async def echo2(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"{update.message.text} kenu you doing well")
async def formate(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("* bold text message* _ italic text message_",parse_mode="Markdown")

# user Menu using buttons

async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard = [
            [InlineKeyboardButton("Computer science",callback_data='1')],
            [InlineKeyboardButton("astronomy",callback_data='2')]
            ] 
    markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("choose department ",reply_markup= markup)
async def handle_click(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data =='1':
        await query.edit_message_text("oow computer science is good department")
    elif query.data == '2':
        await query.edit_message_text("oow astronomy is facinating department")
# Create the application and pass your bot token/
app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()

# Add a command handler for the /start command
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help))
app.add_handler(CommandHandler("about",about))
app.add_handler(MessageHandler(filters.TEXT & filters.Regex("(?i)hi|hello|hey"), echo2))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND ,echo))
app.add_handler(CommandHandler("formate",formate))
app.add_handler(CommandHandler("menu",menu))
app.add_handler(CallbackQueryHandler(handle_click))
# Run the bot continuously and check for messages
app.run_polling()