import os
import customtkinter as ctk

from tkinter import messagebox
from PIL import Image

from modules.theme import *
from modules.packages import open_packages
from modules.history import open_history
from modules.profile import open_profile


# ==========================================
# Project Paths
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

IMAGE_DIR = os.path.join(
    BASE_DIR,
    "assets",
    "images"
)


# ==========================================
# Navigation Functions
# ==========================================

def go_packages(app, place):

    app.destroy()

    open_packages(place)


def go_history():

    open_history()


def go_profile(app):

    app.destroy()

    open_profile()


def logout(app):

    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:

        app.destroy()

        from modules.login import open_login

        open_login()


# ==========================================
# Search Function
# ==========================================

def search_destination(search_box, app):

    destination = search_box.get().strip().lower()

    places = {

        "hunza": "Hunza Valley",
        "hunza valley": "Hunza Valley",

        "skardu": "Skardu",

        "murree": "Murree",

        "swat": "Swat"

    }

    if destination in places:

        app.destroy()

        open_packages(
            places[destination]
        )

    else:

        messagebox.showerror(
            "Not Found",
            "Destination not found!"
        )


# ==========================================
# Dashboard Window
# ==========================================

def open_dashboard():

    app = ctk.CTk()

    app.title("PakExplorer Pro") 

    app.geometry("1280x720")
    app.state("zoomed")

    app.resizable(True, True)

    app.configure(
        fg_color=BACKGROUND
    )
        # ==========================================
    # Header
    # ==========================================

    header = ctk.CTkFrame(
        app,
        height=75,
        fg_color=WHITE,
        corner_radius=0
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    # Left Side
    left_header = ctk.CTkFrame(
        header,
        fg_color="transparent"
    )
    left_header.pack(
        side="left",
        padx=20,
        pady=10
    )

    ctk.CTkLabel(
        left_header,
        text="🌍",
        font=("Segoe UI Emoji", 28)
    ).pack(side="left", padx=(0, 10))

    title_frame = ctk.CTkFrame(
        left_header,
        fg_color="transparent"
    )
    title_frame.pack(side="left")

    ctk.CTkLabel(
        title_frame,
        text="PakExplorer Pro",
        font=("Segoe UI", 24, "bold"),
        text_color=PRIMARY
    ).pack(anchor="w")

    ctk.CTkLabel(
        title_frame,
        text="Discover Pakistan",
        font=("Segoe UI", 12),
        text_color=SUBTEXT
    ).pack(anchor="w")

    # Right Side
    search_frame = ctk.CTkFrame(
        header,
        fg_color=LIGHT,
        corner_radius=18
    )
    search_frame.pack(
        side="right",
        padx=20,
        pady=15
    )

    search_box = ctk.CTkEntry(
        search_frame,
        width=220,
        height=34,
        placeholder_text="🔍 Search destination...",
        border_width=0,
        fg_color=WHITE
    )
    search_box.pack(
        side="left",
        padx=(8, 6),
        pady=5
    )

    search_box.bind(
        "<Return>",
        lambda event: search_destination(search_box, app)
    )

    ctk.CTkButton(
        search_frame,
        text="Search",
        width=80,
        height=34,
        corner_radius=10,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=lambda: search_destination(search_box, app)
    ).pack(
        side="left",
        padx=(0, 8)
    )
        # ==========================================
    # Hero Section
    # ==========================================

    hero = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )
    hero.pack(
        fill="x",
        padx=30,
        pady=(20, 15)
    )

    # -----------------------------
    # Left Hero
    # -----------------------------

    left = ctk.CTkFrame(
        hero,
        fg_color="transparent"
    )

    left.pack(
        side="left",
        fill="both",
        expand=True
    )

    ctk.CTkLabel(
        left,
        text="Explore Pakistan Like Never Before",
        font=("Segoe UI", 28, "bold"),
        text_color=PRIMARY
    ).pack(anchor="w")

    ctk.CTkLabel(
        left,
        text="Book luxury tours to Pakistan's most breathtaking destinations.",
        font=("Segoe UI", 15),
        text_color=SUBTEXT
    ).pack(
        anchor="w",
        pady=(8, 18)
    )

    ctk.CTkButton(
        left,
        text="Explore Packages",
        width=180,
        height=42,
        corner_radius=12,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=lambda: go_packages(app, "Hunza Valley")
    ).pack(anchor="w")


    # -----------------------------
    # Right Statistics Card
    # -----------------------------

    stats = ctk.CTkFrame(
        hero,
        width=290,
        height=150,
        fg_color=WHITE,
        corner_radius=18
    )

    stats.pack(side="right")

    stats.pack_propagate(False)

    ctk.CTkLabel(
        stats,
        text="Travel Statistics",
        font=("Segoe UI",18,"bold"),
        text_color=PRIMARY
    ).pack(pady=(15,10))

    ctk.CTkLabel(
        stats,
        text="🏔 4 Premium Destinations",
        font=("Segoe UI",14)
    ).pack(anchor="w", padx=20)

    ctk.CTkLabel(
        stats,
        text="⭐ 500+ Happy Travelers",
        font=("Segoe UI",14)
    ).pack(anchor="w", padx=20, pady=3)

    ctk.CTkLabel(
        stats,
        text="🚌 Luxury Transport",
        font=("Segoe UI",14)
    ).pack(anchor="w", padx=20)
        # ==========================================
    # Premium Destination Cards
    # ==========================================

    cards_frame = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )
    cards_frame.pack(
        fill="x",
        padx=25,
        pady=(5, 15)
    )

    destinations = [

        ("Hunza Valley", "5 Days", "Rs. 35,000", "hunza.png"),

        ("Skardu", "7 Days", "Rs. 45,000", "skardu.png"),

        ("Murree", "2 Days", "Rs. 15,000", "murree.png"),

        ("Swat", "3 Days", "Rs. 20,000", "swat.png")

    ]


    for place, days, price, image_name in destinations:

        image_path = os.path.join(
            IMAGE_DIR,
            image_name
        )

        image = ctk.CTkImage(
            light_image=Image.open(image_path),
            dark_image=Image.open(image_path),
            size=(210, 115)
        )

        card = ctk.CTkFrame(
            cards_frame,
            width=280,
            height=250,
            fg_color=WHITE,
            corner_radius=18
        )

        card.pack(
            side="left",
            padx=10
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            image=image,
            text=""
        ).pack(
            pady=(12, 8)
        )

        ctk.CTkLabel(
            card,
            text=place,
            font=("Segoe UI", 18, "bold"),
            text_color=PRIMARY
        ).pack()

        ctk.CTkLabel(
            card,
            text=days,
            font=("Segoe UI", 13),
            text_color=SUBTEXT
        ).pack()

        ctk.CTkLabel(
            card,
            text=price,
            font=("Segoe UI", 16, "bold"),
            text_color="#16A34A"
        ).pack(
            pady=(4, 8)
        )

        ctk.CTkButton(
            card,
            text="View Package",
            width=150,
            height=34,
            corner_radius=10,
            fg_color=SECONDARY,
            hover_color=BUTTON_HOVER,
            command=lambda p=place: go_packages(app, p)
        ).pack()
            # ==========================================
    # Bottom Navigation
    # ==========================================

    bottom = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )
    bottom.pack(
        pady=(5, 10)
    )

    ctk.CTkButton(
        bottom,
        text="📖 Booking History",
        width=180,
        height=40,
        corner_radius=10,
        font=("Segoe UI", 14, "bold"),
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=go_history
    ).pack(
        side="left",
        padx=8
    )
    

    ctk.CTkButton(
        bottom,
        text="👤 Profile",
        width=150,
        height=40,
        corner_radius=10,
        font=("Segoe UI", 14, "bold"),
        fg_color=SUCCESS,
        hover_color="#16A34A",
        command=lambda: go_profile(app)
    ).pack(
        side="left",
        padx=8
    )

    ctk.CTkButton(
        bottom,
        text="🚪 Logout",
        width=150,
        height=40,
        corner_radius=10,
        font=("Segoe UI", 14, "bold"),
        fg_color=DANGER,
        hover_color="#B91C1C",
        command=lambda: logout(app)
    ).pack(
        side="left",
        padx=8
    )


    # ==========================================
    # Footer
    # ==========================================

    footer = ctk.CTkLabel(
        app,
        text="© 2026 PakExplorer Pro • Discover Pakistan with Comfort & Luxury",
        font=("Segoe UI", 11),
        text_color=SUBTEXT
    )

    footer.pack(
        side="bottom",
        pady=(0, 8)
    )


    # ==========================================
    # Start Application
    # ==========================================

    app.mainloop()