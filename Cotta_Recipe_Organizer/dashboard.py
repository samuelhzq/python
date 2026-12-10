import tkinter as tk
import storage
from config import BG, BROWN, DARK, WHITE, MUTED, GREEN, LIGHT_BROWN
from image_manager import show_recipe_image

def clear_window(app):
    for widget in app.root.winfo_children():
        widget.destroy()

def logout(app):
    app.current_username = ""
    app.root.unbind("<Return>")
    from account import login_page
    login_page(app)

def dashboard(app):
    clear_window(app)
    app.root.unbind("<Return>")
    app.root.configure(bg=BG)

    top = tk.Frame(app.root, bg=WHITE, height=76,
                   highlightthickness=1, highlightbackground="#E9E3DA")
    top.pack(fill="x")
    top.pack_propagate(False)
    tk.Label(top, text="COTTA", font=("Georgia", 20, "bold"),
             bg=WHITE, fg=BROWN).pack(side="left", padx=32)
    tk.Label(top, text="MY PERSONAL COOKBOOK",
             font=("Segoe UI", 9, "bold"), bg=WHITE, fg=MUTED
             ).pack(side="left", padx=12)
    tk.Button(top, text="Log out", command=lambda: logout(app),
              bg="#F4EEE7", fg=BROWN, activebackground=LIGHT_BROWN,
              relief="flat", padx=18, pady=8, cursor="hand2",
              font=("Segoe UI", 10, "bold")).pack(side="right", padx=30)

    page = tk.Frame(app.root, bg=BG)
    page.pack(fill="both", expand=True, padx=34, pady=28)
    tk.Label(page, text="Your kitchen, your creations.",
             font=("Georgia", 25, "bold"), bg=BG, fg=DARK).pack(anchor="w")
    tk.Label(page, text="Welcome back, " + app.current_username +
             "! Keep your favourite meals close.",
             font=("Segoe UI", 11), bg=BG, fg=MUTED
             ).pack(anchor="w", pady=(7, 20))

    stats = tk.Frame(page, bg=BG)
    stats.pack(fill="x", pady=(0, 22))
    count_card = tk.Frame(stats, bg=WHITE, padx=20, pady=14,
                          highlightthickness=1, highlightbackground="#E9E3DA")
    count_card.pack(side="left", fill="x", expand=True, padx=(0, 12))
    tk.Label(count_card, text="SAVED RECIPES", font=("Segoe UI", 9, "bold"),
             bg=WHITE, fg=MUTED).pack(anchor="w")
    app.count_label = tk.Label(count_card, text="0",
                               font=("Segoe UI", 25, "bold"), bg=WHITE, fg=BROWN)
    app.count_label.pack(anchor="w", pady=(3, 0))

    category_card = tk.Frame(stats, bg="#E9EFE4", padx=20, pady=14)
    category_card.pack(side="left", fill="x", expand=True)
    tk.Label(category_card, text="MAKE IT YOURS", font=("Segoe UI", 9, "bold"),
             bg="#E9EFE4", fg=GREEN).pack(anchor="w")
    tk.Label(category_card, text="Collect • Organize • Cook",
             font=("Segoe UI", 15, "bold"), bg="#E9EFE4", fg=DARK
             ).pack(anchor="w", pady=(5, 0))

    content = tk.Frame(page, bg=BG)
    content.pack(fill="both", expand=True)

    sidebar = tk.Frame(content, bg="#342D26", width=215, padx=16, pady=20)
    sidebar.pack(side="left", fill="y", padx=(0, 20))
    sidebar.pack_propagate(False)
    tk.Label(sidebar, text="WORKSPACE", font=("Segoe UI", 9, "bold"),
             bg="#342D26", fg="#C9B8A5").pack(anchor="w", padx=8, pady=(3, 18))

    from recipe import add_recipe, edit_recipe, delete_recipe, view_recipes
    actions = [
        ("＋   Add a recipe", lambda: add_recipe(app)),
        ("✎   Edit selected", lambda: edit_recipe(app)),
        ("−   Delete selected", lambda: delete_recipe(app)),
        ("▤   View all recipes", lambda: view_recipes(app))
    ]
    for label, command in actions:
        tk.Button(sidebar, text=label, command=command, anchor="w",
                  font=("Segoe UI", 10, "bold"), bg="#493D32", fg=WHITE,
                  activebackground=BROWN, activeforeground=WHITE,
                  relief="flat", cursor="hand2", padx=12, pady=13
                  ).pack(fill="x", pady=5)

    tk.Label(sidebar, text="A GOOD RECIPE IS\nWORTH KEEPING.",
             font=("Georgia", 13, "bold"), bg="#342D26", fg="#E7D5C1",
             justify="left").pack(side="bottom", anchor="w", pady=12, padx=8)

    detail = tk.Frame(content, bg=WHITE, width=390, padx=18, pady=18,
                      highlightthickness=1, highlightbackground="#E9E3DA")
    detail.pack(side="right", fill="y")
    detail.pack_propagate(False)

    library = tk.Frame(content, bg=WHITE, padx=20, pady=18,
                       highlightthickness=1, highlightbackground="#E9E3DA")
    library.pack(side="left", fill="both", expand=True, padx=(0, 14))
    tk.Label(library, text="Recipe library", font=("Segoe UI", 16, "bold"),
             bg=WHITE, fg=DARK).pack(anchor="w")
    tk.Label(library, text="Select a recipe to see its details.",
             font=("Segoe UI", 10), bg=WHITE, fg=MUTED
             ).pack(anchor="w", pady=(4, 14))

    list_frame = tk.Frame(library, bg=WHITE)
    list_frame.pack(fill="both", expand=True)
    app.recipe_list = tk.Listbox(list_frame, font=("Segoe UI", 11), bg="#FAF8F4",
                                 fg=DARK, selectbackground="#D9C2AA",
                                 selectforeground=DARK, relief="flat",
                                 highlightthickness=0, activestyle="none")
    app.recipe_list.pack(side="left", fill="both", expand=True)
    scrollbar = tk.Scrollbar(list_frame, command=app.recipe_list.yview)
    scrollbar.pack(side="right", fill="y")
    app.recipe_list.config(yscrollcommand=scrollbar.set)
    app.recipe_list.bind("<<ListboxSelect>>", lambda event: show_recipe(app))

    tk.Label(detail, text="Recipe details", font=("Segoe UI", 16, "bold"),
             bg=WHITE, fg=DARK).pack(anchor="w")
    tk.Label(detail, text="Your ingredients and cooking notes",
             font=("Segoe UI", 9), bg=WHITE, fg=MUTED
             ).pack(anchor="w", pady=(4, 12))

    photo_frame = tk.Frame(detail, bg="#FAF8F4", height=170)
    photo_frame.pack(fill="x", pady=(0, 10))
    photo_frame.pack_propagate(False)
    app.recipe_image_label = tk.Label(photo_frame, text="No photo added",
                                       bg="#FAF8F4", fg=MUTED, anchor="center")
    app.recipe_image_label.pack(fill="both", expand=True)

    details_frame = tk.Frame(detail, bg=WHITE)
    details_frame.pack(fill="both", expand=True)
    app.details_text = tk.Text(details_frame, font=("Segoe UI", 10), bg="#FAF8F4",
                               fg=DARK, relief="flat", wrap="word",
                               padx=12, pady=12, spacing1=3, spacing3=5)
    details_scrollbar = tk.Scrollbar(details_frame, command=app.details_text.yview)
    app.details_text.config(yscrollcommand=details_scrollbar.set)
    app.details_text.pack(side="left", fill="both", expand=True)
    details_scrollbar.pack(side="right", fill="y")
    app.details_text.insert("1.0", "Choose a recipe from your library to view its details.")
    app.details_text.config(state="disabled")

    update_recipe_list(app)

def update_recipe_list(app, select_index=None):
    app.recipe_list.delete(0, tk.END)
    my_recipes = storage.get_my_recipes(app)

    for index, recipe in enumerate(my_recipes, start=1):
        app.recipe_list.insert(tk.END, str(index) + ". " +
                               str(recipe.get("title", "Untitled")))

    app.count_label.config(text=str(len(my_recipes)))
    if my_recipes:
        if select_index is None:
            select_index = 0
        select_index = max(0, min(select_index, len(my_recipes) - 1))
        app.recipe_list.selection_clear(0, tk.END)
        app.recipe_list.selection_set(select_index)
        app.recipe_list.activate(select_index)
        app.recipe_list.see(select_index)
        show_recipe(app)
    else:
        app.details_text.config(state="normal")
        app.details_text.delete("1.0", tk.END)
        app.details_text.insert(tk.END, "No recipes saved yet. Add a recipe to get started.")
        app.details_text.config(state="disabled")
        show_recipe_image(app, {})

def show_recipe(app):
    selection = app.recipe_list.curselection()
    if not selection:
        return
    my_recipes = storage.get_my_recipes(app)
    selected_index = selection[0]
    if selected_index >= len(my_recipes):
        return

    recipe = my_recipes[selected_index]
    show_recipe_image(app, recipe)
    app.details_text.config(state="normal")
    app.details_text.delete("1.0", tk.END)
    app.step_photos = []

    app.details_text.insert(tk.END, "Recipe Title: " +
                            str(recipe.get("title") or "") + "\n\n")
    app.details_text.insert(tk.END, "Category: " +
                            str(recipe.get("category") or "") + "\n\n")
    app.details_text.insert(tk.END, "Tags: " +
                            str(recipe.get("tag") or "") + "\n\n")
    app.details_text.insert(tk.END, "Ingredients:\n" +
                            str(recipe.get("ingredients") or "") + "\n\n")
    app.details_text.insert(tk.END, "Cooking Steps:\n")

    steps = recipe.get("steps") or []
    if not isinstance(steps, list):
        steps = []
    if not steps and recipe.get("instructions"):
        steps = [{"text": recipe.get("instructions", ""), "image": ""}]
    if not steps:
        app.details_text.insert(tk.END, "No cooking steps added.\n")

    import os
    from config import BASE_DIR
    from image_manager import Image, ImageTk
    for number, step in enumerate(steps, start=1):
        if isinstance(step, dict):
            step_text = str(step.get("text") or "")
            image_path = step.get("image") or ""
        else:
            step_text, image_path = str(step), ""

        app.details_text.insert(tk.END, "\nStep " + str(number) + ":\n")
        app.details_text.insert(tk.END, step_text + "\n")

        if image_path:
            full_path = os.path.join(BASE_DIR, image_path)
            if os.path.isfile(full_path):
                try:
                    if Image is not None:
                        with Image.open(full_path) as source:
                            step_image = source.convert("RGB")
                            step_image.thumbnail((300, 170))
                            photo = ImageTk.PhotoImage(step_image)
                    else:
                        photo = tk.PhotoImage(file=full_path)
                        factor = max(1, (photo.width() + 299) // 300,
                                     (photo.height() + 169) // 170)
                        photo = photo.subsample(factor, factor)
                    app.step_photos.append(photo)
                    app.details_text.image_create(tk.END, image=photo)
                    app.details_text.insert(tk.END, "\n")
                except Exception:
                    app.details_text.insert(tk.END, "[Could not display step photo]\n")

    app.details_text.config(state="disabled")
