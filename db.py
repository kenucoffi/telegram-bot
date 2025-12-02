import sqlite3

def init_db():
    connect = sqlite3.connect("user.db")
    cursor = connect.cursor()
    cursor.execute(""" 
                   create table if not exists users_form(
                       userID Integer primary key ,
                       name Text,
                       age  integer,
                       role Text,
                       grade double,
                       jobtitle Text
                   )
    """)
    connect.commit()
    connect.close()
