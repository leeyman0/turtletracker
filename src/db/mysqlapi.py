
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
        with self.conn.cursor() as cursor:
            sql = (
                "SELECT TurtleID, TurtleName, Gender "
                "FROM aguill1db.Turtles"
            )
            print(sql)
            cursor.execute(sql)

            results = cursor.fetchall()
            for attrs in results:
                yield Turtle(*attrs)

    # i.e. INSERT INTO aguill1db.Turtles (Gender, TurtleName) VALUES ('M', 'Stanley');
    def insert_turtle(self, turtle):
        with self.conn.cursor() as cursor:
            sql = (
                "INSERT INTO TURTLES (Gender, TurtleName) VALUES ("
                " %s, %s)".format(turle.gender, turtle.turtle_name)
            )
            cursor.execute(sql)
            
    def insert_turtle_sighting(self, sighting):
        with self.conn.cursor() as cursor:
            sql = (
                """
                INSERT INTO Sightings (
                    Timestamp,
                    Activity,
                    OnRoadFlag,
                    Condition,
                    NumSCutes,
                    Width,
                    Height,
                    CreatedByUUID,
                    DateTimeSubmitted
                ) VALUES (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
                )
                """.format(sighting.timestamp,
                    sighting.activity,
                    sighting.onroadflag,
                    sighting.condition,
                    sighting.numscutes,
                    sighting.width,
                    sighting.height,
                    sighting.createdbyuuid,
                    sighting.datetimesubmitted)
             )
            cursor.execute(sql)
            

TurtleApi.register(MySqlApi)