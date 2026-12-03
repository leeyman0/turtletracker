import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime
from io import BytesIO

from PIL import Image, ImageTk

from db.api import TurtleApi


class ViewTurtleFrame(ttk.Frame):
    def __init__(self, parent, api: TurtleApi):
        super().__init__(parent, padding=10)
        self.api = api
        self.turtles_by_label = {}
        self.current_photos = []
        self.photo_image = None

        # Turtle selector
        selector = ttk.Frame(self)
        selector.pack(fill="x", pady=(0, 10))

        ttk.Label(selector, text="Select a turtle:").pack(side="left", padx=(0, 8))
        self.turtle_choice = tk.StringVar()
        self.turtle_combo = ttk.Combobox(
            selector,
            textvariable=self.turtle_choice,
            state="readonly",
            width=35
        )
        self.turtle_combo.pack(side="left")
        self.turtle_combo.bind("<<ComboboxSelected>>", self.on_turtle_selected)
        
        ttk.Button(
            selector,
            text="Refresh Turtle List",
            command=self.load_turtles
        ).pack(side="left")

        self.profile_label = ttk.Label(self, text="Choose a turtle to view its history.")
        self.profile_label.pack(anchor="w", pady=(0, 10))

        # Main content: sightings on the left, photos on the right
        content = ttk.Panedwindow(self, orient="horizontal")
        content.pack(fill="both", expand=True)

        left = ttk.Frame(content, padding=5)
        right = ttk.Frame(content, padding=5)
        content.add(left, weight=3)
        content.add(right, weight=2)

        ttk.Label(left, text="Sighting history", font=("Segoe UI", 12, "bold")).pack(anchor="w")

        columns = ("date", "activity", "road", "latitude", "longitude")
        self.sightings_tree = ttk.Treeview(
            left, columns=columns, show="headings", height=12
        )
        headings = {
            "date": ("Date", 115),
            "activity": ("Activity", 100),
            "road": ("Road?", 75),
            "latitude": ("Latitude", 105),
            "longitude": ("Longitude", 105)
        }
        for column, (heading, width) in headings.items():
            self.sightings_tree.heading(column, text=heading)
            self.sightings_tree.column(column, width=width, anchor="center")

        tree_scroll = ttk.Scrollbar(
            left, orient="vertical", command=self.sightings_tree.yview
        )
        self.sightings_tree.configure(yscrollcommand=tree_scroll.set)
        self.sightings_tree.pack(side="left", fill="both", expand=True)
        tree_scroll.pack(side="right", fill="y")
        self.sightings_tree.bind("<<TreeviewSelect>>", self.on_sighting_selected)

        self.details_label = ttk.Label(
            left, text="Select a sighting to see its details.",
            justify="left", wraplength=650
        )
        self.details_label.pack(fill="x", anchor="w", pady=10)

        ttk.Label(right, text="Photos", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.photo_combo = ttk.Combobox(right, state="readonly")
        self.photo_combo.pack(fill="x", pady=(4, 8))
        self.photo_combo.bind("<<ComboboxSelected>>", self.on_photo_selected)

        self.image_label = ttk.Label(right, text="No photo selected")
        self.image_label.pack(fill="both", expand=True)

        self.status_label = ttk.Label(right, text="")
        self.status_label.pack(anchor="w", pady=(5, 0))

        self.load_turtles()

    def load_turtles(self):
        turtles = list(self.api.get_turtles())
        self.turtles_by_label = {}
        labels = []

        for turtle in turtles:
            label = "{} (ID: {})".format(turtle.turtle_name, turtle.turtle_id)
            self.turtles_by_label[label] = turtle
            labels.append(label)

        self.turtle_combo["values"] = labels
        if labels:
            self.turtle_combo.current(0)
            self.load_selected_turtle()
        else:
            self.profile_label.config(text="No turtles have been recorded yet.")

    def on_turtle_selected(self, event=None):
        self.load_selected_turtle()

    def load_selected_turtle(self):
        turtle = self.turtles_by_label.get(self.turtle_choice.get())
        if turtle is None:
            return

        self.profile_label.config(
            text="{}    |    ID: {}    |    Gender: {}".format(
                turtle.turtle_name, turtle.turtle_id, turtle.gender
            )
        )

        for item in self.sightings_tree.get_children():
            self.sightings_tree.delete(item)

        self.details_label.config(text="Select a sighting to see its details.")
        self.image_label.config(image="", text="No photo selected")
        self.photo_image = None

        try:
            self.sightings = self.api.get_turtle_sightings(turtle.turtle_id)
            self.current_photos = self.api.get_turtle_photos(turtle.turtle_id)

            for row in self.sightings:
                latitude = row.get("Latitude")
                longitude = row.get("Longitude")
                lat_text = "{:.6f}".format(float(latitude)) if latitude is not None else "Unknown"
                lon_text = "{:.6f}".format(float(longitude)) if longitude is not None else "Unknown"
                timestamp = row.get("Timestamp")
                date_text = timestamp.strftime("%Y-%m-%d") if hasattr(timestamp, "strftime") else str(timestamp)

                self.sightings_tree.insert(
                    "", "end", iid=str(row["SightingID"]),
                    values=(
                        date_text,
                        row.get("Activity") or "",
                        "Yes" if row.get("OnRoadFlag") in (1, b"\x01", True) else "No",
                        lat_text,
                        lon_text
                    )
                )

            photo_labels = []
            for index, photo in enumerate(self.current_photos):
                filename = photo.get("FileName") or "Photo {}".format(index + 1)
                timestamp = photo.get("Timestamp")
                date_text = timestamp.strftime("%Y-%m-%d") if hasattr(timestamp, "strftime") else str(timestamp)
                photo_labels.append("{} — {}".format(filename, date_text))

            self.photo_combo["values"] = photo_labels
            if photo_labels:
                self.photo_combo.current(0)
                self.display_photo(0)
            else:
                self.photo_combo.set("")
                self.image_label.config(image="", text="No photos for this turtle")
                self.status_label.config(text="")

            if not self.sightings:
                self.details_label.config(text="No associated sightings found.")

        except Exception as err:
            messagebox.showerror("Could not load turtle", str(err))

    def on_sighting_selected(self, event=None):
        selected = self.sightings_tree.selection()
        if not selected:
            return

        sighting_id = int(selected[0])
        row = next(
            (item for item in self.sightings if item["SightingID"] == sighting_id),
            None
        )
        if row is None:
            return

        latitude = row.get("Latitude")
        longitude = row.get("Longitude")
        location = (
            "{:.6f}, {:.6f}".format(float(latitude), float(longitude))
            if latitude is not None and longitude is not None
            else "No location recorded"
        )

        details = (
            "Sighting ID: {id}\n"
            "Date: {date}\n"
            "Activity: {activity}\n"
            "On road: {road}\n"
            "Condition: {condition}\n"
            "Scutes: {scutes}\n"
            "Width: {width}\n"
            "Height: {height}\n"
            "Location: {location}"
        ).format(
            id=sighting_id,
            date=row.get("Timestamp"),
            activity=row.get("Activity"),
            road="Yes" if row.get("OnRoadFlag") in (1, b"\x01", True) else "No",
            condition=row.get("TurtleCondition") or "Not provided",
            scutes=row.get("NumScutes"),
            width=row.get("Width"),
            height=row.get("Height"),
            location=location
        )
        self.details_label.config(text=details)

    def on_photo_selected(self, event=None):
        index = self.photo_combo.current()
        if index >= 0:
            self.display_photo(index)

    def display_photo(self, index):
        photo = self.current_photos[index]
        data = photo.get("Data")
        if not data:
            self.image_label.config(image="", text="Photo data is empty")
            return

        try:
            image = Image.open(BytesIO(data))
            image.thumbnail((600, 500))
            self.photo_image = ImageTk.PhotoImage(image)
            self.image_label.config(image=self.photo_image, text="")
            self.status_label.config(
                text="{} ({})".format(
                    photo.get("FileName") or "Photo",
                    photo.get("MIME") or "unknown type"
                )
            )
        except Exception as err:
            self.photo_image = None
            self.image_label.config(image="", text="Could not display image: {}".format(err))
