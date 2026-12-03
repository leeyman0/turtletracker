import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import Calendar
from datetime import datetime
from db.api import TurtleApi
from turtletypes.sighting import Sighting
import tkintermapview
import os
import mimetypes
import traceback

class AddSightingFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi, userid : int):
        super().__init__(parent)
        
        self.api = api
        self.userid = userid
        self.parent = parent

        self.latitude = None
        self.longitude = None

        self.location_label = tk.StringVar(
            value="No location chosen"
        )
        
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
        
        tk.Label(self,
            text = "What day did you sight the turtle?"
        ).grid(sticky="w")
        
        self.scalendar = Calendar(
            self,
            selectmode = 'day',
            year = datetime.now().year,
            month = datetime.now().month,
            day = datetime.now().day
        )
        
        self.scalendar.grid(pady = 20, sticky="w")
        
        tk.Label(self,
            text = "Whas the turtle on or off the road?"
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
        
        tk.Label(self,
            text = "Please describe the condition of the turtle?"
        ).grid(sticky="w")
        
        self.turtleconditiontextbox = tk.Text(
            self,
            height=4
        )
        
        self.turtleconditiontextbox.grid(sticky="w")
        
        tk.Label(self,
            text = "Number of scutes?"
        ).grid(sticky="w")
        
        self.numscutestextbox = ttk.Entry(self)
        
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

        tk.Label(self, text="Select where you found the turtle:").grid(sticky="w")

        self.location_display = ttk.Label(self, 
            textvariable=self.location_label)

        self.location_display.grid(sticky="w")

        self.map_button = ttk.Button(self,
            text="Select location on the Map",
            command=self.open_location_map)

        self.map_button.grid(sticky="w")

        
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
        ).grid(sticky="w")

        self.photo_button = ttk.Button(
            self,
            text="Browse...",
            command=self.select_photo
        )
        self.photo_button.grid(sticky="w")
        
        button = tk.Button(
            self,
            text="Submit Sighting",
            bg="green",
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

            if self.latitude is None or self.longitude is None:
                messagebox.showinfo("Missing location", "Select a sighting location on the map.")
                return

            if self.photo_path.get():
                with open(self.photo_path.get(), "rb") as image_file:
                    image_data = image_file.read()
                    self.api.insert_turtle_sighting_with_picture(
                        photo_data=image_data,
                        sighting=newsighting,
                        mimetype=self.photo_mime,
                        filename=self.photo_filename,
                        latitude=self.latitude,
                        longitude=self.longitude
                    )
            else: # No photo provided
                self.api.insert_turtle_sighting(sighting=newsighting,
                    latitude=self.latitude,
                    longitude=self.longitude)
            messagebox.showinfo("Success!", "Sighting had been submitted! Thank you!")
            self.latitude = None
            self.longitude = None
            self.location_label.set("No location chosen")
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


    def open_location_map(self):
        map_window = tk.Toplevel(self)
        map_window.title("Select Sighting Location")
        map_window.geometry("750x400")

        map_widget = tkintermapview.TkinterMapView(
            map_window,
            width=900,
            height=550,
            corner_radius=0
        )

        map_widget.pack(fill="both", expand=True)

        # Make the map centered around S/SE Pennsylvania
        map_widget.set_position(40.0, -76.5)
        map_widget.set_zoom(9)

        tk.Label(map_window, text="Click map to select location").pack(pady=5)
        
        # Marker belongs to this particular map window
        location_marker = None
        
        # If a location was previously selected, display it
        if self.latitude is not None and self.longitude is not None:
            location_marker = map_widget.set_marker(
                self.latitude,
                self.longitude,
                text="Turtle Sighting"
            )

        def select_location(coordinates):
            nonlocal location_marker
            
            latitude, longitude = coordinates

            self.latitude = latitude
            self.longitude = longitude
            self.location_label.set(
                f"Latitude: {latitude:6f}, "
                f"Longitude: {longitude:.6f} "
            )

            if location_marker is not None:
                location_marker.delete()

            location_marker = map_widget.set_marker(
                latitude, longitude, text="Turtle Sighting"
            )

        map_widget.add_left_click_map_command(
        select_location)


    
