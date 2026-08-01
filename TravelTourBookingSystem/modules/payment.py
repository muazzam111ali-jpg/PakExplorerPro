import customtkinter as ctk
from tkinter import messagebox
from modules.theme import *


def pay_now(
    app,
    payment_method,
    fullname,
    phone,
    email,
    destination,
    persons
):

    method = payment_method.get()

    if method == "":
        messagebox.showerror(
            "Error",
            "Please select a payment method."
        )
        return

    messagebox.showinfo(
        "Payment Successful",
        f"Your payment via {method} was successful."
    )

    app.destroy()

    from modules.receipt import open_receipt

    open_receipt(
        fullname,
        phone,
        email,
        destination,
        persons,
        method
    )


def open_payment(
    fullname,
    phone,
    email,
    destination,
    persons
):

    app = ctk.CTk()

    app.title("PakExplorer Pro - Payment")

    app.geometry("1000x650")
    app.state("zoomed")

    app.resizable(True, True)

    app.configure(fg_color=BACKGROUND)

    # ================= Header =================

    title = ctk.CTkLabel(
        app,
        text="Payment",
        font=TITLE_FONT,
        text_color=PRIMARY
    )

    title.pack(pady=(30,10))

    subtitle = ctk.CTkLabel(
        app,
        text="Select your preferred payment method",
        font=SUBTITLE_FONT,
        text_color=SUBTEXT
    )

    subtitle.pack()

    # ================= Card =================

    card = ctk.CTkFrame(
        app,
        width=600,
        height=450,
        fg_color=WHITE,
        corner_radius=20
    )

    card.pack(pady=40)

    card.pack_propagate(False)

    payment_method = ctk.StringVar(value="")

    ctk.CTkLabel(
        card,
        text="Payment Methods",
        font=("Segoe UI",22,"bold")
    ).pack(pady=(30,25))

    ctk.CTkRadioButton(
        card,
        text="💳 Credit / Debit Card",
        variable=payment_method,
        value="Credit / Debit Card"
    ).pack(anchor="w", padx=60, pady=10)

    ctk.CTkRadioButton(
        card,
        text="📱 JazzCash",
        variable=payment_method,
        value="JazzCash"
    ).pack(anchor="w", padx=60, pady=10)

    ctk.CTkRadioButton(
        card,
        text="📲 EasyPaisa",
        variable=payment_method,
        value="EasyPaisa"
    ).pack(anchor="w", padx=60, pady=10)

    ctk.CTkRadioButton(
        card,
        text="💵 Cash On Arrival",
        variable=payment_method,
        value="Cash On Arrival"
    ).pack(anchor="w", padx=60, pady=10)

    ctk.CTkButton(
        card,
        text="Pay Now",
        width=240,
        height=45,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=lambda: pay_now(
            app,
            payment_method,
            fullname,
            phone,
            email,
            destination,
            persons
        )
    ).pack(pady=40)

    app.mainloop()