import os
import tkinter as tk
from tkinter import messagebox
from config import BG, WHITE, BROWN, DARK, MUTED, LIGHT_BROWN
from image_manager import choose_image, copy_recipe_image

def create_step_editor(parent, initial_steps=None):
    if initial_steps is None:
        initial_steps = []

    container = tk.Frame(parent, bg=BG)
    container.pack(fill="both", expand=True, padx=25, pady=5)

    tk.Label(container, text="Cooking Steps", bg=BG, fg=DARK,
             font=("Segoe UI", 10, "bold")).pack(anchor="w")

    canvas = tk.Canvas(container, bg=BG, highlightthickness=0, height=190)
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
    steps_frame = tk.Frame(canvas, bg=BG)
    window_id = canvas.create_window((0, 0), window=steps_frame, anchor="nw")

    steps_frame.bind("<Configure>",
                     lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>",
                lambda event: canvas.itemconfigure(window_id, width=event.width))
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    step_rows = []

    def refresh_numbers():
        for number, item in enumerate(step_rows, start=1):
            item["heading"].config(text="Step " + str(number))

    def add_step(step_text="", image_path=""):
        number = len(step_rows) + 1
        row = tk.Frame(steps_frame, bg=WHITE, padx=8, pady=7,
                       highlightthickness=1, highlightbackground="#E9E3DA")
        row.pack(fill="x", pady=4)

        heading = tk.Label(row, text="Step " + str(number), bg=WHITE,
                           fg=BROWN, font=("Segoe UI", 9, "bold"))
        heading.pack(anchor="w")

        text_box = tk.Text(row, height=2, wrap="word")
        text_box.pack(fill="x", pady=4)
        if step_text:
            text_box.insert("1.0", step_text)

        image_data = {"path": "", "existing": image_path}
        photo_label = tk.Label(
            row, text=os.path.basename(image_path) if image_path else "No step photo",
            bg=WHITE, fg=MUTED
        )
        photo_label.pack(side="left", padx=(7, 0))

        def choose_step_photo():
            path = choose_image(parent, "Choose photo for Step " + str(number))
            if path:
                image_data["path"] = path
                photo_label.config(text=os.path.basename(path))

        tk.Button(row, text="Add step photo", command=choose_step_photo,
                  bg=LIGHT_BROWN, fg=DARK, relief="flat").pack(side="left")

        step_data = {"frame": row, "heading": heading,
                     "text_widget": text_box, "image_data": image_data}

        def remove_step():
            row.destroy()
            if step_data in step_rows:
                step_rows.remove(step_data)
            refresh_numbers()

        tk.Button(row, text="Remove", command=remove_step,
                  bg="#F3E7E2", fg=BROWN, relief="flat").pack(side="right")
        step_rows.append(step_data)
        refresh_numbers()

    tk.Button(container, text="＋ Add another step", command=lambda: add_step(),
              bg=LIGHT_BROWN, fg=DARK, relief="flat",
              font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=5)

    for step in initial_steps:
        if isinstance(step, dict):
            add_step(step.get("text", ""), step.get("image", ""))
        else:
            add_step(str(step), "")
    if not initial_steps:
        add_step()

    def get_steps():
        result = []
        for item in step_rows:
            text = item["text_widget"].get("1.0", tk.END).strip()
            image_data = item["image_data"]
            if text:
                result.append({
                    "text": text,
                    "new_image": image_data["path"],
                    "existing_image": image_data["existing"]
                })
        return result

    return get_steps

def save_step_photos(step_data):
    saved_steps = []
    for step in step_data:
        image_path = step["existing_image"]
        if step["new_image"]:
            image_path = copy_recipe_image(step["new_image"])
        saved_steps.append({"text": step["text"], "image": image_path})
    return saved_steps
