import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import Calendar
from datetime import datetime
from db.api import TurtleApi
from turtletypes.sighting import Sighting
import os
import mimetypes
import traceback

class AddSightingFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi, userid : int):
        super().__init__(parent)
        
        self.api = api
        self.userid = userid
        self.parent = parent
        
        tk.Label(self, fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C",
            text = "What was the turtle doing?"
        ).grid(sticky = "w")
        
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
        activitydropdown.grid(sticky="w")
        
        tk.Label(self,fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C" ,
            text = "What day did you sight the turtle?"
        ).grid(sticky="w")
        
        self.scalendar = Calendar(
            self,
            selectmode = 'day',
            year = datetime.now().year,
            month = datetime.now().month,
            day = datetime.now().day
        )
        
        self.scalendar.grid(sticky="w")

        tk.Label(self, fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C",
            text = "Was the turtle on or off the road?"
        ).grid(sticky="w")
        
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
        
        onroaddropdown.grid(sticky="w")
        
        tk.Label(self, fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C",  text = "Please describe the condition of the turtle?") .grid(sticky="w")

        self.turtleconditiontextbox = tk.Text(self, height=4, bg="#FFF9EF", relief = "flat", highlightthickness=2, highlightbackground="#A6B5A1", highlightcolor= "#315C48", pady=6, padx=4
        )
        self.turtleconditiontextbox.grid(sticky="w")


        tk.Label(self, fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C",
            text = "Number of scutes?"
        ).grid(sticky="w")
        
        self.numscutestextbox = tk.Entry(self, bg="#FFF9EF", relief = "flat", highlightthickness=2, highlightbackground="#A6B5A1")
        
        self.numscutestextbox.grid(sticky="w")
        
        tk.Label(
            self,
            fg="#275C0A",
            font=("Segoe UI", 13, "bold"),
            bg = "#8CDE8C",
            text = "Turtle height?"
        ).grid(sticky="w")
        
        self.heighttextbox = tk.Entry(
            self,
            bg="#FFF9EF",
            relief = "flat",
            highlightthickness=2,
            highlightbackground="#A6B5A1"
        )
        
        self.heighttextbox.grid(sticky="w")
        
        tk.Label(
            self,
            fg="#275C0A",
            font=("Segoe UI", 13, "bold"),
            bg = "#8CDE8C",
            text = "Turtle width?"
        ).grid(sticky="w")
        
        self.widthtextbox = tk.Entry(
            self,
            bg="#FFF9EF",
            relief = "flat",
            highlightthickness=2,
            highlightbackground="#A6B5A1"
        )
        
        self.widthtextbox.grid(sticky="w")

        
        tk.Label(self, fg="#275C0A", font=("Segoe UI", 13, "bold"), bg = "#8CDE8C" , text="Upload a photo:").grid(sticky="w")

        self.photo_path = tk.StringVar()

        self.photo_entry = tk.Entry(
            self,
            bg="#FFF9EF",
            relief = "flat",
            highlightthickness=2,
            highlightbackground="#A6B5A1",
            textvariable=self.photo_path,
            state="readonly",
            width=40
        ).grid()

        self.photo_button = ttk.Button(
            self,
            text="Browse...",
            command=self.select_photo
        )
        self.photo_button.grid()
        
        button = tk.Button(
            self,
            text="Submit Sighting",
            bg= "#8CDE8C",
            fg="black",
            font=("Arial", 12),
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.add_turtle_sighting_button_clicked
        )
        
        button.grid(sticky="w")
        
    def add_turtle_sighting_button_clicked(self):
        if self.selectedactivitiesopt.get() == "Choose One":
            messagebox.showinfo("Incomplete!", "Please indicate the turtle's activity.")
            return
            
        if self.selectedonroadopt.get() == "Choose One":
            messagebox.showinfo("Incomplete!", "Please indicate the turtle's activity.")
            return
        
        newsighting = Sighting(
            activity=self.selectedactivitiesopt.get(),
            onroadflag=self.selectedonroadopt.get(),
            # "1.0" means line 1 character 0, to the end
            turtlecondition=self.turtleconditiontextbox.get("1.0", tk.END),
            numscutes=self.numscutestextbox.get(),
            width=self.widthtextbox.get(),
            height=self.heighttextbox.get(),
            createdbyuuid=self.userid,
            timestamp=self.scalendar.selection_get()
        )
        
        try:
            if self.photo_path.get():
                with open(self.photo_path.get(), "rb") as image_file:
                    image_data = image_file.read()
                    self.api.insert_turtle_sighting_with_picture(
                        photo_data=image_data,
                        sighting=newsighting,
                        mimetype=self.photo_mime,
                        filename=self.photo_filename
                    )
            else: # No photo provided
                self.api.insert_turtle_sighting(sighting=newsighting)
            messagebox.showinfo("Success!", "Sighting had been submitted! Thank you!")
        except Exception as err:
            messagebox.showinfo("Fail!", traceback.format_exc())
            
    def select_photo(self):
        filepath = filedialog.askopenfilename(
            title="Select a Turtle Photo",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.gif"),
                ("All Files", "*.*")
            ]
        )

        if filepath:
            self.photo_path.set(filepath)
            self.photo_filename = os.path.basename(filepath)
            self.photo_mime = mimetypes.guess_type(filepath)[0]