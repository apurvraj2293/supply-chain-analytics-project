import sqlite3
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

conn = sqlite3.connect("supply_chain.db")
cur = conn.cursor()

# DROP OLD TABLES
cur.executescript("""

DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS order_items;

""")

# CREATE TABLES
cur.executescript("""

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT,
    segment TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    cost_price REAL,
    selling_price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    status TEXT
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER
);

""")

# CITIES
cities = [
    "Mumbai","Delhi","Pune","Ahmedabad",
    "Bangalore","Chennai","Hyderabad"
]

# CATEGORIES
categories = [
    "Electronics",
    "Furniture",
    "Clothing",
    "Groceries"
]

# INSERT CUSTOMERS
for i in range(1, 1001):
    cur.execute("""
    INSERT INTO customers VALUES (?,?,?,?)
    """, (
        i,
        fake.name(),
        random.choice(cities),
        random.choice(["Premium", "Regular"])
    ))

# INSERT PRODUCTS
for i in range(1, 201):

    category = random.choice(categories)

    cost = random.randint(100, 5000)

    sell = cost + random.randint(50, 3000)

    cur.execute("""
    INSERT INTO products VALUES (?,?,?,?,?)
    """, (
        i,
        fake.word().capitalize(),
        category,
        cost,
        sell
    ))

# INSERT ORDERS
start_date = datetime(2024,1,1)

for i in range(1, 5001):

    order_date = start_date + timedelta(
        days=random.randint(0,365)
    )

    cur.execute("""
    INSERT INTO orders VALUES (?,?,?,?)
    """, (
        i,
        random.randint(1,1000),
        order_date.strftime("%Y-%m-%d"),
        random.choice([
            "Delivered",
            "Shipped",
            "Cancelled"
        ])
    ))

# INSERT ORDER ITEMS
for i in range(1, 10001):

    cur.execute("""
    INSERT INTO order_items VALUES (?,?,?,?)
    """, (
        i,
        random.randint(1,5000),
        random.randint(1,200),
        random.randint(1,10)
    ))

conn.commit()

print("DATABASE CREATED SUCCESSFULLY")

conn.close()