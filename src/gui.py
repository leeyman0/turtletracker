import tkinter as tk
from tkinter import ttk


class GUI:
    def __init__(self):
        root = tk.Tk()

        root.geometry("640x480")
    
        nb = ttk.Notebook(root, padding=10)
        nb.pack()

        # The viewing frame 
        viewframe = ttk.Frame(nb)
        viewframe.grid()
        nb.add(viewframe, text="VIEW")

        # The query frame
        queryframe = ttk.Frame(nb)
        nb.add(queryframe, text="QUERY")
        
        # a listing of database turtles. It's pretty primitive so far...
        self.turtlebox = tk.Listbox(viewframe);
        self.turtlebox.grid(column=0, row=1)

        self.root=root 

    def add_turtle_to_view(self, turtle):
        self.turtlebox.insert("end", turtle)


