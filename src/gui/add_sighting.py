import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import Calendar
from datetime import datetime
from db.api import TurtleApi
from turtletypes.sighting import Sighting

class AddSightingFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi):
        style = ttk.Style()
        style.configure("Sighting.TFrame", background="darkgreen")

        super().__init__(parent, style="Sighting.TFrame")

        self.api = api
        tk.Label(self,
            text = "What was the turtle doing?"
        ).grid()
        
        # Dropdown options  
        activitiesdropdownvalues = ["Choose One", "Walking", "Sleeping", "Eating"]  

        # Selected option variable  
        self.selectedactivitiesopt = tk.StringVar(value="Choose One")  

        # Dropdown menu  
        activitydropdown = ttk.Combobox(
            self,
            textvariable=self.selectedactivitiesopt,
            values=activitiesdropdownvalues,
            state="readonly"
        )
        activitydropdown.grid()
        
        tk.Label(self,
            text = "What day did you sight the turtle?"
        ).grid()
        
        self.scalendar = Calendar(
            self,
            selectmode = 'day',
            year = datetime.now().year,
            month = datetime.now().month,
            day = datetime.now().day
        )
        
        self.scalendar.grid(pady = 20)
        
        tk.Label(self,
            text = "Whas the turtle on or off the road?"
        ).grid()
        
        # Dropdown options  
        onroaddropdownvalues = ["Choose One", "On Road", "Off Road"]  

        # Selected option variable  
        self.selectedonroadopt = tk.StringVar(value="Choose One")  

        # Dropdown menu  
        onroaddropdown = ttk.Combobox(
            self,
            textvariable=self.selectedonroadopt,
            values=onroaddropdownvalues,
            state="readonly"
        )
        
        onroaddropdown.grid()
        
        tk.Label(self,
            text = "Please describe the condition of the turtle?"
        ).grid()
        
        self.turtleconditiontextbox = tk.Text(
            self,
            height=4
        )
        
        self.turtleconditiontextbox.grid()
        
        tk.Label(self,
            text = "Number of scutes?"
        ).grid()
        
        self.numscutestextbox = ttk.Entry(self)
        
        self.numscutestextbox.grid()
        
        tk.Label(self,
            text = "Turtle height?"
        ).grid()
        
        self.heighttextbox = ttk.Entry(self)
        
        self.heighttextbox.grid()
        
        tk.Label(self,
            text = "Turtle width?"
        ).grid()
        
        self.widthtextbox = ttk.Entry(self)
        
        self.widthtextbox.grid()
        
        tk.Label(self,
            text = "What is your name?"
        ).grid()
        
        self.createdbyuuidtextbox = ttk.Entry(self)
        
        self.createdbyuuidtextbox.grid()
        
        button = tk.Button(
            self,
            text="Submit Sighting",
            bg="lightblue",
            fg="black",
            font=("Arial", 12),
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.add_turtle_sighting_button_clicked
        )
        
        button.grid()
        
    def add_turtle_sighting_button_clicked(self):
        newsighting = Sighting(
            activity=self.selectedactivitiesopt.get(),
            onroadflag=self.selectedonroadopt.get(),
            # "1.0" means line 1 character 0, to the end
            turtlecondition=self.turtleconditiontextbox.get("1.0", tk.END),
            numscutes=self.numscutestextbox.get(),
            width=self.widthtextbox.get(),
            height=self.heighttextbox.get(),
            createdbyuuid=self.createdbyuuidtextbox.get(),
            timestamp=self.scalendar.selection_get()
        )
        
        # messagebox.showinfo("Sighting Info", newsighting)
        
        self.api.insert_turtle_sighting(sighting=newsighting)
        
        
        
        #try:
        #    self.api.insert_turtle_sighting(sighting=newsighting)
        #    messagebox.showinfo("Success!")
        #except Exception as err:
        #    messagebox.showinfo("Fail!", str(type(err).__name__) + "\n" + str(err))