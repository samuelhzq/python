import os
import tkinter as tk
from tkinter import ttk, messagebox
import storage
from config import BG, BROWN, DARK, WHITE, MUTED, LIGHT_BROWN, CATEGORIES
from image_manager import choose_image, copy_recipe_image
from recipe_steps import create_step_editor, save_step_photos
from dashboard import update_recipe_list, show_recipe

def add_recipe(app):
    recipe_window = tk.Toplevel(app.root)
    recipe_window.title("Add Recipe")
    recipe_window.geometry("560x780")
    recipe_window.configure(bg=BG)
    recipe_window.resizable(True, True)

    tk.Label(recipe_window, text="Add New Recipe",
             font=("Georgia", 20, "bold"), bg=BG, fg=BROWN).pack(pady=12)

    tk.Label(recipe_window, text="Recipe Title", bg=BG).pack(anchor="w", padx=25)
    title_entry = tk.Entry(recipe_window, width=45)
    title_entry.pack(fill="x", padx=25, pady=4)

    tk.Label(recipe_window, text="Ingredients", bg=BG).pack(anchor="w", padx=25)
    ingredients_entry = tk.Text(recipe_window, width=45, height=4)
    ingredients_entry.pack(fill="x", padx=25, pady=4)

    get_steps = create_step_editor(recipe_window)

    tk.Label(recipe_window, text="Tags", bg=BG).pack(anchor="w", padx=25)
    tag_entry = tk.Entry(recipe_window, width=45)
    tag_entry.pack(fill="x", padx=25, pady=4)

    tk.Label(recipe_window, text="Category", bg=BG).pack(anchor="w", padx=25)
    category_box = ttk.Combobox(recipe_window, values=CATEGORIES,
                                state="readonly", width=42)
    category_box.pack(fill="x", padx=25, pady=4)

    selected_image = {"path": ""}

    def choose_recipe_photo():
        path = choose_image(recipe_window, "Choose a recipe cover photo")
        if path:
            selected_image["path"] = path
            photo_name_label.config(text=os.path.basename(path))

    photo_row = tk.Frame(recipe_window, bg=BG)
    photo_row.pack(fill="x", padx=25, pady=5)
    tk.Button(photo_row, text="Choose cover photo", command=choose_recipe_photo,
              bg=LIGHT_BROWN, fg=DARK, relief="flat").pack(side="left")
    photo_name_label = tk.Label(photo_row, text="No cover photo selected",
                                bg=BG, fg=MUTED)
    photo_name_label.pack(side="left", padx=8)

    def save_new_recipe():
        title = title_entry.get().strip()
        ingredients = ingredients_entry.get("1.0", tk.END).strip()
        step_data = get_steps()
        tag = tag_entry.get().strip()
        category = category_box.get()

        if not title or not ingredients or not step_data or not category:
            messagebox.showerror(
                "Error",
                "Please enter a title, ingredients, at least one cooking step, and a category.",
                parent=recipe_window
            )
            return

        try:
            saved_image = copy_recipe_image(selected_image["path"])
            saved_steps = save_step_photos(step_data)
        except OSError as error:
            messagebox.showerror("Photo Error", "Could not save a photo: " + str(error),
                                 parent=recipe_window)
            return

        app.recipes.append({
            "title": title,
            "ingredients": ingredients,
            "instructions": "\n".join(step["text"] for step in saved_steps),
            "steps": saved_steps,
            "tag": tag,
            "category": category,
            "image": saved_image,
            "owner": app.current_username
        })
        storage.save_recipes(app.recipes)
        new_index = len(storage.get_my_recipes(app)) - 1
        update_recipe_list(app, new_index)
        recipe_window.destroy()
        messagebox.showinfo("Success", "Recipe added successfully!")

    tk.Button(recipe_window, text="Save Recipe", bg=BROWN, fg=WHITE,
              font=("Segoe UI", 11, "bold"), command=save_new_recipe
              ).pack(pady=12, ipadx=30, ipady=8)

def edit_recipe(app):
    selection = app.recipe_list.curselection()
    if not selection:
        messagebox.showerror("Error", "Please select a recipe to edit.")
        return

    my_indices = storage.get_my_recipe_indices(app)
    selected_index = selection[0]
    if selected_index >= len(my_indices):
        return
    index = my_indices[selected_index]
    recipe = app.recipes[index]

    edit_window = tk.Toplevel(app.root)
    edit_window.title("Edit Recipe")
    edit_window.geometry("560x780")
    edit_window.configure(bg=BG)
    edit_window.resizable(True, True)

    tk.Label(edit_window, text="Edit Recipe",
             font=("Georgia", 20, "bold"), bg=BG, fg=BROWN).pack(pady=12)

    tk.Label(edit_window, text="Recipe Title", bg=BG).pack(anchor="w", padx=25)
    title_entry = tk.Entry(edit_window, width=45)
    title_entry.pack(fill="x", padx=25, pady=4)
    title_entry.insert(0, recipe.get("title", ""))

    tk.Label(edit_window, text="Ingredients", bg=BG).pack(anchor="w", padx=25)
    ingredients_entry = tk.Text(edit_window, width=45, height=4)
    ingredients_entry.pack(fill="x", padx=25, pady=4)
    ingredients_entry.insert("1.0", recipe.get("ingredients", ""))

    existing_steps = recipe.get("steps", [])
    if not existing_steps and recipe.get("instructions"):
        existing_steps = [{"text": recipe.get("instructions", ""), "image": ""}]
    get_steps = create_step_editor(edit_window, existing_steps)

    tk.Label(edit_window, text="Tags", bg=BG).pack(anchor="w", padx=25)
    tag_entry = tk.Entry(edit_window, width=45)
    tag_entry.pack(fill="x", padx=25, pady=4)
    tag_entry.insert(0, recipe.get("tag", ""))

    tk.Label(edit_window, text="Category", bg=BG).pack(anchor="w", padx=25)
    category_box = ttk.Combobox(edit_window, values=CATEGORIES,
                                state="readonly", width=42)
    category_box.pack(fill="x", padx=25, pady=4)
    category_box.set(recipe.get("category", ""))

    selected_image = {"path": ""}
    current_image = recipe.get("image", "")

    def choose_recipe_photo():
        path = choose_image(edit_window, "Choose or replace recipe cover photo")
        if path:
            selected_image["path"] = path
            photo_name_label.config(text=os.path.basename(path))

    photo_row = tk.Frame(edit_window, bg=BG)
    photo_row.pack(fill="x", padx=25, pady=5)
    tk.Button(photo_row, text="Choose / Replace cover photo",
              command=choose_recipe_photo, bg=LIGHT_BROWN, fg=DARK,
              relief="flat").pack(side="left")
    photo_name_label = tk.Label(
        photo_row,
        text=current_image.split("/")[-1] if current_image else "No cover photo",
        bg=BG, fg=MUTED
    )
    photo_name_label.pack(side="left", padx=8)

    def save_changes():
        title = title_entry.get().strip()
        ingredients = ingredients_entry.get("1.0", tk.END).strip()
        step_data = get_steps()
        tag = tag_entry.get().strip()
        category = category_box.get()

        if not title or not ingredients or not step_data or not category:
            messagebox.showerror(
                "Error",
                "Please enter a title, ingredients, at least one cooking step, and a category.",
                parent=edit_window
            )
            return

        try:
            saved_image = (copy_recipe_image(selected_image["path"])
                           if selected_image["path"] else current_image)
            saved_steps = save_step_photos(step_data)
        except OSError as error:
            messagebox.showerror("Photo Error", "Could not save a photo: " + str(error),
                                 parent=edit_window)
            return

        app.recipes[index] = {
            "title": title,
            "ingredients": ingredients,
            "instructions": "\n".join(step["text"] for step in saved_steps),
            "steps": saved_steps,
            "tag": tag,
            "category": category,
            "image": saved_image,
            "owner": app.current_username
        }
        storage.save_recipes(app.recipes)
        update_recipe_list(app, selected_index)
        edit_window.destroy()
        messagebox.showinfo("Success", "Recipe updated successfully!")

    tk.Button(edit_window, text="Save Changes", bg=BROWN, fg=WHITE,
              font=("Segoe UI", 11, "bold"), command=save_changes
              ).pack(pady=12, ipadx=30, ipady=8)

def delete_recipe(app):
    selection = app.recipe_list.curselection()
    if not selection:
        messagebox.showerror("Error", "Please select a recipe to delete.")
        return

    my_indices = storage.get_my_recipe_indices(app)
    selected_index = selection[0]
    if selected_index >= len(my_indices):
        return
    index = my_indices[selected_index]

    if messagebox.askyesno("Confirm Delete",
                           "Are you sure you want to delete this recipe?"):
        app.recipes.pop(index)
        storage.save_recipes(app.recipes)
        update_recipe_list(app)
        messagebox.showinfo("Success", "Recipe deleted successfully!")

def view_recipes(app):
    update_recipe_list(app)
    my_recipes = storage.get_my_recipes(app)
    if not my_recipes:
        messagebox.showinfo("My Recipes", "You have not added any recipes yet.")
    else:
        messagebox.showinfo("My Recipes",
                            "Your total saved recipes: " + str(len(my_recipes)))
