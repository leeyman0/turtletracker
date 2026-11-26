import tkinter as tk
from db.api import TurtleApi
from tkinter import ttk, messagebox
from turtletypes.sighting import Sighting
import gui.add_sighting
import gui.login
import gui.sighting_review
import gui.sightingsTAB

class GUI:
    def __init__(self, api : TurtleApi):
        self.api = api

        self.root = tk.Tk(baseName="Turtle Tracker")
        self.root.title("Turtle Tracker")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.current_frame = None;

        self.show_login_screen()
        
    def show_frame(self, frame):
        if self.current_frame != None:
            self.current_frame.destroy()
            
        self.current_frame = frame
        self.current_frame.pack(fill="both", expand=True)
        
    def show_login_screen(self):
        # It's WidthxHeight
        self.root.geometry("240x100")
        loginframe = gui.login.LoginFrame(self.root, self.api, self.on_login)
        
        self.show_frame(loginframe)
        
    def on_login(self, user_id):
        self.user_id = user_id
        
        if user_id > 0:
            if self.current_frame != None:
                self.current_frame.destroy()
            self.show_main_app_tabs()
        else:
            messagebox.showerror("Login Failed", "Login Failed")
            
        
        
    def show_main_app_tabs(self):
        # It's WidthxHeight
        self.root.geometry("1600x800")
        
        # The tabs list
        nb = ttk.Notebook(self.root)
        nb.pack(fill="both", expand=True)

        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.map(
            "TNotebook.Tab",
            background=[("selected", "#B4C3AE"), ("!selected", "#FFF9EF")],
            foreground=[("selected", "#253B32"), ("!selected", "#253B32")],
        )

        # The Submit Sightings Form Frame
        submitsightingframe = gui.add_sighting.AddSightingFrame(nb, self.api, self.user_id)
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
        
        # The Submit Sightings Form Frame
        submitsightingframe = gui.add_sighting.AddSightingFrame(nb, self.api, self.user_id)
        nb.add(submitsightingframe, text="Add Turtle Sighting")
        
        # The Sighting Review Frame
        associateunknownsightingsframe = gui.sighting_review.SightingReviewFrame(nb, self.api)
        nb.add(associateunknownsightingsframe, text="Sightings Review")
        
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