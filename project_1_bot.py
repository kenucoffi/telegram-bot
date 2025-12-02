from telegram import Update ,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler , MessageHandler,CallbackQueryHandler,ConversationHandler, ContextTypes,filters,ApplicationBuilder

import sqlite3
from db import init_db
Name,Age,Role,Jobtitle ,Grade ,Conferm = range(6)
async def ask_name(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("hello\n insert your information to insert \n what is your name")
    return Name
async def ask_age(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["name"] = update.message.text
    await update.message.reply_text("How old are you")
    return Age
async def Role(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["age"] = update.message.text
    keybord = [
        [InlineKeyboardButton("Student" ,callback_data='student')],
        [InlineKeyboardButton("Job" ,callback_data='job')]
    ]
    markup = InlineKeyboardMarkup(keybord)
    await update.message.reply_text("select your role", reply_markup=markup)
    return Role
async def hundle_Role(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
     
    if query.data == 'student':
        context.user_data["role"] = query.data
        await query.edit_message_text("what is your grade")
        return Grade
    elif query.data == 'job' :
        await query.edit_message_text("Your Job title")
        context.user_data["role"] = query.data
        return Jobtitle 
async def asking_jobtitle(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["jobtitle"] = update.message.text
    return await conferm(update,context)
async def asking_grade(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["grade"] = update.message.text
    return await conferm(update,context)

async def conferm(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    name = context.user_data["name"]
    age = context.user_data["age"]
    role = context.user_data["role"]
    
    
    if role == 'student':
        grade = context.user_data["grade"]
        detail = f" grade: {grade}"
        
    elif role == 'job':
        job = context.user_data["jobtitle"]
        detail = f" job_title:{job}"
       

    summary = f"name:{name} , age:{age} ,role:{role} ,{detail} "
    
    keyboard = [
        [InlineKeyboardButton("Conferm",callback_data="conferm")],
        [InlineKeyboardButton("Cancel",callback_data="cancel")]
    ]
    markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(f"your data is\n{summary}\n do you want",reply_markup = markup)
    return Conferm
async def End_conversation(update:Update , context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "conferm":
        if update.message:
           user_id = update.message.from_user.id
        elif update.callback_query:
           user_id = update.callback_query.from_user.id
        name = context.user_data["name"]
        age = context.user_data["age"]
        role = context.user_data["role"]
        if role == "student":
            grade = context.user_data["grade"]
            jobtitle = None
        else :
            grade = None
            jobtitle = context.user_data["jobtitle"]

        connect = sqlite3.connect("user.db")
        cursor = connect.cursor()
        
        cursor.execute("insert or replace into users_form (userID,name,age,role,grade,jobtitle) values(?,?,?,?,?,?)",(user_id,name,age,role,grade,jobtitle))
        connect.commit()
        connect.close()

        await query.edit_message_text("you successfully finish the form")
        return ConversationHandler.END
    elif query.data =="cancel":
        await query.edit_message_text("the query is canceled")
        return ConversationHandler.END
async def cancel(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("form is canceled")
hundle_conversation = ConversationHandler(
    entry_points = [CommandHandler("form",ask_name)],
    states = {
        Name:[MessageHandler(filters.TEXT & ~filters.COMMAND,ask_age)],
        Age:[MessageHandler(filters.TEXT & ~filters.COMMAND, Role)],
        Role:[CallbackQueryHandler(hundle_Role)],
        Grade:[MessageHandler(filters.TEXT & ~filters.COMMAND,asking_grade)],
        Jobtitle:[MessageHandler(filters.TEXT & ~filters.COMMAND,asking_jobtitle)],
        Conferm:[CallbackQueryHandler(End_conversation)]


    },
    fallbacks=[CommandHandler("cancel",cancel)],
)
async def user_info(update:Update,Context:ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    try:
        connect = sqlite3.connect("user.db")
        cursor = connect.cursor()
        cursor.execute(f"select * from users_form where userID  = ? ",(user_id,))
        datas = cursor.fetchone()
        id,name,age,role,grade,jobtitle = datas
        await update.message.reply_text(f"Name={name}\n age = {age} \n role = {role}\n grade = {grade} \n jobtitle = {jobtitle}")
        connect.commit()
        connect.close()
    except Exception as e :
        await update.message.reply_text("user not found!!!\n you can register using /form ")

init_db()
app = ApplicationBuilder().token("8055387365:AAFv8dz-n4iqcU1EhjHTdbEwMX18YpjdVHo").build()

app.add_handler(hundle_conversation)
app.add_handler(CommandHandler("info",user_info))
app.run_polling()
