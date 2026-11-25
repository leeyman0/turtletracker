import tkinter as tk
from tkinter import ttk, messagebox

from db.api import TurtleApi


class sightingTAB(ttk.Frame):
    def __init__(self, parent, api: TurtleApi):
        style = ttk.Style()
        style.configure("Sighting.TFrame", background="light green")
        super().__init__(parent, style="Sighting.TFrame")
        self.api = api

        tk.Label(self, text= "Different turtles to be away of."
                 ).pack()