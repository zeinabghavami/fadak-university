import sqlite3

conn = sqlite3.connect("projee.db")
cursor = conn.cursor()

# حذف جدول‌های قدیمی (اگه می‌خوای از نو بسازی)
cursor.execute("DROP TABLE IF EXISTS reservation")
cursor.execute("DROP TABLE IF EXISTS price")
cursor.execute("DROP TABLE IF EXISTS transport")
cursor.execute("DROP TABLE IF EXISTS city")

# ساختن جدول‌ها
cursor.execute("""
CREATE TABLE transport (
    transport_id INTEGER PRIMARY KEY,
    type TEXT UNIQUE
)
""")

cursor.execute("""
CREATE TABLE city (
    city_id INTEGER PRIMARY KEY,
    city_name TEXT UNIQUE
)
""")

cursor.execute("""
CREATE TABLE price (
    price_id INTEGER PRIMARY KEY,
    transport_id INTEGER,
    source_id INTEGER,
    destination_id INTEGER,
    price INTEGER,
    FOREIGN KEY(transport_id) REFERENCES transport(transport_id),
    FOREIGN KEY(source_id) REFERENCES city(city_id),
    FOREIGN KEY(destination_id) REFERENCES city(city_id),
    UNIQUE(transport_id, source_id, destination_id)
)
""")

cursor.execute("""
CREATE TABLE reservation (
    reservation_id INTEGER PRIMARY KEY,
    transport_id INTEGER,
    source_id INTEGER,
    destination_id INTEGER,
    travel_date TEXT,
    passengers INTEGER,
    total_price INTEGER,
    FOREIGN KEY(transport_id) REFERENCES transport(transport_id),
    FOREIGN KEY(source_id) REFERENCES city(city_id),
    FOREIGN KEY(destination_id) REFERENCES city(city_id)
)
""")

# افزودن داده‌های اولیه
transport_types = ['اتوبوس', 'قطار', 'هواپیما', 'کشتی']
for t in transport_types:
    cursor.execute("INSERT OR IGNORE INTO transport (type) VALUES (?)", (t,))

cities = ['تهران', 'مشهد', 'اصفهان', 'شیراز', 'تبریز', 'کرج', 'اهواز']
for c in cities:
    cursor.execute("INSERT OR IGNORE INTO city (city_name) VALUES (?)", (c,))

# افزودن چند قیمت نمونه
cursor.execute("""
INSERT OR IGNORE INTO price (transport_id, source_id, destination_id, price)
VALUES 
    ((SELECT transport_id FROM transport WHERE type='اتوبوس'), 
     (SELECT city_id FROM city WHERE city_name='تهران'),
     (SELECT city_id FROM city WHERE city_name='مشهد'), 250000),
    ((SELECT transport_id FROM transport WHERE type='قطار'), 
     (SELECT city_id FROM city WHERE city_name='تهران'),
     (SELECT city_id FROM city WHERE city_name='مشهد'), 350000),
    ((SELECT transport_id FROM transport WHERE type='هواپیما'), 
     (SELECT city_id FROM city WHERE city_name='تهران'),
     (SELECT city_id FROM city WHERE city_name='مشهد'), 1200000)
""")

conn.commit()
conn.close()

print("✅ دیتابیس با موفقیت ساخته شد!")