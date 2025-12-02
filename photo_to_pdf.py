from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import CommandHandler,CallbackQueryHandler,MessageHandler,ConversationHandler,ApplicationBuilder ,filters,ContextTypes
from fpdf import FPDF
import os
Photos ,Button = range(2)
user_photos = {}

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("now you can Upload you photos")
    return Photos
async def upload(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    photofile = update.message.photo[-1]
    try:
        file_path = f"D:\photo\{user_id}\{photofile.file_unique_id}.jpg"
        os.makedirs(f"D:\photo\{user_id}", exist_ok=True)
        photo = await context.bot.get_file(photofile.file_id)
        await photo.download_to_drive(file_path)
        user_photos.setdefault(user_id, []).append(file_path)
        await update.message.reply_text("Photo is saved ")
        return await Finish(update,context)
    except Exception as e:
        print(f"\n{e}")
        await update.message.reply_text("Photo is not saved")
        return 
async def Finish(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Finish",callback_data="finish")],
        [InlineKeyboardButton("Continue",callback_data="continue") ],
        [InlineKeyboardButton("Cancel",callback_data="cancel")]
    ]
    markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("what do you think\n",reply_markup=markup)
    return Button
async def Finish_handler(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "finish":
        return await Converter(update,context)
    elif query.data == "continue":
        await query.edit_message_text("Upload next Photo")
        return Photos
    elif query.data == "cancel":
        return await cancel(update,context)
async def Converter(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.callback_query.from_user.id
    photos = user_photos.get(user_id,[])
    pdf = FPDF()

    for photo in photos:
        pdf.add_page()
        pdf.image(photo , x=10,y=10,w=190)
    output_path = f"D:\photo\{user_id}\output.pdf"
    pdf.output(output_path)

    await update.callback_query.message.reply_document(document=output_path,filename="converted_pdf")
    await update.callback_query.message.reply_text("✅ PDF created from your photos!")
    
    for f in photos:
        os.remove(f)
    os.remove(output_path)
    user_photos[user_id] = []
    return ConversationHandler.END
async def cancel(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.callback_query.from_user.id
    folder = f"D:\photo\{user_id}"
    if os.path.exists(folder):
        for f in os.listdir(folder):
            file_path = os.path.join(folder, f)
            os.remove(file_path)
        os.rmdir(folder)
    user_photos.pop(user_id, None)
    await update.callback_query.message.reply_text("🧹 Photos cleared.")
    return ConversationHandler.END
handle_converation = ConversationHandler(
    entry_points = [CommandHandler("start",start)],
    states = {
        Photos :[MessageHandler(filters.PHOTO,upload)],
        Button :[CallbackQueryHandler(Finish_handler)]
    },
    fallbacks = [CommandHandler("cancel",cancel)]
)

app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(handle_converation)
app.run_polling()