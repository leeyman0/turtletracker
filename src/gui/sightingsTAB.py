import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from db.api import TurtleApi


class sightingTAB(ttk.Frame):
    def __init__(self, parent, api: TurtleApi):
        style = ttk.Style(parent)
        style.configure("Sighting.TFrame")
        super().__init__(parent, style="Sighting.TFrame")
        self.api = api

        tk.Label(
            self,
            text="Turtle Gallery",
            font=("Segoe UI", 22, "bold"),
            background="light green",
        ).grid(row=0, column=0, columnspan=3, pady=(20, 12))

        for column in range(3):
            self.columnconfigure(column, weight=1, uniform="photo")

        self.add_photos()

    def add_photos(self):
        try:
            from PIL import Image, ImageOps, ImageTk
        except ModuleNotFoundError as error:
            if error.name != "PIL":
                raise
            self.show_gallery_message("Install Pillow to display the turtle photos.")
            return

        folder = Path(__file__).resolve().parent / "turtle_photos"
        if not folder.is_dir():
            self.show_gallery_message("Add photos to a folder named turtle_photos.")
            return

        extensions = {".jpg", ".jpeg", ".png"}
        paths = sorted(
            path for path in folder.iterdir()
            if path.is_file() and path.suffix.lower() in extensions
        )

        def open_photo(path):
            try:
                with Image.open(path) as source:
                    photo = ImageOps.exif_transpose(source)
                    photo.thumbnail(
                        (min(800, self.winfo_screenwidth() - 80),
                         min(600, self.winfo_screenheight() - 120)),
                        Image.Resampling.LANCZOS,
                    )
            except OSError:
                messagebox.showerror(
                    "Turtle Gallery", "This photo could not be opened.", parent=self
                )
                return

            window = tk.Toplevel(self)
            window.title("Turtle Photo")
            image = ImageTk.PhotoImage(photo, master=window)
            label = ttk.Label(window, image=image)
            label.image = image
            label.pack()
            window.bind("<Escape>", lambda event: window.destroy())

        photo_count = 0
        for path in paths:
            try:
                with Image.open(path) as source:
                    thumbnail = ImageOps.fit(
                        ImageOps.exif_transpose(source),
                        (160, 120),
                        method=Image.Resampling.LANCZOS,
                    )
            except OSError:
                continue

            image = ImageTk.PhotoImage(thumbnail, master=self)
            button = ttk.Button(
                self, image=image, command=lambda path=path: open_photo(path),
                cursor="hand2",
            )
            button.image = image
            row, column = divmod(photo_count, 3)
            button.grid(row=row + 1, column=column, padx=8, pady=8)
            photo_count += 1
            if photo_count == 12:
                break

        if photo_count == 0:
            self.show_gallery_message("Add JPG or PNG photos to the turtle_photos folder.")

    def show_gallery_message(self, text):
        tk.Label(self, text=text, background="light green").grid(
            row=1, column=0, columnspan=3, pady=8
        )