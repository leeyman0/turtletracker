
## Do something

from db.api import TurtleApi

from turtletypes.turtle import Turtle

from mysql.connector import connect

conn_data = {
    'host': "triton.towson.edu",
    'port': 3360,
    'user': "aguill1",
    'password': "COSC*10f86",
    'collation': "utf8mb4_general_ci" # Had to add this to get it to run on my machine
}

## This should have the same exact functions that take and produce the exact same types as sqlite
class MySqlApi(TurtleApi):
    def __init__(self):
        ## Connect the database to the user
        self.conn = connect(**conn_data)

    def get_turtles(self):
        with self.conn.cursor() as cur:
            sql = (
                "SELECT TurtleID, TurtleName, Gender "
                "FROM aguill1db.Turtles"
            )
            print(sql)
            cur.execute(sql)

            results = cur.fetchall()
            for attrs in results:
                yield Turtle(*attrs)

    def insert_turtle(self, turtle):
        pass # for now it can be left. But it must be implemented.

TurtleApi.register(MySqlApi)