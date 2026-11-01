import tkinter as tk

from db.api import TurtleApi

from tkinter import ttk

class GUI:
    def __init__(self, api : TurtleApi):
        self.api = api

        root = tk.Tk(baseName="Turtle Tracker")

        root.geometry("640x480")
    
        # The tabs list
        nb = ttk.Notebook(root)
        nb.pack()

        # The viewing frame 
        viewframe = ttk.Frame(nb)
        viewframe.grid()
        nb.add(viewframe, text="VIEW")

        # The sightings frame
        sightingsframe = ttk.Frame(nb)
        nb.add(sightingsframe, text="SIGHTINGS")
        
        # The query frame
        queryframe = ttk.Frame(nb)
        nb.add(queryframe, text="QUERY")
        
        # a listing of database turtles. It's pretty primitive so far...
        self.turtlebox = tk.Listbox(viewframe);
        self.turtlebox.grid(column=0, row=1)

        # populate the turtlebox with turtles
        for turtle in self.api.get_turtles():
            self.add_turtle_to_view(turtle) 

        self.root=root 

    def add_turtle_to_view(self, turtle):
        self.turtlebox.insert("end", turtle)

    def run(self):
        self.root.mainloop()


