import os

BG = "#F7F5F0"
BROWN = "#8A4B2A"
DARK = "#29251F"
LIGHT_BROWN = "#EDE3D6"
WHITE = "#FFFFFF"
MUTED = "#82796F"
GREEN = "#667A55"
CARD = "#FFFFFF"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")
RECIPES_FILE = os.path.join(BASE_DIR, "recipes.json")
IMAGE_PATH = os.path.join(BASE_DIR, "plating.png")
RECIPE_IMAGES_DIR = os.path.join(BASE_DIR, "recipe_images")

CATEGORIES = ["Breakfast", "Lunch", "Dinner", "Dessert", "Drinks", "Snacks"]
