# https://pypi.org/project/mysql-connector-python/

import mysql.connector

conn_data = {
    'host': "triton.towson.edu",
    'port': 3360,
    'user': "aguill1",
    'password': "COSC*10f86",
    'collation': "utf8mb4_general_ci" # Had to add this to get it to run on my machine
}

# Connect to server
with mysql.connector.connect(**conn_data) as cnx:
    # Get a cursor
    cur = cnx.cursor()

    # Execute a query
    cur.execute("select * from aguill1db.Staff")

    # Fetch one result
    row = cur.fetchone()
    print("Current date is: {0}".format(row[0]))

    for column in row:
        print("Value {0}".format(row[0]))