import sqlite3
import csv

conn = sqlite3.connect("logs.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM traffic")
rows = cursor.fetchall()

with open("traffic_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["ID", "Upload", "Download"])

    for row in rows:
        writer.writerow(row)

conn.close()

print("CSV Report Generated Successfully!")