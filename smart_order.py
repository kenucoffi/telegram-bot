from telegram import Update,ReplyKeyboardMarkup,KeyboardButton,ReplyKeyboardRemove ,InlineKeyboardButton ,InlineKeyboardMarkup
from telegram.ext import CommandHandler,MessageHandler,ConversationHandler,CallbackQueryHandler,ApplicationBuilder,ContextTypes,filters
from db2 import init
from geopy.geocoders import Nominatim

import sqlite3
import datetime
import os
ADMIN_ID = 1289814891

MAIN ,Order ,Quentity,Address,User_confermation,Upload_photo,Number_product,Product,Price,Product_confirm,User_name,Retrive_handler,Location=range(13)

geolocator = Nominatim(user_agent="my_order_bot")
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_Menu = ["🛒 Order"]
    admin_Menu = ["➕ Add Product", "👤 User Info"]
    Menu = []
    if update.effective_user.id == ADMIN_ID:
        Menu.append(admin_Menu)
    else:
        Menu.append(user_Menu)
    markup = ReplyKeyboardMarkup(
        Menu,
        resize_keyboard=True
    )
    await update.message.reply_text("Welcom to smart order",reply_markup=markup)
    return MAIN
async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):    
    Keyboard = []
    connect = sqlite3.connect("kenu_smart_order.db")
    cursor = connect.cursor()
    cursor.execute("select * from Products")
    products =cursor.fetchall()
    for product in products:
        food = product[1]
        button = [InlineKeyboardButton(product[1],callback_data=product[1])]
        Keyboard.append(button)
    connect.commit()
    connect.close()
    markup = InlineKeyboardMarkup(Keyboard)
    if update.message:
        await update.message.reply_text("Thank you for start Ordering Process",reply_markup=ReplyKeyboardRemove())
        await update.message.reply_text("Check out our latest menu 🍽️:",reply_markup = markup)
    else :
        await update.callback_query.message.reply_text("Check out our latest menu 🍽️:",reply_markup = markup)
    return Order

async def handle_menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    context.user_data["product"] = query.data
    product = context.user_data["product"]
    markup = ReplyKeyboardMarkup(
        [["1","2","3","4","5"],["6","7","8","9","10"]],
        resize_keyboard = True
    )
    await update.callback_query.message.reply_text(f"How many {product} would you like to order?",reply_markup=markup)
    return Quentity



async def quentity(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["quentity"] = update.message.text
    if not context.user_data["quentity"].isdigit() or int(context.user_data["quentity"]) <=0:
        await update.message.reply_text("🚫 Please enter a number greater than 0.")
        return 
    return await user_address(update,context)

async def user_address(update:Update,context:ContextTypes.DEFAULT_TYPE):
    location_keyboard = ReplyKeyboardMarkup(
        [[KeyboardButton("📍 Share Location",request_location=True)]],
        resize_keyboard=True
    )

    await update.message.reply_text("🏠 Please Tap the button belowe to locate your address\n we will keep it private",reply_markup=location_keyboard)
    return Location

async def handle_location(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_location = update.message.location
    latitude = user_location.latitude
    longitude = user_location.longitude
    context.user_data["latitude"] = latitude
    context.user_data["longitude"] = longitude
    location = geolocator.reverse(f"{latitude},{longitude}")
    if not location:
        await update.message.reply_text("address is requered")
        return await user_address(update,context)
    else :
        address = location.address
        context.user_data["address"] = address
        user_name = update.effective_user.username
        product = context.user_data["product"]
        quantity = int(context.user_data["quentity"])   
        connect = sqlite3.connect("kenu_smart_order.db")
    
        cursor = connect.cursor()
        cursor.execute("select * from Products where products = ?",(product,))
        data = cursor.fetchone()
        price = data[2]
        context.user_data["price"] = price
        total_price = price * quantity
        connect.commit()
        connect.close()
        summary = (
        f"🧾 *Your Order Is*\n\n"
        f"👤 *Name: * {user_name}\n"
        f"📦 *Product: * {product}\n"
        f"🔢 *Quantity: * {quantity}\n"
        f"💰 *Total Price: * ${total_price}\n"
        f"🏠 *Address: * {address}"
    )
        keyboard = [
            [InlineKeyboardButton("Conferm",callback_data="conferm")],
            [InlineKeyboardButton("Cancle",callback_data="cancle")]
        ]
        markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(summary,reply_markup=markup,parse_mode="Markdown")
        return User_confermation

# async def address(update:Update,context:ContextTypes.DEFAULT_TYPE):
#     address = context.user_data["address"]
 


async def handle_user_confermation(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "conferm":
        connect= sqlite3.connect("kenu_smart_order.db")
        cursor = connect.cursor()
        user_id = update.effective_user.id
        user_name = update.effective_user.username
        full_name = update.effective_user.full_name
        latitude = context.user_data["latitude"]
        longitude = context.user_data["longitude"]
        product = context.user_data["product"]
        quantity = int(context.user_data["quentity"])
        price = context.user_data["price"]
        total_price = quantity * price
        status = "pending"
        address = context.user_data["address"]
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(" insert into  orders(User_id,User_name,Full_name,Product,Quantity,total_price,status,address,timestamp ) values(?,?,?,?,?,?,?,?,?)",(user_id,user_name,full_name,product ,quantity,total_price,status,address,timestamp))
        connect.commit()
        connect.close()
        summary = (
            f"🧾 *Your Order Is*\n\n"
            f" * Telegram_id : * {user_id}"
            f"👤 *uniqe_Name: * {user_name}\n"
            f"👤 *full_name: * {full_name}\n"
            f"📦 *Product: * {product}\n"
            f"🔢 *Quantity: * {quantity}\n"
            f"💰 *Total Price: * ${total_price}\n"
            f"🏠 *Address: * {address}"
        )
        await context.bot.send_message(chat_id=ADMIN_ID,text=summary,parse_mode="Markdown")
        await context.bot.send_location(chat_id=ADMIN_ID,latitude=latitude,longitude=longitude)
        await query.edit_message_text(f"fee methods\n telebirr:0940518142 \n CBEBirr:0940518142 \n after you pay send as screen shote in 20 minit please to conferm your payment")
        return Upload_photo
    else :
        await query.edit_message_text("No worries! Let's try that again")
        return  await menu(update,context)



async def admin_confermation(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_name = update.effective_user.username
    photo =  update.message.photo[-1]
    folder = f"payment/{user_name}"
    os.makedirs(folder ,exist_ok=True)
    file_path = f"{folder}/pyment.jpg"
    file = await context.bot.get_file(photo.file_id)
    await file.download_to_drive(file_path)

    await context.bot.send_photo(chat_id=ADMIN_ID,photo=open(file_path,"rb") ,caption=f"📥 Payment screenshot from @{user_name}" )
    keyboard = [ 
        [InlineKeyboardButton('Conferm',callback_data=f"conferm_{user_id}")],
        [InlineKeyboardButton("Invalid",callback_data=f"invalid_{user_id}")],
    ]
    text = "Can you confirm if this payment is valid?"
    markup = InlineKeyboardMarkup(keyboard)
    message = (
    "✅ *Payment screenshot successfully sent!*\n"
    "📩 You will receive a confirmation message shortly."
    )
    await context.bot.send_message(chat_id=ADMIN_ID,text=text ,reply_markup=markup)
    await update.message.reply_text(message)
    


async def handle_admin_confermation(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.callback_query.message.reply_text("tank you ")
    query = update.callback_query
    await query.answer()
    user_id = int(query.data.split("_")[1])
    


    if query.data.split("_")[0] == "conferm":
        await context.bot.send_message(
            user_id,
            text="✅ Your order has been confirmed! Delivery is on the way. Thank you 🙏"
        )
        connect = sqlite3.connect("kenu_smart_order.db")
        cursor = connect.cursor()
        cursor.execute("UPDATE orders SET status = ? WHERE user_id = ?", ("Confirmed", user_id))
        connect.commit()
        connect.close()
        return ConversationHandler.END

    else:
        await context.bot.send_message(
            user_id,
            text="⚠️ Your transaction was not confirmed. Please check and resend the screenshot."
        )
        connect = sqlite3.connect("kenu_smart_order.db")
        cursor = connect.cursor()
        cursor.execute("UPDATE orders SET status = ? WHERE user_id = ?", ("invalid", user_id))
        connect.commit()
        connect.close()
        return Upload_photo
        
        
async def cancle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    # user_id = update.effective_user.id
    # connect = sqlite3.connect("smart_order.db")
    # cursor = connect.cursor()
    # cursor.execute("update  Order set User_id= ? where status = ?  ",("cancel",user_id))
    # connect.commit()
    # connect.close()
    return ConversationHandler.END



async def add_product(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != ADMIN_ID:
        await update.message.reply_text("you are not admin user you can't add products")
        return ConversationHandler.END
    await update.message.reply_text("how many product do you want to add",reply_markup=ReplyKeyboardRemove())
    context.user_data["counter"] = 1
    return Number_product


async def number_products(update:Update,context:ContextTypes.DEFAULT_TYPE):
    counter = context.user_data["counter"]
    context.user_data["number_of_products"] = int(update.message.text)
  
    try:
        await update.message.reply_text(f"Product {counter} name")
        return Product
    except Exception as s:
         await update.message.reply_text(f"Product {counter} name")
         return


async def products(update:Update,context:ContextTypes.DEFAULT_TYPE):
    counter = context.user_data["counter"]
    context.user_data[f"pro{counter}"] = update.message.text
    product = context.user_data[f"pro{counter}"]
    try:
        await update.message.reply_text(f"Enter the price of {product}")
        return Price
    except Exception as ex:
        await update.message.reply_text(f"Enter the price of {product}")
        return 


async def price(update:Update,context:ContextTypes.DEFAULT_TYPE):
    counter = context.user_data["counter"]
    print(counter)
    context.user_data[f"price{counter}"] = int(update.message.text)
    number_of_products =context.user_data["number_of_products"]
    counter += 1
    context.user_data["counter"] =counter
    if counter <= number_of_products:
        await update.message.reply_text(f"Enter product {counter} name") 
        return  Product
    else:
        summary = " Inserted Product List \n"
        for pro_number in range(1,counter):
           product = context.user_data[f"pro{pro_number}"] 
           price = int(context.user_data[f"price{pro_number}"])
           summary += f"{product} : {price} \n"
        keyboard = [
            [InlineKeyboardButton("confirm" , callback_data="confirm")],
            [InlineKeyboardButton("cancel",callback_data="cancel")]
            
        ]
        markup= InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(summary,reply_markup=markup)
        return Product_confirm
    

async def product_confirm_handle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    counter = context.user_data["counter"]
    await query.answer()
    if query.data == "confirm":
        connect = sqlite3.connect("kenu_smart_order.db")
        cursor = connect.cursor()
        for number_pro in range(1,counter):
            product = context.user_data[f"pro{number_pro}"]
            price = int(context.user_data[f"price{number_pro}"])
            cursor.execute("Insert into Products(products,price) values(?,?)",(product,price))
        connect.commit()
        connect.close()
        context.user_data["counter"] = 1
        await query.edit_message_text("product added successfuly")
        return ConversationHandler.END
    else:
        context.user_data["counter"] = 1
        return await add_product(update,context)

async def product_cancel(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text("the products are cancel Successfuly")
    else :
        await update.callback_query.message.reply_text("the products are cancel Successfuly")
    return ConversationHandler.END

async def retrive(update:Update ,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Enter the user name",reply_markup=ReplyKeyboardRemove())
    return User_name
async def retrive_chooses(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard=[
        [InlineKeyboardButton("by Username",callback_data="username")],
        [InlineKeyboardButton("order of a day",callback_data="day")],
        [InlineKeyboardButton("order of a weak",callback_data="weak")],
    ]
    markup=InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Chooses",reply_markup=markup)
    return Retrive_handler
async def handle_retrive(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "username":
        await query.edit_message_text("Enter the username")
        return User_name
    elif query.data == "day":
        return await order_of_day(update,context)
    elif query.data == "weak":
        return await order_of_weak(update,context)

async def retrive_by_username(update:Update,context:ContextTypes.DEFAULT_TYPE):
    user_name = update.message.text
    connect = sqlite3.connect("kenu_smart_order.db")
    cursor = connect.cursor()
    cursor.execute("select * from orders where User_name = ?",(user_name,))
    datas = cursor.fetchall()

    for data in datas:
        summary = f"Order_id :{data[0]} \n user_id:{data[1]} user_name : {data[2]} \n full_name :{data[3]} \n Product : {data[4]} \n Quantity : {data[5]} \n total_price : {data[6]}\n address : {data[7]} \n status : {data[8]} \n timestamp : {data[9]} "
        await update.message.reply_text(summary)
    connect.commit()
    connect.close()
    return ConversationHandler.END

async def order_of_day(update:Update,context:ContextTypes.DEFAULT_TYPE):
    confirm_counter = 0
    invalid_counter = 0

    connect = sqlite3.connect("kenu_smart_order.db")
    cursor = connect.cursor()
    cursor.execute("select * from orders where DATE(timestamp) = DATE('now')")
    datas = cursor.fetchall()
    for data in datas:
        summary = f"Order_id :{data[0]} \n user_id:{data[1]} user_name : {data[2]} \n full_name :{data[3]} \n Product : {data[4]} \n Quantity : {data[5]} \n total_price : {data[6]}\n address : {data[7]} \n status : {data[8]} \n timestamp : {data[9]} "
        await update.callback_query.message.reply_text(summary)
        if data[5] == "confirm":
            confirm_counter +=1
            await update.callback_query.message.reply_message(f"confirmed orders \n {summary} ")
        if data[5] == "invalide":
            invalid_counter +=1
            await update.callback_query.message.reply_message(f"confirmed orders \n {summary} ")
        await update.callback_query.message.reply_text(f"confrimed orders {confirm_counter}\n unconfirmed orders {invalid_counter}")
    connect.commit()
    connect.close()
    return ConversationHandler.END
async def order_of_weak(update:Update,context:ContextTypes.DEFAULT_TYPE):
    confirm_counter = 0
    invalid_counter = 0
    connect = sqlite3.connect("kenu_smart_order.db")
    cursor = connect.cursor()
    cursor.execute("select * from orders where DATE(timestamp) >= DATE('now','-7 days')")
    datas = cursor.fetchall()
    for data in datas:
        summary = f"Order_id :{data[0]} \n user_id:{data[1]} user_name : {data[2]} \n full_name :{data[3]} \n Product : {data[4]} \n Quantity : {data[5]} \n total_price : {data[6]}\n address : {data[7]} \n status : {data[8]} \n timestamp : {data[9]} "
        await update.callback_query.message.reply_text(summary)
        if data[5] == "Confirmed":
            confirm_counter +=1
            
        if data[5] == "invalide":
            invalid_counter +=1
            
    await update.callback_query.message.reply_text(f"confrimed orders {confirm_counter}\n unconfirmed orders {invalid_counter}")
    connect.commit()
    connect.close()
    return ConversationHandler.END



async def retrive_cancle(update:Update,context:ContextTypes.DEFAULT_TYPE):
    # user_id = update.effective_user.id
    # connect = sqlite3.connect("smart_order.db")
    # cursor = connect.cursor()
    # cursor.execute("update  Order set User_id= ? where status = ?  ",("cancel",user_id))
    # connect.commit()
    # connect.close()
    await update.message.reply_text("canceled Successefuly")
    return ConversationHandler.END

all_conversation_handler = ConversationHandler(
    entry_points=[CommandHandler("start",start)],
    states = {
        MAIN : [
            MessageHandler(filters.Regex("^🛒 Order$"),menu),
            MessageHandler(filters.Regex("^➕ Add Product$"),add_product),
            MessageHandler(filters.Regex("^👤 User Info$"),retrive_chooses),
        ],
        Retrive_handler:[CallbackQueryHandler(handle_retrive)],
        User_name :[MessageHandler(filters.TEXT & ~filters.COMMAND,retrive_by_username)],
        Number_product:[MessageHandler(filters.TEXT & ~filters.COMMAND,number_products)],
        Product: [MessageHandler(filters.TEXT & ~filters.COMMAND,products)],
        Price: [MessageHandler(filters.TEXT & ~filters.COMMAND,price)],
        Product_confirm:[CallbackQueryHandler(product_confirm_handle)],
        Order :[CallbackQueryHandler(handle_menu)],
        Quentity:[MessageHandler(filters.TEXT ,quentity)],
        Location:[MessageHandler(filters.LOCATION,handle_location)],
        User_confermation:[CallbackQueryHandler(handle_user_confermation)],
        Upload_photo:[MessageHandler(filters.PHOTO,admin_confermation)],
    },
    fallbacks = [CommandHandler("cancle",cancle)]
)


init()
app = ApplicationBuilder().token("7810941425:AAGclw2jBnT1SPDPbqLUzXytu-LXBhwyKl8").build()

app.add_handler(CallbackQueryHandler(handle_admin_confermation, pattern="^(conferm|invalid)_"))
app.add_handler(all_conversation_handler)
app.run_polling()

