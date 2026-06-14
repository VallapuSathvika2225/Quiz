import customtkinter as ctk
import json
import os
from tkinter import messagebox
import subprocess
import sys

USERS_FILE = "users.json"

# -----------------------------
# Load Users
# -----------------------------
def load_users():

    if not os.path.exists(USERS_FILE):

        default = {
            "admin": {
                "password": "admin123",
                "role": "admin"
            }
        }

        with open(USERS_FILE, "w") as f:
            json.dump(default, f, indent=4)

        return default

    with open(USERS_FILE, "r") as f:
        return json.load(f)

# -----------------------------
# Save Users
# -----------------------------
def save_users(users):

    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# -----------------------------
# Login Window
# -----------------------------
class LoginWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Quiz Management System")
        self.geometry("700x500")

        ctk.set_appearance_mode("dark")

        title = ctk.CTkLabel(
            self,
            text="Quiz Management System",
            font=("Arial", 28, "bold")
        )

        title.pack(pady=30)

        self.username = ctk.CTkEntry(
            self,
            width=250,
            placeholder_text="Username"
        )

        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(
            self,
            width=250,
            placeholder_text="Password",
            show="*"
        )

        self.password.pack(pady=10)

        login_btn = ctk.CTkButton(
            self,
            text="Login",
            width=200,
            command=self.login
        )

        login_btn.pack(pady=15)

        register_btn = ctk.CTkButton(
            self,
            text="Register",
            width=200,
            command=self.register
        )

        register_btn.pack(pady=10)

    # -------------------------
    # Register
    # -------------------------
    def register(self):

        username = self.username.get()
        password = self.password.get()

        if username == "" or password == "":

            messagebox.showerror(
                "Error",
                "Enter Username and Password"
            )

            return

        users = load_users()

        if username in users:

            messagebox.showerror(
                "Error",
                "User Already Exists"
            )

            return

        users[username] = {
            "password": password,
            "role": "student"
        }

        save_users(users)

        messagebox.showinfo(
            "Success",
            "Registration Successful"
        )

    # -------------------------
    # Login
    # -------------------------
    def login(self):

        username = self.username.get()
        password = self.password.get()

        users = load_users()

        if username not in users:

            messagebox.showerror(
                "Error",
                "User Not Found"
            )

            return

        if users[username]["password"] != password:

            messagebox.showerror(
                "Error",
                "Wrong Password"
            )

            return

        role = users[username]["role"]

        messagebox.showinfo(
            "Success",
            f"Welcome {username}"
        )

        self.destroy()

        # ADMIN
        if role == "admin":

            if os.path.exists("admin.py"):

                subprocess.Popen(
                    [sys.executable, "admin.py"]
                )

            else:

                messagebox.showinfo(
                    "Admin",
                    "Admin Panel Not Created Yet"
                )

        # STUDENT
        else:

            if os.path.exists("mainq.py"):

                subprocess.Popen(
                    [sys.executable, "mainq.py"]
                )

            else:

                messagebox.showerror(
                    "Error",
                    "mainq.py not found"
                )

# -----------------------------
# Run App
# -----------------------------
app = LoginWindow()
app.mainloop()