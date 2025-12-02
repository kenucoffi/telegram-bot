from telegram import Update ,BotCommand
from telegram.ext import ConversationHandler, CommandHandler, filters,MessageHandler ,ApplicationBuilder,ContextTypes
import requests

Tiktok = range(1)
group_name = "@tech_ethiopia"
def expand_tiktok_url(short_url):
    try:
        response = requests.get(short_url,allow_redirects=True,timeout=10)        
        return response.url
    except Exception as e:
        return None
async def ask_url(update:Update,context:ContextTypes.DEFAULT_TYPE):
    chat_id = 1289814891
    url =f"{update.message.text}"
    full_url = expand_tiktok_url(url)
    await update.message.reply_text(f"{full_url}")
    if not full_url or "tiktok.com" not in full_url:
        await update.message.reply_text("❌ Invalid TikTok URL.")
        return
    api_url = f"https://tikwm.com/api/?url={full_url}"
    try:
        req = requests.get(api_url).json()
        video = req["data"]["play"]
        await update.message.reply_video(video=video) 
    except Exception as es:
        await update.message.reply_text(f"Invalid url!!!!{es}")    
async def ask_help(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("you can type any url to get vedio")

async def cancle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("cancel successfuy")
    return ConversationHandler.END

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    chat = 1636902574
    await update.message.reply_text("wellcom")
    member = await context.bot.get_chat_member(chat_id=chat,user_id=user_id) 
    try:
        if member.status not in ["left","kicked"] :
            return Tiktok 
        else:
            await update.message.reply_text(
                "❗ To use this bot, you must join our Telegram channel first:\n\n"
                "👉 [Join Channel](https://t.me/+V4d1rvflTwszMmQ8)\n\n"
                "After joining, send /start again.",
                parse_mode="Markdown",
                disable_web_page_preview=True)
            return 
    except Exception as ex:
        await update.message.reply_text(
            "❗ To use this bot, you must join our Telegram channel first:\n\n"
            "👉 [Join Channel](https://t.me/+V4d1rvflTwszMmQ8)\n\n"
            "After joining, send /start again.",
            parse_mode="Markdown",
            disable_web_page_preview=True)
        print(ex) 
handle_conversation=ConversationHandler(
    entry_points=[CommandHandler("start",start)],
    states ={
        Tiktok:[MessageHandler(filters.TEXT & ~filters.COMMAND ,ask_url)],
    },
    fallbacks=[CommandHandler("cancel",cancle)]
)
app = ApplicationBuilder().token("7810941425:AAGclw2jBnT1SPDPbqLUzXytu-LXBhwyKl8").build() 
app.add_handler(CommandHandler("help",ask_help))
app.add_handler(handle_conversation)
app.run_polling()