## The sqlite api for the turtle tracker
import sqlite3

# The base class of the db api
from db.api import TurtleApi

# Types
from turtletypes.turtle import Turtle

class SqliteApi(TurtleApi):
    def __init__(self, pathway):
        self.pathway = pathway
        self.conn = sqlite3.connect(pathway)
        # This will allow us to have a monoprogramming interface.
        # There's a better way to do this... but IDK
        self.cur = self.conn.cursor()

    def verify(self):
        # do something that verifies that the sqlite api is functional
        return True

    def get_turtles(self):
        sql = "SELECT TURTLE_ID, TURTLE_NAME FROM TURTLES"
        print("SQL: " + sql)
        result = self.cur.execute(sql)

        for (id, name) in result:
            yield Turtle(id, name)

    def insert_turtle(self, turtle: Turtle):
        """ inserts a turtle into the database
        """
        turtle_names = [(turtle.turtle_name,)]
        sql = "INSERT INTO TURTLES (TURTLE_NAME) VALUES(?)"
        print("SQL: " + sql)
    
        result = self.cur.execute(sql, turtle_names)

TurtleApi.register(SqliteApi)