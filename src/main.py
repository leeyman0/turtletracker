import tkinter as tk
from tkinter import ttk

from db.sqliteapi import SqliteApi as Api

from gui import GUI

if __name__ == "__main__":
    gui = GUI()
    
    # It uses sqlite database so far. TODO: Implement a selection?
    turtledb = Api("test/test.db")

    for turtle in turtledb.get_turtles():
        gui.add_turtle_to_view(turtle)

    # Remember to call this, or else the GUI won't run
    gui.root.mainloop()