COTTA RECIPE ORGANIZER - MODULAR VERSION

Files:
- main.py: starts the application
- config.py: colours and file paths
- account.py: registration and login
- dashboard.py: dashboard and recipe display
- recipe.py: add, edit, delete and view recipes
- recipe_steps.py: cooking-step editor
- image_manager.py: recipe and step images
- storage.py: JSON loading and saving

HOW TO RUN:
1. Keep all .py files in the same folder.
2. Optional: place plating.png in this folder for the login image.
3. Optional for JPG/JPEG and other image formats: install Pillow:
   py -m pip install pillow
4. Run:
   py main.py

The application creates users.json, recipes.json and recipe_images automatically
when needed. Existing JSON files from the original application can be copied
into this folder to retain saved accounts and recipes.
