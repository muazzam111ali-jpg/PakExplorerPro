import customtkinter as ctk
from modules.theme import *


# ==========================================================
# OPEN LOGIN
# ==========================================================

def open_login_window(app):
    app.destroy()

    from modules.login import open_login
    open_login()


# ==========================================================
# START APP
# ==========================================================

def start_app():

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()

    app.title("PakExplorer Pro")

    # Window
    app.geometry("1400x800")
    app.state("zoomed")
    app.minsize(1200, 700)
    app.resizable(True,True)

    app.configure(fg_color="#EEF5FF")

    # ======================================================
    # MAIN CONTAINER
    # ======================================================

    container = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )
    container.pack(fill="both", expand=True)

    container.grid_rowconfigure(0, weight=1)
    container.grid_columnconfigure(0, weight=7)
    container.grid_columnconfigure(1, weight=3)

    # ======================================================
    # LEFT HERO PANEL
    # ======================================================

    left = ctk.CTkFrame(
        container,
        fg_color="#0F172A",
        corner_radius=0
    )

    left.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    hero = ctk.CTkFrame(
        left,
        fg_color="transparent"
    )

    hero.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    ctk.CTkLabel(
        hero,
        text="🌍",
        font=("Segoe UI Emoji",72)
    ).pack(pady=(0,20))

    ctk.CTkLabel(
        hero,
        text="Welcome to\nPakExplorer Pro",
        font=("Segoe UI",42,"bold"),
        text_color="white",
        justify="center"
    ).pack()

    ctk.CTkLabel(
        hero,
        text="Premium Pakistan Tour Booking System",
        font=("Segoe UI",20),
        text_color="#CBD5E1"
    ).pack(pady=(18,15))

    ctk.CTkLabel(
        hero,
        text=
        "Explore the breathtaking beauty of Pakistan\n"
        "with luxury hotels, premium transport,\n"
        "professional tour guides and unforgettable memories.",
        justify="center",
        font=("Segoe UI",16),
        text_color="#94A3B8"
    ).pack(pady=(0,35))

    # ======================================================
    # STATISTICS
    # ======================================================

    stats = ctk.CTkFrame(
        hero,
        fg_color="#1E293B",
        corner_radius=20
    )

    stats.pack(pady=20)

    stat_data = [

        ("🏔","4\nDestinations"),
        ("😊","500+\nTravelers"),
        ("🚌","Luxury\nTransport")

    ]

    for icon, text in stat_data:

        box = ctk.CTkFrame(
            stats,
            fg_color="transparent"
        )

        box.pack(
            side="left",
            padx=35,
            pady=20
        )

        ctk.CTkLabel(
            box,
            text=icon,
            font=("Segoe UI Emoji",34)
        ).pack()

        ctk.CTkLabel(
            box,
            text=text,
            font=("Segoe UI",13,"bold"),
            text_color="white",
            justify="center"
        ).pack(pady=5)

    ctk.CTkLabel(
        left,
        text="© 2026 PakExplorer Pro",
        font=("Segoe UI",12),
        text_color="#64748B"
    ).pack(
        side="bottom",
        pady=18
    )
        # ======================================================
    # RIGHT PANEL
    # ======================================================

    right = ctk.CTkFrame(
        container,
        fg_color="#F8FAFC",
        corner_radius=0
    )

    right.grid(
        row=0,
        column=1,
        sticky="nsew"
    )

    # ======================================================
    # LOGIN CARD
    # ======================================================

    card = ctk.CTkFrame(
        right,
        width=390,
        height=540,
        fg_color="white",
        corner_radius=25,
        border_width=1,
        border_color="#E2E8F0"
    )

    card.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    # ---------------- Logo ----------------

    ctk.CTkLabel(
        card,
        text="🌍",
        font=("Segoe UI Emoji", 50)
    ).pack(pady=(35,10))

    # ---------------- Title ----------------

    ctk.CTkLabel(
        card,
        text="PakExplorer Pro",
        font=("Segoe UI",30,"bold"),
        text_color=PRIMARY
    ).pack()

    # ---------------- Subtitle ----------------

    ctk.CTkLabel(
        card,
        text="Discover Pakistan Like Never Before",
        font=("Segoe UI",15),
        text_color=SUBTEXT
    ).pack(pady=(8,25))

    # ---------------- Description ----------------

    ctk.CTkLabel(
        card,
        text=
        "Book luxury trips in minutes.\n"
        "Fast • Secure • Reliable",
        justify="center",
        font=("Segoe UI",15),
        text_color="#64748B"
    ).pack()

    # ======================================================
    # FEATURES
    # ======================================================

    feature_box = ctk.CTkFrame(
        card,
        fg_color="#F8FAFC",
        corner_radius=15
    )

    feature_box.pack(
        fill="x",
        padx=30,
        pady=30
    )

    features = [
        "✔ Premium Hotels",
        "✔ Luxury Transport",
        "✔ Professional Guides",
        "✔ Secure Booking"
    ]

    for item in features:

        ctk.CTkLabel(
            feature_box,
            text=item,
            anchor="w",
            font=("Segoe UI",14),
            text_color="#334155"
        ).pack(
            anchor="w",
            padx=20,
            pady=6
        )

    # ======================================================
    # BUTTONS
    # ======================================================

    start_btn = ctk.CTkButton(
        card,
        text="Start Journey",
        width=280,
        height=52,
        corner_radius=15,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        font=("Segoe UI",17,"bold"),
        command=lambda: open_login_window(app)
    )

    start_btn.pack(pady=(10,15))

    exit_btn = ctk.CTkButton(
        card,
        text="Exit",
        width=280,
        height=52,
        corner_radius=15,
        fg_color="#E5E7EB",
        hover_color="#D1D5DB",
        text_color="black",
        font=("Segoe UI",17,"bold"),
        command=app.destroy
    )

    exit_btn.pack()
        # ======================================================
    # FOOTER
    # ======================================================

    ctk.CTkLabel(
        card,
        text="Safe • Fast • Trusted",
        font=("Segoe UI",13),
        text_color="#94A3B8"
    ).pack(
        side="bottom",
        pady=(0,20)
    )

    version = ctk.CTkLabel(
        right,
        text="Version 1.0 • Python Project",
        font=("Segoe UI",11),
        text_color="#94A3B8"
    )

    version.pack(
        side="bottom",
        pady=15
    )

    # ======================================================
    # START APPLICATION
    # ======================================================

    app.mainloop()


# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":
    start_app()