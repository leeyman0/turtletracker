import tkinter as tk
from tkinter import ttk
from db.api import TurtleApi
from PIL import Image, ImageTk
from io import BytesIO

class DisplayMostRecentPhotoAssociatedWithTurtle(ttk.Frame):
    def __init__(self, parent, api : TurtleApi):
        self.existing_turtle_photo_label = ttk.Label(parent)
        self.existing_turtle_photo_label.pack(anchor="w", pady=10)
        
        self.existing_turtle_photo_image = None
        
        self.api = api
        
    def update_image(self, turtle_id):
        # Clear any previously displayed pic
        self.existing_turtle_photo_label.config(image="", text="")
        self.existing_turtle_photo_image = None
        
        # Retrieve the *most recent* photograh of turtle (if any)
        photo = self.api.get_turtle_photo(turtle_id)
        
        if photo is None:
            self.existing_turtle_photo_label.config(
                text = f"No photograph available for Turtle ID {turtle_id}"
            )
            return
            
        try:
            # Convert the BLOB into an image
            image_data = BytesIO(photo["Data"])
            image = Image.open(image_data)
            
            # Keep large photographs from overwhelming the details panel
            image.thumbnail((500, 400))
            
            # Convert to a Tkinter-compatible image
            self.existing_turtle_photo_image = ImageTk.PhotoImage(image)
            
            # Display it
            self.existing_turtle_photo_label.config(image=self.existing_turtle_photo_image)
        except Exception as e:
            self.existing_turtle_photo_label.config(
                text = f"Could not display photograph: {e}"
            )