
import mysql.connector
from mysql.connector import Error


def create_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_NEW_PASSWORD",
            database="student_analytics"
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("Database Connection Error:", e)

    return None
