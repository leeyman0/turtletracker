from db.mysqlapi import MySqlApi as Api

from gui.gui import GUI

if __name__ == "__main__":
    turtledb = Api()

    # Create the GUI, feed the GUI the turtledb api
    gui = GUI(turtledb)

    # Remember to call this, or else the GUI won't run
    gui.run()