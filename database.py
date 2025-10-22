import mysql.connector, os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    try:
        mydb = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            passwd=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        return mydb
    except mysql.connector.Error as err:
        print(err)
