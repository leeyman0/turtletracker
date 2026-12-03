import tkinter as tk
from tkinter import ttk, messagebox
from db.api import TurtleApi
from turtletypes.turtle import Turtle
from gui.associate_new_turtle_with_sighting_popup import AssosciateNewTurtleWithSightingPopup
from gui.display_photos_associated_with_sighting import DisplayPhotosAssociatedWithSighting
from gui.display_most_recent_photo_associated_with_turtle import DisplayMostRecentPhotoAssociatedWithTurtle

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
        self.right_panel = ttk.Frame(self.main_panel)

        self.details_canvas = tk.Canvas(
            self.right_panel,
            highlightthickness=0
        )

        self.details_scrollbar = ttk.Scrollbar(
            self.right_panel,
            orient="vertical",
            command=self.details_canvas.yview
        )

        self.details_canvas.configure(
            yscrollcommand=self.details_scrollbar.set
        )

        self.details_scrollbar.pack(side="right", fill="y")
        self.details_canvas.pack(side="left", fill="both", expand=True)

        self.details_frame = ttk.Frame(self.details_canvas, padding=10)

        self.details_canvas_window = self.details_canvas.create_window(
            (0, 0),
            window=self.details_frame,
            anchor="nw"
        )
        
        self.details_frame.bind(
            "<Configure>",
            self.on_details_frame_configure
        )

        self.details_canvas.bind(
            "<Configure>",
            self.on_details_canvas_configure
        )
        
        self.main_panel.add(self.right_panel, weight=1)
        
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
        
        # Vertical scrollbar Left Side
        self.left_scrollbar = ttk.Scrollbar(
            self.list_frame,
            orient="vertical",
            command=self.sightings_tree.yview
        )

        # Connect the Treeview and left scrollbar
        self.sightings_tree.configure(
            yscrollcommand=self.left_scrollbar.set
        )

        self.sightings_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.left_scrollbar.pack(
            side="right",
            fill="y"
        )
        
        # Load the sighting into the view
        self.load_sightings()
        # And while we're loading from the DB, let's grab all the turtles, too
        self.all_turtles = self.api.get_turtles_for_sighting_association()
        
        # We're going to put our turtles in a dictionary.
        # This will associated the dropdown display values with their turtle IDs
        self.turtles_by_display = {
            f"{turtle.turtle_name} (ID: {turtle.turtle_id})": turtle.turtle_id
            for turtle in self.all_turtles
        }
        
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
        
        ttk.Button(
            self.details_frame,
            text="Refresh Sightings List",
            command=self.refresh_sightings
        ).pack()

        self.details_placeholder = ttk.Label(
            self.details_frame,
            text="Select a sighting from the list to view its details."
        )
        self.details_placeholder.pack(anchor="w")

        self.coordinates_label = ttk.Label(
            self.details_frame,
            text="Location: Not available"
)
        self.coordinates_label.pack(anchor="w", pady=5)
        
        # This is where we'll display the picture associated with the sighting
        self.photodisplay = DisplayPhotosAssociatedWithSighting(self.details_frame, self.api)
        
        # This is the turtle dropdown here
        self.turtle_label = ttk.Label(
            self.details_frame,
            text="Which turtle has been sighted?"
        )
        self.turtle_label.pack(anchor="w", pady=(15, 0))

        self.turtle_selection = ttk.Combobox(
            self.details_frame,
            state="readonly"
        )
        self.turtle_selection.bind(
            "<<ComboboxSelected>>",
            self.on_turtle_selected
        )
            
        self.turtle_selection.pack(anchor="w", fill="x")

        self.turtle_selection["values"] = list(self.turtles_by_display.keys())

        # The Associate Turtle Button
        self.associate_button = ttk.Button(
            self.details_frame,
            text="Associate Sighting",
            command=self.associate_sighting
        )
        self.associate_button.pack(anchor="w", pady=10)
        
        # The Identify New Turtle Button
        self.create_turtle_button = ttk.Button(
            self.details_frame,
            text="Identify New Turtle",
            command=self.create_new_turtle
        )
        self.create_turtle_button.pack(anchor="w", pady=10)
        
        # This is where we'll display the picture of an existing, selected turtle
        self.existingturtlephotodisplay = DisplayMostRecentPhotoAssociatedWithTurtle(self.details_frame, self.api)
        
    # Just for the scrollbar
    def on_details_frame_configure(self, event):
        self.details_canvas.configure(
            scrollregion=self.details_canvas.bbox("all")
        )

    # Just for the scrollbar
    def on_details_canvas_configure(self, event):
        self.details_canvas.itemconfigure(
            self.details_canvas_window,
            width=event.width
        )
    
    def refresh_sightings(self):
        # Remove existing Treeview entries
        for item in self.sightings_tree.get_children():
            self.sightings_tree.delete(item)

        # Clear the in-memory objects
        self.sightings_by_id.clear()

        # Reload from the database
        self.load_sightings()
        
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

        # Display the sighting coordinates
        if selected_sighting.latitude is not None and selected_sighting.longitude is not None:
            self.coordinates_label.config(
                text=(
                    f"Latitude: {selected_sighting.latitude:.6f}\n"
                    f"Longitude: {selected_sighting.longitude:.6f}"
                )
            )
        else:
            self.coordinates_label.config(
                text="Location: Not available"
            )

        self.photodisplay.update_image(selected_sighting_id)

        
    def on_turtle_selected(self, event):
        selected_turtle_string = self.turtle_selection.get()
        
        if not selected_turtle_string:
            return
        
        turtle_id = self.turtles_by_display[selected_turtle_string]
        
        self.existingturtlephotodisplay.update_image(turtle_id)
        
    def associate_sighting(self):
        selection = self.sightings_tree.selection()

        if not selection:
            messagebox.showwarning(
                "No Sighting Selected",
                "Please select a sighting first."
            )
            return

        selected_turtle_string = self.turtle_selection.get()

        if not selected_turtle_string:
            messagebox.showwarning(
                "No Turtle Selected",
                "Please select a turtle to associate with this sighting."
            )
            return

        selected_sighting_id = int(selection[0])
        turtle_id = self.turtles_by_display[selected_turtle_string]

        try:
            self.api.associate_sighting_with_turtle(selected_sighting_id, turtle_id)

            messagebox.showinfo(
                "Success",
                f"Sighting #{selected_sighting_id} associated with {selected_turtle_string}."
            )

            self.sightings_tree.delete(str(selected_sighting_id))
            del self.sightings_by_id[selected_sighting_id]

            self.details_title.config(text="Select Sighting Details")
            self.details_placeholder.config(
                text="Select a sighting from the list to view its details."
            )
            
            # Reset the dropdown
            self.turtle_selection.set("")

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Could not associate sighting: {e}"
            )
            
    def create_new_turtle(self):
        selection = self.sightings_tree.selection()

        if not selection:
            messagebox.showwarning(
                "No Sighting Selected",
                "Please select a sighting first."
            )
            return

        sighting_id = int(selection[0])
        
        create_new_turtle_popup = AssosciateNewTurtleWithSightingPopup(
            self,
            self.api,
            sighting_id,
        )
        
    