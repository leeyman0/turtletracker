import tkinter as tk
from tkinter import ttk
from db.api import TurtleApi

class LoginFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi, on_login):
        super().__init__(parent)
        
        self.api = api
        self.on_login = on_login
        
        ttk.Label(self, text="Username").grid(row=0, column=0)
        self.username_entry = ttk.Entry(self)
        self.username_entry.grid(row=0, column=1)
        
        self.username_entry.focus_set()
        ## Make the enter button do what the Login button does
        self.bind_all("<Return>", lambda event: self.login())

        ttk.Button(
            self,
            text="Login",
            command=self.login
        ).grid(row=1, column=0, columnspan=2)
        
    def login(self):
        username = self.username_entry.get()
        
        user_id = self.api.authenticate_user(username)
        self.on_login(user_id)