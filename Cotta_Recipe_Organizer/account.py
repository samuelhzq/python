import hashlib
import tkinter as tk
from tkinter import messagebox
import storage
from config import BG, BROWN, DARK, WHITE, MUTED, GREEN, IMAGE_PATH

def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def create_account(app):
    register_window = tk.Toplevel(app.root)
    register_window.title("Create Account")
    register_window.geometry("460x500")
    register_window.configure(bg=BG)
    register_window.resizable(False, False)
    register_window.transient(app.root)
    register_window.grab_set()

    tk.Label(register_window, text="CREATE ACCOUNT",
             font=("Georgia", 22, "bold"), bg=BG, fg=BROWN).pack(pady=(25, 20))

    def field(label, show=None):
        tk.Label(register_window, text=label, font=("Segoe UI", 11, "bold"),
                 bg=BG, fg=DARK).pack(anchor="w", padx=45)
        entry = tk.Entry(register_window, width=38, font=("Segoe UI", 11), show=show or "")
        entry.pack(padx=45, pady=(6, 15), ipady=8)
        return entry

    new_username = field("Username")
    new_password = field("Password", "*")
    confirm_password = field("Confirm Password", "*")

    def register():
        username = new_username.get().strip()
        password = new_password.get()
        confirm = confirm_password.get()

        if not username or not password or not confirm:
            messagebox.showerror("Registration Error", "Please fill in all fields.",
                                 parent=register_window)
            return
        if username in app.users:
            messagebox.showerror("Registration Error", "This username already exists.",
                                 parent=register_window)
            return
        if len(password) < 6:
            messagebox.showerror("Registration Error",
                                 "Password must contain at least 6 characters.",
                                 parent=register_window)
            return
        if password != confirm:
            messagebox.showerror("Registration Error", "Passwords do not match.",
                                 parent=register_window)
            return

        app.users[username] = hash_password(password)
        storage.save_users(app.users)
        messagebox.showinfo("Success", "Your account has been created. You can now log in.",
                            parent=register_window)
        register_window.destroy()

    tk.Button(register_window, text="CREATE ACCOUNT",
              font=("Segoe UI", 11, "bold"), bg=BROWN, fg=WHITE,
              activebackground=DARK, activeforeground=WHITE,
              relief="flat", cursor="hand2", command=register
              ).pack(ipadx=25, ipady=10)

def login(app):
    username = app.username_entry.get().strip()
    password = app.password_entry.get()

    if not username or not password:
        messagebox.showerror("Login Error", "Please enter your username and password.")
        return
    if username not in app.users:
        messagebox.showerror("Login Failed",
                             "Account does not exist. Please create an account first.")
        return
    if app.users[username] != hash_password(password):
        messagebox.showerror("Login Failed", "Incorrect password.")
        return

    app.current_username = username
    messagebox.showinfo("Welcome", "Login successful!")
    from dashboard import dashboard
    dashboard(app)

def toggle_password(app):
    if app.password_entry.cget("show") == "*":
        app.password_entry.config(show="")
        app.show_button.config(text="HIDE")
    else:
        app.password_entry.config(show="*")
        app.show_button.config(text="SHOW")

def login_page(app):
    from dashboard import clear_window
    clear_window(app)
    app.root.configure(bg=BG)

    shell = tk.Frame(app.root, bg=BG)
    shell.pack(fill="both", expand=True, padx=28, pady=28)

    visual = tk.Frame(shell, bg="#D9C5AE", width=520)
    visual.pack(side="right", fill="both", expand=True, padx=(18, 0))
    visual.pack_propagate(False)

    try:
        photo = tk.PhotoImage(file=IMAGE_PATH)
        factor = max(1, photo.width() // 650, photo.height() // 650)
        photo = photo.subsample(factor, factor)
        picture = tk.Label(visual, image=photo, bg="#D9C5AE")
        picture.image = photo
        picture.place(relx=0.5, rely=0.43, anchor="center")
    except (tk.TclError, OSError):
        tk.Label(visual, text="FRESH IDEAS.\nDELICIOUS MOMENTS.",
                 font=("Georgia", 25, "bold"), bg="#D9C5AE", fg=BROWN,
                 justify="center").place(relx=0.5, rely=0.45, anchor="center")

    tk.Label(visual, text="GOOD FOOD, GOOD MOOD",
             font=("Segoe UI", 17, "bold"), bg="#D9C5AE", fg=DARK
             ).place(relx=0.5, rely=0.84, anchor="center")
    tk.Label(visual, text="Your kitchen stories start here.",
             font=("Segoe UI", 11), bg="#D9C5AE", fg="#5E5145"
             ).place(relx=0.5, rely=0.90, anchor="center")

    panel = tk.Frame(shell, bg=WHITE, padx=48, pady=38,
                     highlightthickness=1, highlightbackground="#E9E3DA")
    panel.pack(side="left", fill="both", expand=True)

    tk.Label(panel, text="COTTA", font=("Georgia", 24, "bold"),
             bg=WHITE, fg=BROWN).pack(anchor="w", pady=(15, 8))
    tk.Label(panel, text="YOUR PERSONAL RECIPE ORGANIZER",
             font=("Segoe UI", 9, "bold"), bg=WHITE, fg=GREEN
             ).pack(anchor="w", pady=(0, 48))
    tk.Label(panel, text="Welcome back", font=("Segoe UI", 25, "bold"),
             bg=WHITE, fg=DARK).pack(anchor="w")
    tk.Label(panel, text="Sign in to continue to your kitchen.",
             font=("Segoe UI", 11), bg=WHITE, fg=MUTED
             ).pack(anchor="w", pady=(8, 28))

    tk.Label(panel, text="USERNAME", font=("Segoe UI", 9, "bold"),
             bg=WHITE, fg=DARK).pack(anchor="w", pady=(0, 7))
    app.username_entry = tk.Entry(panel, font=("Segoe UI", 12), relief="flat",
                                  bg="#F7F5F0", fg=DARK, insertbackground=DARK)
    app.username_entry.pack(fill="x", ipady=13, pady=(0, 20))

    tk.Label(panel, text="PASSWORD", font=("Segoe UI", 9, "bold"),
             bg=WHITE, fg=DARK).pack(anchor="w", pady=(0, 7))
    password_frame = tk.Frame(panel, bg="#F7F5F0")
    password_frame.pack(fill="x", pady=(0, 24))
    app.password_entry = tk.Entry(password_frame, font=("Segoe UI", 12), show="*",
                                  relief="flat", bg="#F7F5F0", fg=DARK,
                                  insertbackground=DARK)
    app.password_entry.pack(side="left", fill="x", expand=True, ipady=13, padx=(10, 0))
    app.show_button = tk.Button(password_frame, text="SHOW",
                                command=lambda: toggle_password(app),
                                bg="#F7F5F0", fg=BROWN, relief="flat",
                                font=("Segoe UI", 8, "bold"), cursor="hand2")
    app.show_button.pack(side="right", padx=10)

    tk.Button(panel, text="SIGN IN  →", font=("Segoe UI", 11, "bold"),
              bg=BROWN, fg=WHITE, activebackground="#6F3B21",
              activeforeground=WHITE, relief="flat", cursor="hand2",
              command=lambda: login(app)
              ).pack(fill="x", ipady=13, pady=(0, 22))

    bottom = tk.Frame(panel, bg=WHITE)
    bottom.pack(anchor="w")
    tk.Label(bottom, text="New to Cotta?", font=("Segoe UI", 10),
             bg=WHITE, fg=MUTED).pack(side="left")
    tk.Button(bottom, text="Create an account", font=("Segoe UI", 10, "bold"),
              bg=WHITE, fg=BROWN, relief="flat", cursor="hand2",
              command=lambda: create_account(app)).pack(side="left", padx=5)

    app.root.bind("<Return>", lambda event: login(app))
