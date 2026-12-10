import tkinter as tk
import storage
from config import BG
from account import login_page

class CottaApp:
    def __init__(self, root):
        self.root = root
        self.users = storage.load_users()
        self.recipes = storage.load_recipes()
        self.current_username = ""

        self.username_entry = None
        self.password_entry = None
        self.show_button = None
        self.recipe_list = None
        self.details_text = None
        self.recipe_image_label = None
        self.count_label = None
        self.recipe_photo = None
        self.step_photos = []

def main():
    root = tk.Tk()
    root.title("Cotta - Recipe Organizer")
    root.geometry("1400x850")
    root.resizable(True, True)
    root.configure(bg=BG)

    app = CottaApp(root)
    login_page(app)
    root.mainloop()

if __name__ == "__main__":
    main()
