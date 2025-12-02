import sqlite3

def init():
    connect = sqlite3.connect("kenu_smart_order.db")
    cursor = connect.cursor()
    try :
        cursor.execute("""
                create table if not exists orders(
                    Order_id Integer primary key autoincrement,
                    User_id  Integer,
                    User_name Text,
                    Full_name  Text,
                    Product  Text,
                    Quantity  Integer,
                    total_price Integer,
                    address  Text,
                    status  Text,
                    timestamp  Text
               )
            """)
        cursor.execute("""create table if not exists Products(
                       product_id Integer primary key autoincrement,
                       products text,
                       price Integer
                       )""")
    except Exception as e:
        print(e)
    connect.commit()
    connect.close()
