import customtkinter as ctk
from tkinter import messagebox
from modules.theme import *


def back_dashboard(app):
    app.destroy()
    from modules.dashboard import open_dashboard
    open_dashboard()


def count_bookings():

    try:
        with open("data/bookings.txt", "r", encoding="utf-8") as file:
            text = file.read()
            return text.count("Name :")
    except:
        return 0


def edit_profile():
    messagebox.showinfo(
        "Coming Soon",
        "Edit Profile feature will be added in the next version."
    )


def open_profile():

    app = ctk.CTk()

    app.title("PakExplorer Pro - Profile")
    app.geometry("1200x700")
    app.state("zoomed")
    app.resizable(True, True)
    app.configure(fg_color=BACKGROUND)

    # ==========================
    # Header
    # ==========================

    header = ctk.CTkFrame(
        app,
        height=70,
        fg_color=WHITE,
        corner_radius=0
    )

    header.pack(fill="x")

    ctk.CTkLabel(
        header,
        text="My Profile",
        font=("Segoe UI", 28, "bold"),
        text_color=PRIMARY
    ).pack(side="left", padx=30)

    # ==========================
    # Profile Card
    # ==========================

    card = ctk.CTkFrame(
        app,
        width=500,
        height=520,
        fg_color=WHITE,
        corner_radius=20
    )

    card.pack(pady=40)
    card.pack_propagate(False)

    ctk.CTkLabel(
        card,
        text="👤",
        font=("Segoe UI Emoji", 70)
    ).pack(pady=(25, 10))

    ctk.CTkLabel(
        card,
        text="Muazzam Ali",
        font=("Segoe UI", 24, "bold"),
        text_color=PRIMARY
    ).pack()

    ctk.CTkLabel(
        card,
        text="muazzam@example.com",
        font=("Segoe UI", 16)
    ).pack(pady=5)

    ctk.CTkLabel(
        card,
        text="03XXXXXXXXX",
        font=("Segoe UI", 16)
    ).pack()

    ctk.CTkLabel(
        card,
        text="Membership : Premium ⭐",
        font=("Segoe UI", 17, "bold"),
        text_color="green"
    ).pack(pady=20)

    ctk.CTkLabel(
        card,
        text=f"Total Bookings : {count_bookings()}",
        font=("Segoe UI", 17, "bold"),
        text_color=PRIMARY
    ).pack()

    ctk.CTkButton(
        card,
        text="Edit Profile",
        width=220,
        height=45,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=edit_profile
    ).pack(pady=(35, 15))

    ctk.CTkButton(
        card,
        text="Back to Dashboard",
        width=220,
        height=45,
        fg_color=PRIMARY,
        hover_color=BUTTON_HOVER,
        command=lambda: back_dashboard(app)
    ).pack()

    app.mainloop()
