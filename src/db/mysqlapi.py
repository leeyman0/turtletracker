from db.api import TurtleApi
from turtletypes.turtle import Turtle
from turtletypes.sighting import Sighting
from mysql.connector import connect

conn_data = {
    'host': "triton.towson.edu",
    'port': 3360,
    'user': "aguill1",
    'password': "COSC*10f86",
    'database': 'aguill1db',
    'collation': "utf8mb4_general_ci" # Had to add this to get it to run on my machine
}

## This should have the same exact functions that take and produce the exact same types as sqlite
class MySqlApi(TurtleApi):
    def __init__(self):
        ## Connect the database to the user
        self.conn = connect(**conn_data)
        
    def close(self) -> None:
        self.conn.close()

    def get_turtles(self):
        with self.conn.cursor() as cursor:
            sql = (
                "SELECT TurtleID, TurtleName, Gender "
                "FROM Turtles"
            )
            # print(sql)
            cursor.execute(sql)

            results = cursor.fetchall()
            for attrs in results:
                yield Turtle(*attrs)

    # i.e. INSERT INTO aguill1db.Turtles (Gender, TurtleName) VALUES ('M', 'Stanley');
    def insert_turtle(self, turtle) -> int:
        with self.conn.cursor() as cursor:
            sql = """
                INSERT INTO TURTLES (Gender, TurtleName
                ) VALUES (
                    %s, %s
                )
            """
            values = (
                turtle.gender,
                turlte.turtle_name
            )
            
            cursor.execute(sql, values)
            self.conn.commit()
            
            return cursor.lastrowid
         
    def insert_turtle_sighting(self, sighting : Sighting) -> int:
        with self.conn.cursor() as cursor:
            sql = """
                INSERT INTO Sightings (
                    Timestamp,
                    Activity,
                    OnRoadFlag,
                    TurtleCondition,
                    NumScutes,
                    Width,
                    Height,
                    CreatedByUUID,
                    DateTimeSubmitted
                ) VALUES (
                    %s, %s, %s, %s, %s, %s, %s, %s, %s
                )
            """
            values = (
                sighting.timestamp,
                sighting.activity,
                1 if sighting.onroadflag == "On Road" else 0,
                sighting.turtlecondition,
                -1 if sighting.numscutes == "" else int(sighting.numscutes),
                -1 if sighting.width == "" else float(sighting.width),
                -1 if sighting.height == "" else float(sighting.height),
                sighting.createdbyuuid,
                sighting.datetimesubmitted
            )
             
            cursor.execute(sql, values)
            self.conn.commit()
            
            return cursor.lastrowid
            
    def insert_turtle_sighting_with_picture(self, sighting : Sighting,
        photo_data,
        mimetype,
        filename) -> int:
        try:
            with self.conn.cursor() as cursor:
                sighting_sql = """
                    INSERT INTO Sightings (
                        Timestamp,
                        Activity,
                        OnRoadFlag,
                        TurtleCondition,
                        NumScutes,
                        Width,
                        Height,
                        CreatedByUUID,
                        DateTimeSubmitted
                    ) VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s
                    )
                """
                sighting_values = (
                    sighting.timestamp,
                    sighting.activity,
                    1 if sighting.onroadflag == "On Road" else 0,
                    sighting.turtlecondition,
                    -1 if sighting.numscutes == "" else int(sighting.numscutes),
                    -1 if sighting.width == "" else float(sighting.width),
                    -1 if sighting.height == "" else float(sighting.height),
                    sighting.createdbyuuid,
                    sighting.datetimesubmitted
                )
                 
                cursor.execute(sighting_sql, sighting_values)
                
                sighting_id = cursor.lastrowid
                
                photo_sql = """
                    INSERT INTO Photos (
                        SightingID,
                        Data,
                        FileName,
                        MIME
                    ) VALUES (
                        %s, %s, %s, %s
                    )
                """
                photo_values = (
                    sighting_id,
                    photo_data,
                    filename,
                    mimetype
                )
                
                cursor.execute(photo_sql, photo_values)
                
                self.conn.commit()
                
                return sighting_id
        except Exception:
            self.conn.rollback()
            raise
            
    def authenticate_user(self, username : str) -> int:
        with self.conn.cursor() as cursor:
            sql = """
                SELECT * FROM Users
                WHERE UserName like %s
            """
            cursor.execute(sql, [username])
            results = cursor.fetchall()
            
            # We found one!
            if results != []:
                ## This is the UserID
                return results[0][0]
            
            ## Couldn't find by username? Check email.
            if results == []:
                sql = """
                    SELECT * FROM Users
                    WHERE Email like %s
                """
                cursor.execute(sql, [username])
                results = cursor.fetchall()
                
            # We found one!
            if results != []:
                ## This is the UserID
                return results[0][0]
                
            ## Couldn't find by email either? Bad User
            return -1
            
    # def get_user