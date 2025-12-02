from telegram import Update
from telegram.ext import CommandHandler,MessageHandler,filters,ApplicationBuilder,ContextTypes


async def recive_medias(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        photo = update.message.document
        photoname = photo.file_name
        try: 
            file = await context.bot.get_file(update.message.photo.file_id)
            await file.download_to_drive(f"D:\ {photoname}")
            await update.message.reply_text("the photo is successfuly recived")
        except :
            await update.message.reply_text("sorry some thing is wrong try agan")
        await update.message.reply_text("the photo is successfuly recived")
    elif update.message.video:
        video = update.message.document
        videoname = video.file_name
        try: 
            file = await context.bot.get_file(update.message.video.file_id)
            await file.download_to_drive(f"D:\ {videoname}")
            await update.message.reply_text("the document is successfuly recived")
        except :
            await update.message.reply_text("sorry some thing is wrong try agan")
        await update.message.reply_text("the video is successfuly recived")
    elif update.message.voice:
        voice = update.message.document
        voicename = voice.file_name
        try: 
            file = await context.bot.get_file(update.message.voice.file_id)
            await file.download_to_drive(f"D:\ {voicename}")
            await update.message.reply_text("the voice is successfuly recived")
        except :
            await update.message.reply_text("sorry some thing is wrong try agan")
        await update.message.reply_text("the voice is successfuly recived")
    elif update.message.audio:
        audio = update.message.audio
        audioname= audio.file_name
        try: 
            file = await context.bot.get_file(update.message.audio.file_id)
            await file.download_to_drive(f"D:\ {audioname}")
            await update.message.reply_text("the audio is successfuly recived")
        except :
            await update.message.reply_text("sorry some thing is wrong try agan")
    elif update.message.document:
        doc = update.message.document
        filename = doc.file_name
        try: 
            file = await context.bot.get_file(update.message.document.file_id)
            await file.download_to_drive(f"D:\ {filename}")
            await update.message.reply_text("the document is successfuly recived")
        except :
            await update.message.reply_text("sorry some thing is wrong try agan")
    else :
        await update.message.reply_text("i did't recognize the media ")
async def help(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("you can send any media photo,vedio,document,voice,audio")
    
app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(MessageHandler(filters.ALL,recive_medias))
app.run_polling()
