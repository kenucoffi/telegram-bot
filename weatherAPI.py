import requests
from telegram import Update
from telegram.ext import CommandHandler ,ApplicationBuilder,ContextTypes

async def ask_weather(update:Update , context:ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("you have to pass city after the command \n /wether Addis Ababa")
        return
    
    weather_access_key = "204ba89d6ccf78c53b72481c48de6038"
    city = "".join(context.args)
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
        await update.message.reply_text(message)
    except Exception as e:
        await update.message.reply_text("sorry we can fatch the weather right now")
    
app =ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()
app.add_handler(CommandHandler("weathr",ask_weather))
app.run_polling()

