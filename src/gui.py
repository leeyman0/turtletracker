import tkinter as tk
from db.api import TurtleApi
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import Calendar
from datetime import datetime
from turtletypes.sighting import Sighting

class GUI:
    def __init__(self, api : TurtleApi):
        self.api = api

        self.root = tk.Tk(baseName="Turtle Tracker")
        self.root.title("Turtle Tracker")

        # root.geometry("640x480")

        # The tabs list
        nb = ttk.Notebook(self.root)
        nb.pack()

        # The turtle viewing frame 
        viewframe = ttk.Frame(nb)
        viewframe.grid()
        nb.add(viewframe, text="VIEW")

        # The sightings frame
        sightingsframe = ttk.Frame(nb)
        nb.add(sightingsframe, text="SIGHTINGS")
        
        # The query frame
        queryframe = ttk.Frame(nb)
        nb.add(queryframe, text="QUERY")
        
        # The Add Turtle Sighting Frame
        addturtlesightingframe = ttk.Frame(nb)
        addturtlesightingframe.grid()
        nb.add(addturtlesightingframe, text="Add Turtle Sighting")
        
        tk.Label(addturtlesightingframe,
            text = "What was the turtle doing?"
        ).grid()
        
        # Dropdown options  
        activitiesdropdown = ["Choose One", "Walking", "Sleeping", "Eating"]  

        # Selected option variable  
        activitiesopt = tk.StringVar(value="Choose One")  

        # Dropdown menu  
        self.addturtlesightingactivitydropdown = tk.OptionMenu(
            addturtlesightingframe,
            activitiesopt,
            *activitiesdropdown)
        
        self.addturtlesightingactivitydropdown.grid()
        
        tk.Label(addturtlesightingframe,
            text = "What day did you sight the turtle?"
        ).grid()
        
        addturtlesightingscalendar = Calendar(
            addturtlesightingframe,
            selectmode = 'day',
            year = datetime.now().year,
            month = datetime.now().month,
            day = datetime.now().day)

        addturtlesightingscalendar.grid(pady = 20)
        
        tk.Label(addturtlesightingframe,
            text = "Whas the turtle on or off the road?"
        ).grid()
        
        # Dropdown options  
        onroaddropdown = ["Choose One", "On Road", "Off Road"]  

        # Selected option variable  
        onroadopt = tk.StringVar(value="Choose One")  

        # Dropdown menu  
        addturtlesightingonroaddropdown = tk.OptionMenu(
            addturtlesightingframe,
            onroadopt,
            *onroaddropdown)
        
        addturtlesightingonroaddropdown.grid()
        
        tk.Label(addturtlesightingframe,
            text = "Please describe the condition of the turtle?"
        ).grid()
        
        addturltesightingconditiontextbox = tk.Text(
            addturtlesightingframe,
            height=4
        )
        
        addturltesightingconditiontextbox.grid()
        
        tk.Label(addturtlesightingframe,
            text = "Number of scutes?"
        ).grid()
        
        addturltesightingnumscutestextbox = tk.Text(
            addturtlesightingframe,
            height=1
        )
        
        addturltesightingnumscutestextbox.grid()
        
        tk.Label(addturtlesightingframe,
            text = "Turtle height?"
        ).grid()
        
        addturltesightingheighttextbox = tk.Text(
            addturtlesightingframe,
            height=1
        )
        
        addturltesightingheighttextbox.grid()
        
        tk.Label(addturtlesightingframe,
            text = "Turtle width?"
        ).grid()
        
        addturltesightingwidthtextbox = tk.Text(
            addturtlesightingframe,
            height=1
        )
        
        addturltesightingwidthtextbox.grid()
        
        tk.Label(addturtlesightingframe,
            text = "What is your name?"
        ).grid()
        
        addturltesightingcreatedbyuuidtextbox = tk.Text(
            addturtlesightingframe,
            height=1
        )
        
        addturltesightingcreatedbyuuidtextbox.grid()
        
        addturtlesightingbutton = tk.Button(
            addturtlesightingframe,
            text="Submit Sighting",
            bg="lightblue",
            fg="black",
            font=("Arial", 12),
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.add_turtle_sighting_button_clicked
        )
        
        addturtlesightingbutton.grid()
        
        # a listing of database turtles. It's pretty primitive so far...
        self.turtlebox = tk.Listbox(viewframe);
        self.turtlebox.grid(column=0, row=1)

        # populate the turtlebox with turtles
        for turtle in self.api.get_turtles():
            self.add_turtle_to_view(turtle) 

    def add_turtle_to_view(self, turtle):
        self.turtlebox.insert("end", turtle)
        
    def add_turtle_sighting_button_clicked(self):
        messagebox.showinfo("Button clicked!", "The Submit Turtle Sighting Button has been clicked!")
        

    def run(self):
        self.root.mainloop()


