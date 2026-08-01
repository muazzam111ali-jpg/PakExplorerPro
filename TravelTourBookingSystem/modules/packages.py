import os
import customtkinter as ctk
from PIL import Image

from modules.theme import *
from modules.booking import open_booking


# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

IMAGE_DIR = os.path.join(
    BASE_DIR,
    "assets",
    "images"
)


# ==========================================================
# NAVIGATION
# ==========================================================

def go_booking(app, place):

    app.destroy()

    open_booking(place)


# ==========================================================
# PACKAGE DATABASE
# ==========================================================

packages = {

    "Hunza Valley": {

        "image": "hunza.png",

        "price": "Rs. 35,000",

        "days": "5 Days / 4 Nights",

        "hotel": "4 Star Luxury Hotel",

        "transport": "Luxury Air Conditioned Bus",

        "meals": "Breakfast + Dinner",

        "rating": "★★★★★ 4.9",

        "tagline": "Luxury Mountain Adventure",

        "description":
        "Explore the breathtaking beauty of Hunza Valley with luxury hotels, "
        "comfortable transport, experienced guides and unforgettable views.",

        "highlights": [

            "Altit Fort",
            "Baltit Fort",
            "Attabad Lake",
            "Passu Cones"

        ]

    },

    "Skardu": {

        "image": "skardu.png",

        "price": "Rs. 45,000",

        "days": "7 Days / 6 Nights",

        "hotel": "5 Star Resort",

        "transport": "Luxury Coach",

        "meals": "All Meals Included",

        "rating": "★★★★★ 5.0",

        "tagline": "Land of Mountains",

        "description":
        "Experience the majestic mountains of Skardu with luxury accommodation, "
        "beautiful lakes and breathtaking landscapes.",

        "highlights": [

            "Shangrila Resort",
            "Upper Kachura Lake",
            "Deosai Plains",
            "Cold Desert"

        ]

    },

    "Murree": {

        "image": "murree.png",

        "price": "Rs. 15,000",

        "days": "2 Days / 1 Night",

        "hotel": "3 Star Hotel",

        "transport": "Luxury AC Bus",

        "meals": "Breakfast Included",

        "rating": "★★★★☆ 4.5",

        "tagline": "Weekend Escape",

        "description":
        "Enjoy beautiful hills, chair lifts, cool weather and relaxing family vacations.",

        "highlights": [

            "Mall Road",
            "Patriata",
            "Chair Lift",
            "Pindi Point"

        ]

    },

    "Swat": {

        "image": "swat.png",

        "price": "Rs. 20,000",

        "days": "3 Days / 2 Nights",

        "hotel": "Deluxe Hotel",

        "transport": "Luxury Van",

        "meals": "Breakfast + Dinner",

        "rating": "★★★★☆ 4.8",

        "tagline": "The Switzerland of Pakistan",

        "description":
        "Discover rivers, valleys and green mountains with premium accommodation and safe transport.",

        "highlights": [

            "Kalam Valley",
            "Malam Jabba",
            "White Palace",
            "Bahrain"

        ]

    }

}


# ==========================================================
# MAIN WINDOW
# ==========================================================

def open_packages(place):

    data = packages[place]

    app = ctk.CTk()

    app.title(f"PakExplorer Pro - {place}")

    app.geometry("1280x720")
    app.state("zoomed")

    app.resizable(True, True)

    app.configure(fg_color=BACKGROUND)


    # ======================================================
    # HEADER
    # ======================================================

    header = ctk.CTkFrame(
        app,
        height=70,
        fg_color=WHITE,
        corner_radius=0
    )

    header.pack(fill="x")

    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="🌍 PakExplorer Pro",
        font=("Segoe UI",26,"bold"),
        text_color=PRIMARY
    ).pack(
        side="left",
        padx=25,
        pady=18
    )

    ctk.CTkLabel(
        header,
        text=f"Premium Tour Package • {place}",
        font=("Segoe UI",15),
        text_color=SUBTEXT
    ).pack(
        side="right",
        padx=25
    )


    # ======================================================
    # BODY
    # ======================================================

    body = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )

    body.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    body.grid_columnconfigure(0, weight=6)

    body.grid_columnconfigure(1, weight=4)

    body.grid_rowconfigure(0, weight=1)
        # ======================================================
    # LEFT PANEL
    # ======================================================

    left_panel = ctk.CTkFrame(
        body,
        fg_color=WHITE,
        corner_radius=20
    )

    left_panel.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=(0,15)
    )

    image_path = os.path.join(
        IMAGE_DIR,
        data["image"]
    )

    destination_image = ctk.CTkImage(
        light_image=Image.open(image_path),
        dark_image=Image.open(image_path),
        size=(640,300)
    )

    ctk.CTkLabel(
        left_panel,
        image=destination_image,
        text=""
    ).pack(
        pady=(20,15)
    )

    # ======================================================
    # DESTINATION INFO
    # ======================================================

    ctk.CTkLabel(
        left_panel,
        text=place,
        font=("Segoe UI",28,"bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=25
    )

    ctk.CTkLabel(
        left_panel,
        text=data["rating"],
        font=("Segoe UI",18),
        text_color="#F59E0B"
    ).pack(
        anchor="w",
        padx=25,
        pady=(4,0)
    )

    ctk.CTkLabel(
        left_panel,
        text=data["tagline"],
        font=("Segoe UI",17,"bold"),
        text_color=SECONDARY
    ).pack(
        anchor="w",
        padx=25,
        pady=(8,10)
    )

    ctk.CTkLabel(
        left_panel,
        text=data["description"],
        wraplength=600,
        justify="left",
        font=("Segoe UI",14),
        text_color=SUBTEXT
    ).pack(
        anchor="w",
        padx=25
    )

    # ======================================================
    # PACKAGE INCLUDES
    # ======================================================

    include_card = ctk.CTkFrame(
        left_panel,
        fg_color=BACKGROUND,
        corner_radius=15
    )

    include_card.pack(
        fill="x",
        padx=20,
        pady=(20,20)
    )

    ctk.CTkLabel(
        include_card,
        text="Package Includes",
        font=("Segoe UI",17,"bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=18,
        pady=(15,10)
    )

    includes = [

        "🏨 Premium Hotel Stay",
        "🚌 Luxury Transport",
        "🍽 Breakfast & Dinner",
        "🧑‍💼 Professional Tour Guide",
        "📸 Sightseeing",
        "🛡 Travel Insurance"

    ]

    for item in includes:

        ctk.CTkLabel(
            include_card,
            text=item,
            font=("Segoe UI",13),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=20,
            pady=3
        )
            # ======================================================
    # RIGHT PANEL
    # ======================================================

    right_panel = ctk.CTkFrame(
        body,
        fg_color=WHITE,
        corner_radius=20
    )

    right_panel.grid(
        row=0,
        column=1,
        sticky="nsew"
    )

    # ======================================================
    # SCROLLABLE CONTENT
    # ======================================================

    content = ctk.CTkScrollableFrame(
        right_panel,
        fg_color="transparent"
    )

    content.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=(15,0)
    )

    # ======================================================
    # PRICE CARD
    # ======================================================

    price_card = ctk.CTkFrame(
        content,
        fg_color="#ECFDF5",
        corner_radius=15
    )

    price_card.pack(
        fill="x",
        pady=(0,15)
    )

    ctk.CTkLabel(
        price_card,
        text="Package Price",
        font=("Segoe UI",15),
        text_color=SUBTEXT
    ).pack(pady=(15,5))

    ctk.CTkLabel(
        price_card,
        text=data["price"],
        font=("Segoe UI",28,"bold"),
        text_color=SUCCESS
    ).pack(pady=(0,15))

    # ======================================================
    # TOUR DETAILS
    # ======================================================

    details_card = ctk.CTkFrame(
        content,
        fg_color=BACKGROUND,
        corner_radius=15
    )

    details_card.pack(
        fill="x",
        pady=(0,15)
    )

    details = [

        ("🗓 Duration", data["days"]),
        ("🏨 Hotel", data["hotel"]),
        ("🚌 Transport", data["transport"]),
        ("🍽 Meals", data["meals"])

    ]

    for title, value in details:

        row = ctk.CTkFrame(
            details_card,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=15,
            pady=6
        )

        ctk.CTkLabel(
            row,
            text=title,
            width=120,
            anchor="w",
            font=("Segoe UI",13,"bold")
        ).pack(side="left")

        ctk.CTkLabel(
            row,
            text=value,
            anchor="w",
            font=("Segoe UI",13)
        ).pack(side="left")

    # ======================================================
    # TOUR HIGHLIGHTS
    # ======================================================

    highlight_card = ctk.CTkFrame(
        content,
        fg_color=BACKGROUND,
        corner_radius=15
    )

    highlight_card.pack(
        fill="x",
        pady=(0,15)
    )

    ctk.CTkLabel(
        highlight_card,
        text="Tour Highlights",
        font=("Segoe UI",16,"bold")
    ).pack(
        anchor="w",
        padx=15,
        pady=(15,10)
    )

    for item in data["highlights"]:

        ctk.CTkLabel(
            highlight_card,
            text="✔ " + item,
            font=("Segoe UI",13)
        ).pack(
            anchor="w",
            padx=20,
            pady=2
        )

    # ======================================================
    # WHY CHOOSE US
    # ======================================================

    why_card = ctk.CTkFrame(
        content,
        fg_color="#EFF6FF",
        corner_radius=15
    )

    why_card.pack(
        fill="x",
        pady=(0,15)
    )

    ctk.CTkLabel(
        why_card,
        text="Why Choose PakExplorer Pro?",
        font=("Segoe UI",15,"bold")
    ).pack(
        anchor="w",
        padx=15,
        pady=(15,10)
    )

    benefits = [

        "✓ Luxury Hotels",
        "✓ Professional Guides",
        "✓ Comfortable Transport",
        "✓ 24/7 Customer Support"

    ]

    for item in benefits:

        ctk.CTkLabel(
            why_card,
            text=item,
            font=("Segoe UI",13)
        ).pack(
            anchor="w",
            padx=20,
            pady=2
        )

    # ======================================================
    # BUTTON AREA
    # ======================================================

    button_frame = ctk.CTkFrame(
        right_panel,
        fg_color=WHITE,
        height=80
    )

    button_frame.pack(
        side="bottom",
        fill="x",
        padx=15,
        pady=15
    )

    button_frame.pack_propagate(False)

    back_btn = ctk.CTkButton(
        button_frame,
        text="⬅ Back",
        width=150,
        height=45,
        fg_color="#64748B",
        hover_color="#475569",
        command=app.destroy
    )

    back_btn.pack(
        side="left",
        padx=(10,5),
        pady=15
    )

    book_btn = ctk.CTkButton(
        button_frame,
        text="Book Now",
        width=180,
        height=45,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=lambda: go_booking(app, place)
    )

    book_btn.pack(
        side="right",
        padx=(5,10),
        pady=15
    )
        # ======================================================
    # FOOTER
    # ======================================================

    footer = ctk.CTkLabel(
        app,
        text="© 2026 PakExplorer Pro • Luxury Travel Experience",
        font=("Segoe UI", 12),
        text_color=SUBTEXT
    )

    footer.pack(
        side="bottom",
        pady=(0,10)
    )

    # ======================================================
    # START APPLICATION
    # ======================================================

    app.mainloop()


# ==========================================================
# TESTING
# ==========================================================

if __name__ == "__main__":

    open_packages("Hunza Valley")