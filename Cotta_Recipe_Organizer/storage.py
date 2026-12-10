import json
import os
from config import USERS_FILE, RECIPES_FILE

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)

def load_recipes():
    if not os.path.exists(RECIPES_FILE):
        return []
    try:
        with open(RECIPES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []

def save_recipes(recipes):
    with open(RECIPES_FILE, "w", encoding="utf-8") as file:
        json.dump(recipes, file, indent=4)

def get_my_recipes(app):
    return [recipe for recipe in app.recipes
            if recipe.get("owner") == app.current_username]

def get_my_recipe_indices(app):
    return [index for index, recipe in enumerate(app.recipes)
            if recipe.get("owner") == app.current_username]
