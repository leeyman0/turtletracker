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
                
    def get_turtles_for_sighting_association(self):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT TurtleID, TurtleName
                FROM Turtles
                ORDER BY TurtleID;
            """
            cursor.execute(sql)

            results = cursor.fetchall()
            
            return [
                Turtle(
                    id=row["TurtleID"],
                    name=row["TurtleName"]
                )
                for row in results
            ]

    # i.e. INSERT INTO aguill1db.Turtles (Gender, TurtleName) VALUES ('M', 'Stanley');
    def insert_turtle(self, turtle) -> int:
        with self.conn.cursor() as cursor:
            sql = """
                INSERT INTO TURTLES (Gender, TurtleName
                ) VALUES (
                    %s, %s
                );
            """
            values = (
                turtle.gender,
                turtle.turtle_name
            )
            
            cursor.execute(sql, values)
            self.conn.commit()
            
            return cursor.lastrowid
         
    
    def insert_turtle_sighting(
        self,
        sighting: Sighting,
        latitude,
        longitude
    ) -> int:
        try:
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
                    );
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
                sighting_id = cursor.lastrowid

                location_sql = """
                    INSERT INTO PointLocations (
                        LongitudeLatitude,
                        SightingID
                    ) VALUES (POINT(%s, %s), %s);
                """

                cursor.execute(location_sql, (
                    longitude,
                    latitude,
                    sighting_id
                ))

                self.conn.commit()
                return sighting_id

        except Exception:
            self.conn.rollback()
            raise

            
    def insert_turtle_sighting_with_picture(
        self,
        sighting : Sighting,
        photo_data,
        mimetype,
        filename,
        latitude,
        longitude) -> int:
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
                    );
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

                location_sql = """
                    INSERT INTO PointLocations (
                        LongitudeLatitude,
                        SightingID )
                        VALUES (POINT(%s, %s), %s);
                """

                cursor.execute(location_sql, (
                    longitude,
                    latitude,
                    sighting_id
                ) )
                
                photo_sql = """
                    INSERT INTO Photos (
                        SightingID,
                        Data,
                        FileName,
                        MIME
                    ) VALUES (
                        %s, %s, %s, %s
                    );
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
    
    def create_turtle_from_sighting(self, turtle: Turtle, sighting_id: int):
        try:
            with self.conn.cursor() as cursor:
                # Create the new turtle
                sql = """
                    INSERT INTO Turtles (TurtleName, Gender)
                    VALUES (%s, %s);
                """
                cursor.execute(sql, [turtle.turtle_name, turtle.gender])

                # Retrieve the newly generated TurtleID
                new_turtle_id = cursor.lastrowid

                # Associate the sighting with the new turtle
                sql = """
                    UPDATE Sightings
                    SET TurtleID = %s
                    WHERE SightingID = %s;
                """
                cursor.execute(sql, [new_turtle_id, sighting_id])

                if cursor.rowcount != 1:
                    raise ValueError(
                        f"Could not find sighting with ID {sighting_id}."
                    )
                    
                # Associate with the turtle any pictures associated with the sighting.
                sql = """
                    UPDATE Photos
                    Set TID = %s
                    WHERE SightingID = %s;
                """
                cursor.execute(sql, [new_turtle_id, sighting_id])

                self.conn.commit()

                return new_turtle_id

        except Exception:
            self.conn.rollback()
            raise
    
    # This isn't currently being used anywhere but I leave it here for testing.
    def get_all_unassociated_sightings(self):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT *
                FROM Sightings
                WHERE TurtleId is NULL
                ORDER BY DateTimeSubmitted;
            """
            cursor.execute(sql)

            results = cursor.fetchall()
            
            return [
                Sighting(
                    activity=row["Activity"],
                    onroadflag=row["OnRoadFlag"],
                    turtlecondition=row["TurtleCondition"],
                    numscutes=row["NumScutes"],
                    width=row["Width"],
                    height=row["Height"],
                    createdbyuuid=row["CreatedByUUID"],
                    datetimesubmitted=row["DateTimeSubmitted"],
                    sighting_id=row["SightingID"],
                    timestamp=row["Timestamp"]
                )
                for row in results
            ]
            
    
    def get_all_unassociated_sightings_with_username(self):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT
                    s.*,
                    u.UserName,
                    ST_Y(p.LongitudeLatitude) AS Latitude,
                    ST_X(p.LongitudeLatitude) AS Longitude
                FROM Sightings s
                LEFT JOIN Users u
                    ON u.UserId = s.CreatedByUUID
                LEFT JOIN PointLocations p
                    ON p.SightingID = s.SightingID
                WHERE s.TurtleId IS NULL
                ORDER BY s.DateTimeSubmitted;
            """

            cursor.execute(sql)
            results = cursor.fetchall()

            return [
                Sighting(
                    activity=row["Activity"],
                    onroadflag=row["OnRoadFlag"],
                    turtlecondition=row["TurtleCondition"],
                    numscutes=row["NumScutes"],
                    width=row["Width"],
                    height=row["Height"],
                    createdbyusername=row["UserName"],
                    createdbyuuid=row["CreatedByUUID"],
                    datetimesubmitted=row["DateTimeSubmitted"],
                    sighting_id=row["SightingID"],
                    timestamp=row["Timestamp"],
                    latitude=row["Latitude"],
                    longitude=row["Longitude"]
                )
                for row in results
            ]

    def associate_sighting_with_turtle(self, sighting_id: int, turtle_id: int):
        try:
            with self.conn.cursor() as cursor:
                sql = """
                    UPDATE Sightings
                    SET TurtleID = %s
                    WHERE SightingID = %s;
                """
                cursor.execute(sql, [turtle_id, sighting_id])
                
                # Associate with the turtle any pictures associated with the sighting.
                sql = """
                    UPDATE Photos
                    Set TID = %s
                    WHERE SightingID = %s
                """
                cursor.execute(sql, [turtle_id, sighting_id])
                
                self.conn.commit()
            
        except Exception:
            self.conn.rollback()
            raise
            
    def authenticate_user(self, username : str) -> int:
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT * FROM Users
                WHERE UserName like %s
                OR Email like %s;
            """
            cursor.execute(sql, [username, username])
            results = cursor.fetchall()
            
            # We found one!
            if len(results) == 1:
                ## This is the UserID
                return results[0]["UserID"]
                
            # We found no users or more than one. Either way, error condition
            # (which you'll see below we're just accepting and calling an
            # Anonymous user)
            return -1
            
    # This isn't currently being used anywhere but I leave it here for testing.
    def get_username_by_id(self, uuid : int) -> str:
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT UserName
                FROM Users
                WHERE UserID = %s
            """
            cursor.execute(sql, [uuid])
            results = cursor.fetchall()
            
            # We found one!
            if len(results) == 1:
                return results[0]["UserName"]
                
            # We found now users or more than one. Either way, error condition
            return "Anonymous"
            
    def get_sighting_photos(self, sighting_id: int):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT Data, Filename, MIME
                FROM Photos
                WHERE SightingID = %s;
            """

            cursor.execute(sql, (sighting_id,))
            return cursor.fetchall()
            
    def get_turtle_photo(self, turtle_id : int):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT Data, FileName, MIME
                FROM Photos
                WHERE TID = %s
                    AND Data IS NOT NULL
                ORDER BY UploadedTimestamp DESC, PhotoID DESC
                LIMIT 1;
        """
        
            cursor.execute(sql, [turtle_id])
            return cursor.fetchone()
            
    def get_turtle_sightings(self, turtle_id: int):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT
                    s.SightingID,
                    s.Timestamp,
                    s.Activity,
                    s.OnRoadFlag,
                    s.TurtleCondition,
                    s.NumScutes,
                    s.Width,
                    s.Height,
                    ST_Y(pl.LongitudeLatitude) AS Latitude,
                    ST_X(pl.LongitudeLatitude) AS Longitude
                FROM Sightings AS s
                LEFT JOIN PointLocations AS pl
                    ON pl.SightingID = s.SightingID
                WHERE s.TurtleID = %s
                ORDER BY s.Timestamp DESC, s.SightingID DESC;
            """
            cursor.execute(sql, (turtle_id,))
            return cursor.fetchall()

    def get_turtle_photos(self, turtle_id: int):
        with self.conn.cursor(dictionary=True) as cursor:
            sql = """
                SELECT
                    p.PhotoID,
                    p.Data,
                    p.FileName,
                    p.MIME,
                    s.SightingID,
                    s.Timestamp
                FROM Photos AS p
                INNER JOIN Sightings AS s
                    ON s.SightingID = p.SightingID
                WHERE s.TurtleID = %s
                    AND p.Data IS NOT NULL
                ORDER BY s.Timestamp DESC, p.PhotoID DESC;
            """
            cursor.execute(sql, (turtle_id,))
            return cursor.fetchall()