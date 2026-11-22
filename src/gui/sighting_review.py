import tkinter as tk
from tkinter import ttk, messagebox
from db.api import TurtleApi

class SightingReviewFrame(ttk.Frame):
    def __init__(self, parent, api : TurtleApi):
        super().__init__(parent)
        
        self.api = api
        
        # Container for two panels
        self.main_panel = ttk.Panedwindow(
            self,
            orient=tk.HORIZONTAL
        )
        self.main_panel.pack(fill="both", expand=True)

        # Left panel - Sighting list
        self.list_frame = ttk.Frame(self.main_panel)
        self.main_panel.add(self.list_frame, weight=1)

        # Right panel - Sighting details
        self.details_frame = ttk.Frame(self.main_panel, padding=10)
        self.main_panel.add(self.details_frame, weight=1)
        
        # The treeview within the list_frame        
        columns = ("datetimesubmitted", "turtlecondition", "turtleactivity", "sighting_id", "submitted_by")
        
        self.sightings_tree = ttk.Treeview (
            self.list_frame,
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
        
        # Vertical scrollbar
        self.scrollbar = ttk.Scrollbar(
            self.list_frame,
            orient="vertical",
            command=self.sightings_tree.yview
        )

        # Connect the Treeview and scrollbar
        self.sightings_tree.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.sightings_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )
        
        self.load_sightings()
        
        self.sightings_tree.bind(
            "<<TreeviewSelect>>",
            self.on_sighting_selected
        )
        
        # The details on the details_frame side of things
        self.details_title = ttk.Label(
            self.details_frame,
            text="Select Sighting Details",
            font=("Arial", 14, "bold")
        )
        self.details_title.pack(anchor="w", pady=(0, 10))

        self.details_placeholder = ttk.Label(
            self.details_frame,
            text="Select a sighting from the list to view its details."
        )
        self.details_placeholder.pack(anchor="w")
        
    def load_sightings(self):
        sightings = self.api.get_all_unassociated_sightings_with_username()
        
        # Empty dictionary
        self.sightings_by_id = {}

        for sighting in sightings:
            # Save all the sighting in a dictionary
            # The keys are the DB IDs so it's easy to know what's what
            self.sightings_by_id[sighting.sighting_id] = sighting
            
            # Populate the tree with userview info
            self.sightings_tree.insert(
                "",
                tk.END,
                iid=str(sighting.sighting_id),
                values=(
                    sighting.datetimesubmitted,
                    sighting.turtlecondition,
                    sighting.activity,
                    sighting.sighting_id,
                    sighting.createdbyusername
                )
            )
            
    def on_sighting_selected(self, event):
        selection = self.sightings_tree.selection()

        if not selection:
            return

        selected_item = selection[0]

        selected_sighting_id = int(selected_item)
        
        selected_sighting = self.sightings_by_id[selected_sighting_id]
        
        self.details_title.config(
            text=f"Turtle Sighting #{selected_sighting.sighting_id} by {selected_sighting.createdbyusername}"
        )

        self.details_placeholder.config(
            text=f"""
            Sighting ID: {selected_sighting.sighting_id}
            Activity: {selected_sighting.activity}
            Condition: {selected_sighting.turtlecondition}
            Submitted By: {selected_sighting.createdbyusername}
            """
        )