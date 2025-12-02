import requests 
from telegram import Update ,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import  ConversationHandler,CommandHandler,MessageHandler ,CallbackQueryHandler ,ApplicationBuilder,ContextTypes,filters

City,Fetch ,Other_city = range(3)

async def ask_weather_report(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌤 welcom to weather report \n type city ")
    return Fetch
async def CityWeather(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    
    weather_access_key = "204ba89d6ccf78c53b72481c48de6038"
    if update.message:
        context.user_data["city"]= update.message.text
        city = context.user_data["city"]
    else :
        city = context.user_data["city"]
    url =   f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_access_key}&units=metric"
    try:
        request = requests.get(url)
        data = request.json()
        if data["cod"] != 200:
            await update.message.reply_text(f"City not found: {city}")
            return
        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]

        message = (
            f"🌤 Weather in {city.title()}:\n"
            f"- Condition: {weather}\n"
            f"- Temperature: {temp}°C\n"
            f"- Humidity: {humidity}%"
        )
        keboard = [
            [InlineKeyboardButton("Refresh",callback_data='refresh')],
            [InlineKeyboardButton("change_city",callback_data='city')]
        ]

        markup = InlineKeyboardMarkup(keboard)
        await update.message.reply_text(message, reply_markup=markup)
        return City
    except Exception as e:
        await update.message.reply_text("sorry we can fetch the weather data")
        
    
   
async def handle_refresh(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "refresh":
        return await CityWeather(update,context)
    elif query.data == "city":
        await query.edit_message_text("Which city weather do you like to know")
        return Other_city
async def other_city(update:Update,context:ContextTypes.DEFAULT_TYPE):
    return await CityWeather(update,context)
async def cancle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("converation terminated")
    return ConversationHandler.END
    
hundle_conversation = ConversationHandler(
    entry_points = [CommandHandler("weather",ask_weather_report)],
    states = {
        Fetch :[MessageHandler(filters.TEXT & ~filters.COMMAND,CityWeather)],
        Other_city: [MessageHandler(filters.TEXT & ~filters.COMMAND,other_city)],
        City:[CallbackQueryHandler(handle_refresh)]   
    },
    fallbacks=[CommandHandler("cancle" ,cancle)] 
)
app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(hundle_conversation)
app.run_polling()