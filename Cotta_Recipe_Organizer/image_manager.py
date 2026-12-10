import os
import shutil
import uuid
import tkinter as tk
from tkinter import filedialog
from config import BASE_DIR, RECIPE_IMAGES_DIR

try:
    from PIL import Image, ImageTk, ImageOps
except ImportError:
    Image = ImageTk = ImageOps = None

def copy_recipe_image(source_path):
    if not source_path:
        return ""
    os.makedirs(RECIPE_IMAGES_DIR, exist_ok=True)
    original_name = os.path.basename(source_path)
    name, extension = os.path.splitext(original_name)
    filename = name + "_" + uuid.uuid4().hex[:8] + extension.lower()
    destination = os.path.join(RECIPE_IMAGES_DIR, filename)
    shutil.copy2(source_path, destination)
    return os.path.relpath(destination, BASE_DIR)

def choose_image(parent, title="Choose an image"):
    return filedialog.askopenfilename(
        title=title,
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp *.ppm *.pgm"),
                   ("All files", "*.*")],
        parent=parent
    )

def show_recipe_image(app, recipe):
    if app.recipe_image_label is None:
        return

    app.recipe_photo = None
    app.recipe_image_label.config(image="", text="No photo added")
    app.recipe_image_label.image = None

    image_path = recipe.get("image") or ""
    if not image_path:
        return

    full_path = os.path.join(BASE_DIR, image_path)
    if not os.path.isfile(full_path):
        app.recipe_image_label.config(text="Saved photo could not be found")
        return

    try:
        if Image is not None:
            with Image.open(full_path) as source:
                fitted = ImageOps.fit(
                    source.convert("RGB"), (280, 180),
                    method=Image.Resampling.LANCZOS
                )
                app.recipe_photo = ImageTk.PhotoImage(fitted)
        else:
            app.recipe_photo = tk.PhotoImage(file=full_path)
            factor = max(1, (app.recipe_photo.width() + 279) // 280,
                         (app.recipe_photo.height() + 179) // 180)
            app.recipe_photo = app.recipe_photo.subsample(factor, factor)

        app.recipe_image_label.config(image=app.recipe_photo, text="")
        app.recipe_image_label.image = app.recipe_photo
    except Exception:
        app.recipe_photo = None
        app.recipe_image_label.config(
            image="", text="Unable to display photo. Install Pillow to view this format."
        )
