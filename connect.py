# connect.py
import mysql.connector as sql

df = sql.connect(
    host="127.0.0.1",
    user="root",
    password="12345",
    use_pure=True
)

cr = df.cursor()
cr.execute("USE sql_store")
cr.execute("SELECT * FROM customers")
for row in cr:
    print(row)

cr.close()
df.close()
