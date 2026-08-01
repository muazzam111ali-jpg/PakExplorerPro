import customtkinter as ctk
from modules.theme import *


def open_history():

    app = ctk.CTk()

    app.title("PakExplorer Pro - Booking History")

    app.geometry("1000x700")

    app.resizable(False, False)

    app.configure(fg_color=BACKGROUND)

    # ================= Header =================

    ctk.CTkLabel(
        app,
        text="Booking History",
        font=TITLE_FONT,
        text_color=PRIMARY
    ).pack(pady=(20, 10))

    # ================= Scrollable Frame =================

    container = ctk.CTkScrollableFrame(
        app,
        width=900,
        height=560,
        fg_color=WHITE
    )

    container.pack(pady=20)

    # ================= Read File =================

    try:

        with open("data/bookings.txt", "r", encoding="utf-8") as file:

            data = file.read().strip()

        if data == "":

            ctk.CTkLabel(
                container,
                text="No Booking History Found",
                font=("Segoe UI", 18, "bold")
            ).pack(pady=30)

        else:

            bookings = data.split("----------------------------------------")

            for booking in bookings:

                booking = booking.strip()

                if booking == "":
                    continue

                card = ctk.CTkFrame(
                    container,
                    corner_radius=15,
                    fg_color="#F8FAFC"
                )

                card.pack(fill="x", padx=15, pady=10)

                ctk.CTkLabel(
                    card,
                    text=booking,
                    justify="left",
                    anchor="w",
                    font=("Consolas", 14)
                ).pack(anchor="w", padx=20, pady=15)

    except FileNotFoundError:

        ctk.CTkLabel(
            container,
            text="No bookings.txt file found.",
            font=("Segoe UI", 18, "bold"),
            text_color="red"
        ).pack(pady=30)

    # ================= Close Button =================

    ctk.CTkButton(
        app,
        text="Close",
        width=180,
        command=app.destroy
    ).pack(pady=15)

    app.mainloop()
