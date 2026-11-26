import tkinter as tk
from tkinter import ttk, messagebox
from db.api import TurtleApi
from turtletypes.turtle import Turtle

class AssosciateNewTurtleWithSightingPopup(ttk.Frame):
    def __init__(self, parent, api : TurtleApi, sighting_id):
        # Create a new window
        self.window = tk.Toplevel(parent)
        self.window.title("Identify New Turtle")
        self.window.geometry("300x240")
        self.window.transient(parent.winfo_toplevel())
        self.window.grab_set()
        
        self.api = api
        self.sighting_id = sighting_id
        self.parent=parent

        # Turtle Name Input
        ttk.Label(self.window, text="Turtle Name:").pack(
            anchor="w", padx=10, pady=(10, 0)
        )

        self.name_entry = ttk.Entry(self.window)
        self.name_entry.pack(fill="x", padx=10)

        # Turtle Gender Input
        ttk.Label(self.window, text="Gender (M/F/?):").pack(
            anchor="w", padx=10, pady=(10, 0)
        )

        self.gender_entry = ttk.Entry(self.window)
        self.gender_entry.insert(0, "?")
        self.gender_entry.pack(fill="x", padx=10)
        
        ttk.Button(
            self.window,
            text=f"Identify New Turtle For Sighting #{self.sighting_id}",
            command=self.submit
        ).pack(pady=10)
        
        ttk.Button(
            self.window,
            text="Cancel",
            command=self.window.destroy
        ).pack()

        self.name_entry.focus_set()

    def submit(self):
        turtle_name = self.name_entry.get().strip()
        gender = self.gender_entry.get().strip()

        if not turtle_name:
            messagebox.showwarning(
                "Missing Name",
                "Please enter a turtle name.",
                parent=self.window
            )
            return

        if len(turtle_name) > 128:
            messagebox.showwarning(
                "Invalid Name",
                "Turtle names cannot exceed 128 characters.",
                parent=self.window
            )
            return

        if len(gender) != 1:
            messagebox.showwarning(
                "Invalid Gender",
                "Gender must be a single character.",
                parent=self.window
            )
            return
            
        if gender.lower() != 'm' and gender.lower() != 'f' and gender != '?':
            messagebox.showwarning(
                "Invalid Gender",
                "Gender must be M/F/?",
                parent=self.window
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
                self.sighting_id
            )

            messagebox.showinfo(
                "Success!",
                f"{turtle_name} created and associated with "
                f"Sighting #{self.sighting_id}.",
                parent=self.window
            )

            # Update our in-memory turtle collection
            new_turtle.turtle_id = new_turtle_id
            self.parent.all_turtles.append(new_turtle)

            # Update that dictionary we made for the dropdown
            display_name = f"{turtle_name} (ID: {new_turtle_id})"
            self.parent.turtles_by_display[display_name] = new_turtle_id

            # Update the dropdown
            self.parent.turtle_selection["values"] = list(self.parent.turtles_by_display.keys())

            # Remove the sighting we just associated from our big list
            self.parent.sightings_tree.delete(str(self.sighting_id))
            del self.parent.sightings_by_id[self.sighting_id]

            # Reset the details pane
            self.parent.details_title.config(text="Select Sighting Details")
            self.parent.details_placeholder.config(
                text="Select a sighting from the list to view its details."
            )

            # Reset the dropdown
            self.parent.turtle_selection.set("")

            # And kill this popup
            self.window.destroy()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Could not create turtle: {e}",
                parent=self.window
            )