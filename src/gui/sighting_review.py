import tkinter as tk
from tkinter import ttk, messagebox
from db.api import TurtleApi
from turtletypes.turtle import Turtle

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

        self.details_placeholder = ttk.Label(
            self.details_frame,
            text="Select a sighting from the list to view its details."
        )
        self.details_placeholder.pack(anchor="w")
        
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

        # Create a new window
        window = tk.Toplevel(self)
        window.title("Create New Turtle")
        window.geometry("300x180")
        window.transient(self.winfo_toplevel())
        window.grab_set()

        # Turtle name
        ttk.Label(window, text="Turtle Name:").pack(
            anchor="w", padx=10, pady=(10, 0)
        )

        name_entry = ttk.Entry(window)
        name_entry.pack(fill="x", padx=10)

        # Gender
        ttk.Label(window, text="Gender (M/F/?):").pack(
            anchor="w", padx=10, pady=(10, 0)
        )

        gender_entry = ttk.Entry(window)
        gender_entry.insert(0, "?")
        gender_entry.pack(fill="x", padx=10)

        def submit():
            turtle_name = name_entry.get().strip()
            gender = gender_entry.get().strip()

            if not turtle_name:
                messagebox.showwarning(
                    "Missing Name",
                    "Please enter a turtle name.",
                    parent=window
                )
                return

            if len(turtle_name) > 128:
                messagebox.showwarning(
                    "Invalid Name",
                    "Turtle names cannot exceed 128 characters.",
                    parent=window
                )
                return

            if len(gender) != 1:
                messagebox.showwarning(
                    "Invalid Gender",
                    "Gender must be a single character.",
                    parent=window
                )
                return
                
            if gender.lower() != 'm' and gender.lower() != 'f' and gender != '?':
                messagebox.showwarning(
                    "Invalid Gender",
                    "Gender must be M/F/?",
                    parent=window
                )
                return

            new_turtle = Turtle(
                id=None,
                name=turtle_name,
                gender=gender
            )

            try:
                new_turtle_id = self.api.create_turtle_from_sighting(
                    new_turtle,
                    sighting_id
                )

                messagebox.showinfo(
                    "Success!",
                    f"{turtle_name} created and associated with "
                    f"Sighting #{sighting_id}.",
                    parent=window
                )

                # Update our in-memory turtle collection
                new_turtle.turtle_id = new_turtle_id
                self.all_turtles.append(new_turtle)

                # Update that dictionary we made for the dropdown
                display_name = f"{turtle_name} (ID: {new_turtle_id})"
                self.turtles_by_display[display_name] = new_turtle_id

                # Update the dropdown
                self.turtle_selection["values"] = list(self.turtles_by_display.keys())

                # Remove the sighting we just associated from our big list
                self.sightings_tree.delete(str(sighting_id))
                del self.sightings_by_id[sighting_id]

                # Reset the details pane
                self.details_title.config(text="Select Sighting Details")
                self.details_placeholder.config(
                    text="Select a sighting from the list to view its details."
                )

                # Reset the dropdown
                self.turtle_selection.set("")

                # And kill this popup
                window.destroy()

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    f"Could not create turtle: {e}",
                    parent=window
                )

        ttk.Button(
            window,
            text="Create & Associate",
            command=submit
        ).pack(pady=15)

        name_entry.focus_set()
        