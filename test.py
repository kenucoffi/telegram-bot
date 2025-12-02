from telegram import InlineQueryResultArticle, InputTextMessageContent, Update
from telegram.ext import ApplicationBuilder, InlineQueryHandler, ContextTypes
from uuid import uuid4

async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    results = [
        InlineQueryResultArticle(
            id=str(uuid4()),
            title="Option A",
            input_message_content=InputTextMessageContent("You selected option A")
        ),
        InlineQueryResultArticle(
            id=str(uuid4()),
            title="Option B",
            input_message_content=InputTextMessageContent("You selected option B")
        ),
    ]
    await update.inline_query.answer(results, cache_time=0)

app = ApplicationBuilder().token("7810941425:AAGclw2jBnT1SPDPbqLUzXytu-LXBhwyKl8").build()
app.add_handler(InlineQueryHandler(inline_query))
app.run_polling()