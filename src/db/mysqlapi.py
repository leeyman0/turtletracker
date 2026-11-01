
## Do something

from api import TurtleApi

## This should have the same exact functions that take and produce the exact same types as sqlite
class MySqlApi(TurtleApi):
    def __init__(self, connstring):
        self.connstring = connstring
        ## Connect the database to the user