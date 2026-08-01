import customtkinter as ctk
from datetime import datetime
import random

from modules.theme import *


def open_receipt(
    fullname,
    phone,
    email,
    destination,
    persons,
    payment_method
):

    app = ctk.CTk()

    app.title("PakExplorer Pro - Receipt")

    app.geometry("1000x700")
    app.state("zoomed")

    app.resizable(True, True)

    app.configure(fg_color=BACKGROUND)

    # ================= Prices =================

    prices = {
        "Hunza Valley": 35000,
        "Skardu": 45000,
        "Swat": 20000,
        "Murree": 15000
    }

    total = prices[destination] * int(persons)

    booking_id = "BK" + str(random.randint(1000, 9999))

    date_time = datetime.now().strftime("%d-%m-%Y   %I:%M %p")

    # ================= Header =================

    ctk.CTkLabel(
        app,
        text="Booking Receipt",
        font=TITLE_FONT,
        text_color=PRIMARY
    ).pack(pady=(25, 10))

    ctk.CTkLabel(
        app,
        text="Payment Successful ✅",
        font=("Segoe UI", 18, "bold"),
        text_color="green"
    ).pack()

    # ================= Card =================

    card = ctk.CTkFrame(
        app,
        width=650,
        height=500,
        fg_color=WHITE,
        corner_radius=20
    )

    card.pack(pady=30)

    card.pack_propagate(False)

    details = [

        f"Booking ID : {booking_id}",

        f"Customer Name : {fullname}",

        f"Phone : {phone}",

        f"Email : {email}",

        f"Destination : {destination}",

        f"Persons : {persons}",

        f"Payment Method : {payment_method}",

        f"Total Amount : Rs. {total:,}",

        f"Booking Date : {date_time}"

    ]

    for item in details:

        ctk.CTkLabel(
            card,
            text=item,
            font=("Segoe UI", 17),
            anchor="w"
        ).pack(anchor="w", padx=40, pady=10)

    ctk.CTkButton(
        card,
        text="Finish",
        width=220,
        height=45,
        fg_color=SUCCESS,
        command=app.destroy
    ).pack(pady=25)

    app.mainloop()
