import tkinter as tk
from tkinter import ttk, messagebox
from db.api import TurtleApi

class SightingReviewFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi):
        super().__init__(parent)
        
        self.api = api
        
        columns = ("datetimesubmitted", "turtlecondition", "turtleactivity", "sighting_id", "submitted_by")
        
        self.sightings_tree = ttk.Treeview (
            self,
            columns=columns,
            show="headings",
            selectmode="browse"
        )
        
        self.sightings_tree.heading("datetimesubmitted", text="Datetime Submitted")
        self.sightings_tree.heading("turtlecondition", text="Turtle Condition")
        self.sightings_tree.heading("turtleactivity", text="Turtle Activity")
        self.sightings_tree.heading("sighting_id", text="Sighting ID")
        self.sightings_tree.heading("submitted_by", text="Submitted By")
        
        self.sightings_tree.column("datetimesubmitted", width=150)
        self.sightings_tree.column("turtlecondition", width=150)
        self.sightings_tree.column("turtleactivity", width=110)
        self.sightings_tree.column("sighting_id", width=60, anchor="center")
        self.sightings_tree.column("submitted_by", width=100)
        
        self.sightings_tree.pack(fill="both", expand=True)
        
        self.load_sightings()
        
        self.sightings_tree.bind(
            "<<TreeviewSelect>>",
            self.on_sighting_selected
        )
        
    def load_sightings(self):
        sightings = self.api.get_all_unassociated_sightings_with_username_as_uuid()

        for sighting in sightings:
            self.sightings_tree.insert(
                "",
                tk.END,
                iid=str(sighting.sighting_id),
                values=(
                    sighting.datetimesubmitted,
                    sighting.turtlecondition,
                    sighting.activity,
                    sighting.sighting_id,
                    sighting.createdbyuuid
                )
            )
            
    def on_sighting_selected(self, event):
        selection = self.sightings_tree.selection()

        if not selection:
            return

        selected_item = selection[0]

        values = self.sightings_tree.item(selected_item, "values")

        print("Selected Sighting:", values)