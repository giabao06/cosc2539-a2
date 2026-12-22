import sqlite3
from dotenv import load_dotenv
import os

if (__name__ == "__main__"):
    load_dotenv()
    con = sqlite3.connect(os.getenv("DATABASE_FILE", "demodb.db"))
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            prod_name varchar(255),
            prod_price int
        )
        """)
    products = (
        { "name": "Milk", "price": 2 },
        { "name": "Honey", "price": 3 },
        { "name": "Cake", "price": 10 },
        { "name": "Unreleased Product", "price": 727 }
    )
    cur.executemany("INSERT INTO products(prod_name, prod_price) values(:name, :price)", products)
    con.commit()
