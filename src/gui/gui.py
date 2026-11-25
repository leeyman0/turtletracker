import tkinter as tk
from db.api import TurtleApi
from tkinter import ttk
from turtletypes.sighting import Sighting
import gui.add_sighting
import gui.sightingsTAB

class GUI:
    def __init__(self, api : TurtleApi):
        self.api = api

        self.root = tk.Tk(baseName="Turtle Tracker")
        self.root.title("Turtle Tracker")
        #self.root.geometry("1640x480")
        self.root.config(bg="black")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.current_frame = None;
        
        self.show_main_app_tabs()
        
    #def show_login_screen(self):
    #    login_fram = LoginFrame
        
    def show_main_app_tabs(self):
        # The tabs list
        nb = ttk.Notebook(self.root)
        nb.pack()

        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.map(
            "TNotebook.Tab",
            background=[("selected", "#B4C3AE"), ("!selected", "#FFF9EF")],
            foreground=[("selected", "#253B32"), ("!selected", "#253B32")],
        )

        # The Submit Sightings Form Frame
        submitsightingframe = gui.add_sighting.AddSightingFrame(nb, self.api)
        nb.add(submitsightingframe, text="ADD TURTLE SIGHTING")

        # The sightings frame
        sightingsframe = gui.sightingsTAB.sightingTAB(nb, self.api)
        nb.add(sightingsframe, text="TURTLE GALLERY")

        # The turtle viewing frame 
        viewframe = tk.Frame(nb)
        viewframe.grid()
        nb.add(viewframe, text="VIEW")

        # The query frame
        queryframe = ttk.Frame(nb)
        nb.add(queryframe, text="QUERY")
        
        # a listing of database turtles. It's pretty primitive so far...
        self.turtlebox = tk.Listbox(viewframe);
        self.turtlebox.grid(column=0, row=1)

        # populate the turtlebox with turtles
        for turtle in self.api.get_turtles():
            self.add_turtle_to_view(turtle) 

    def add_turtle_to_view(self, turtle):
        self.turtlebox.insert("end", turtle)

    def run(self):
        self.root.mainloop()
        
    def on_close(self):
        self.api.close()
        self.root.destroy()