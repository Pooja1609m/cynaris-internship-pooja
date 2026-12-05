
import sqlite3

connection = sqlite3.connect("week6_day1/sales.db")
cursor = connection.cursor()

cursor.execute("SELECT name FROM sqlite_master")
print("Database objects:", cursor.fetchall())

cursor.execute("SELECT COUNT(*) FROM sales")
print("Total sales records:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM sales LIMIT 3")
print("Sample records:")
for row in cursor.fetchall():
    print(row)

connection.close()
