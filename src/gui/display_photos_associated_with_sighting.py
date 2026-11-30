import tkinter as tk
from tkinter import ttk
from db.api import TurtleApi
from PIL import Image, ImageTk
from io import BytesIO

class DisplayPhotosAssociatedWithSighting(ttk.Frame):
    def __init__(self, parent, api : TurtleApi):
        self.photo_label = ttk.Label(parent)
        self.photo_label.pack(anchor="w", pady=10)

        self.photo_image = None
        
        self.api = api
        
    def update_image(self, sighting_id):
        # Clear any previously displayed photograph
        self.photo_label.config(image="", text="")
        self.photo_image = None
        
        # Retrieve the photograph
        photos = self.api.get_sighting_photos(sighting_id)

        if len(photos) < 1:
            self.photo_label.config(text="No photograph available.")
            return

        try:
            for photo in photos:
                # Convert the BLOB into an image
                image_data = BytesIO(photo["Data"])
                image = Image.open(image_data)

                # Keep large photographs from overwhelming the details panel
                image.thumbnail((500, 400))

                # Convert to a Tkinter-compatible image
                self.photo_image = ImageTk.PhotoImage(image)

                # Display it
                self.photo_label.config(image=self.photo_image)

        except Exception as e:
            self.photo_label.config(
                text = f"Could not display photograph: {e}"
            )