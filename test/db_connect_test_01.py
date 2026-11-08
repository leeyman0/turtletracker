# https://pypi.org/project/mysql-connector-python/

import mysql.connector

# Connect to server
cnx = mysql.connector.connect(
    host="triton.towson.edu",
    port=3360,
    user="aguill1",
    password="COSC*10f86")

# Get a cursor
cur = cnx.cursor()

# Execute a query
cur.execute("select * from aguill1db.Staff")

# Fetch one result
row = cur.fetchone()
print("Current date is: {0}".format(row[0]))

for column in row:
    print("Value {0}".format(row[0]))

# Close connection
cnx.close()

def GetTurtleByID():
    asdfjsdfjsdf

def GetTurtleByName():
    
