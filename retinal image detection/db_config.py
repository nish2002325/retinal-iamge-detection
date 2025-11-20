import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # replace with your MySQL username
        password="nish@2002",       # replace with your MySQL password
        database="retina_db",
        buffered=True      # important to avoid "Unread result found" error
    )
