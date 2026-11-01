from db.sqliteapi import SqliteApi as Api

from gui import GUI

if __name__ == "__main__":
    # It uses sqlite database so far. TODO: Implement a selection?
    turtledb = Api("test/test.db")

    # Create the GUI, feed the GUI the turtledb api
    gui = GUI(turtledb)

    # Remember to call this, or else the GUI won't run
    gui.run()