from flask import Flask,render_template
import mysql.connector

app=Flask(__name__)

DB_CONFIG = {
    "host":"localhost",
    "user":"root",
    "password":"root",
    "database":"VIEW"
}
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/user/add')
def add_user():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO USERS (name,email) VALUES (%s,%s)"
    values = ("Joel","joel@example.com")

    cursor.execute(sql,values)
    conn.commit()

    cursor.close()
    conn.close()

    return "User Added Successfully"

@app.route('/user/get')
def get_user():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * from users")
    USERS= cursor.fetchall()

    cursor.close()
    conn.close()

    return str(USERS)

app.run(debug=True)




