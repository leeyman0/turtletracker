from getpass import getpass

import mysql.connector

conn = mysql.connector.connect(
    host="triton.towson.edu",
    port=3360,
    user=input("MySQL username: "),
    password=getpass("MySQL password: "),
    database=input("MySQL schema name: "),
)
print("Connected to Towson MySQL!")
conn.close()
