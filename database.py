import sqlite3

conn = sqlite3.connect("logs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS traffic(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    upload REAL,
    download REAL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")