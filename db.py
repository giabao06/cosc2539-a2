from dotenv import load_dotenv
import sqlite3
import os
def get_connection():
    load_dotenv()
    return sqlite3.connect(os.getenv("DATABASE_FILE", "demodb.db"))
