import sqlite3

conn = sqlite3.connect("perfume.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    image TEXT
)
""")

conn.commit()

print("Database Created Successfully!")

cursor.execute("""
INSERT INTO products (name, price, image)
VALUES (?, ?, ?)
""", (
    "Oud Royal",
    999,
    "https://images.unsplash.com/photo-1541643600914-78b084683601?w=500"
))

cursor.execute("""
INSERT INTO products (name, price, image)
VALUES (?, ?, ?)
""", (
    "Blue Ocean",
    799,
    "https://images.unsplash.com/photo-1594035910387-fea47794261f?w=500"
))

cursor.execute("""
INSERT INTO products (name, price, image)
VALUES (?, ?, ?)
""", (
    "Luxury Musk",
    1199,
    "https://images.unsplash.com/photo-1523293182086-7651a899d37f?w=500"
))

conn.commit()

print("Products Added Successfully!")