from mysql.connector import connect

conn_data = {
    'host': "triton.towson.edu",
    'port': 3360,
    'user': "aguill1",
    'password': "COSC*10f86",
    'collation': "utf8mb4_general_ci" # Had to add this to get it to run on my machine
}

with connect(**conn_data) as conn:
    with conn.cursor() as cursor:
        # Execute a query
        cursor.execute("select * from aguill1db.Staff")

        # Fetch all results
        rows = cursor.fetchall()
        print(f'All results: {rows}')

        for (id, fname, lname, position, sex, bdate, salary, branch) in rows:
            print(f"{position} {lname}, {fname} ({id})")