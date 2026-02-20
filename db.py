import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Shraddha@23",
        database="genai_sql"
    )
    return conn