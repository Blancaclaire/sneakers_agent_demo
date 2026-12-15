import sqlite3

conexion = sqlite3.connect("sneakers.shop.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sneakers (
    sneaker_id TEXT PRIMARY KEY,
    sneaker_name TEXT NOT NULL,
    price_usd REAL NOT NULL,
    size INTEGER NOT NULL
)
""")

cursor.executemany(
    "INSERT OR REPLACE INTO sneakers VALUES (?, ?, ?, ?)",
    [
        ("AD-101", "Adidas Stan Smith", 100, 38),
        ("AD-102", "Adidas Ultraboost", 120, 42),
        ("AD-103", "Adidas Superstar", 130, 36),
    ],
)

conexion.commit()
conexion.close()
print("Base de datos sneakers.shop.db creada con datos de ejemplo")