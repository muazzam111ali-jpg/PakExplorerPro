import customtkinter as ctk
from tkinter import messagebox

from modules.theme import *
from modules.payment import open_payment


# ==========================================================
# BOOK TOUR
# ==========================================================



def book_tour(app, name, phone, email, selected_place, persons):

    fullname = name.get().strip()
    phone_no = phone.get().strip()
    email_id = email.get().strip()
    place = selected_place
    total_persons = persons.get().strip()

    if fullname == "" or phone_no == "" or email_id == "" or total_persons == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields."
        )
        return

    if not total_persons.isdigit():
        messagebox.showerror(
            "Error",
            "Number of persons must be numeric."
        )
        return

    # Save Booking
    with open("data/bookings.txt", "a", encoding="utf-8") as file:

        file.write(f"Name : {fullname}\n")
        file.write(f"Phone : {phone_no}\n")
        file.write(f"Email : {email_id}\n")
        file.write(f"Destination : {place}\n")
        file.write(f"Persons : {total_persons}\n")
        file.write("-" * 40 + "\n")

    # Debug
    print("\n========== BOOKING DATA ==========")
    print("FULL NAME =", fullname)
    print("PHONE =", phone_no)
    print("EMAIL =", email_id)
    print("DESTINATION =", repr(place))
    print("PERSONS =", total_persons)
    print("==================================\n")

    app.destroy()

    from modules.payment import open_payment

    open_payment(
        fullname,
        phone_no,
        email_id,
        place,
        total_persons
    )


# ==========================================================
# BOOKING WINDOW
# ==========================================================

def open_booking(place):

    app = ctk.CTk()

    app.title("PakExplorer Pro - Booking")

    WINDOW_WIDTH = 1250
    WINDOW_HEIGHT = 650
    app.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    app.state("zoomed")
    app.minsize(WINDOW_WIDTH, WINDOW_HEIGHT)
    app.resizable(True, True)

    app.configure(fg_color=BACKGROUND)

    # ======================================================
    # HEADER
    # ======================================================

    header = ctk.CTkFrame(
        app,
        height=80,
        fg_color=WHITE,
        corner_radius=0
    )

    header.pack(fill="x")
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="🌍 PakExplorer Pro",
        font=("Segoe UI", 28, "bold"),
        text_color=PRIMARY
    ).pack(
        side="left",
        padx=30
    )

    ctk.CTkLabel(
        header,
        text="Premium Tour Booking",
        font=("Segoe UI", 18),
        text_color=SUBTEXT
    ).pack(
        side="right",
        padx=30
    )

    # ======================================================
    # MAIN BODY
    # ======================================================

    body = ctk.CTkFrame(
        app,
        fg_color="transparent"
    )

    body.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(20, 10)
    )

    body.grid_rowconfigure(0, weight=1)
    body.grid_columnconfigure(0, weight=7)
    body.grid_columnconfigure(1, weight=3)

    # ======================================================
    # LEFT PANEL
    # ======================================================

    left_panel = ctk.CTkFrame(
        body,
        fg_color=WHITE,
        corner_radius=18
    )

    left_panel.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=(0, 15)
    )

    # Scrollable Form

    left_content = ctk.CTkScrollableFrame(
        left_panel,
        fg_color="transparent",
        corner_radius=0
    )

    left_content.pack(
        fill="both",
        expand=True,
        padx=18,
        pady=18
    )

    # ======================================================
    # RIGHT PANEL
    # ======================================================

    right_panel = ctk.CTkFrame(
        body,
        fg_color=WHITE,
        corner_radius=18
    )

    right_panel.grid(
        row=0,
        column=1,
        sticky="nsew"
    )

    right_content = ctk.CTkScrollableFrame(
        right_panel,
        fg_color="transparent",
        corner_radius=0
    )

    right_content.pack(
        fill="both",
        expand=True,
        padx=18,
        pady=18
    )
        # ======================================================
    # LEFT PANEL TITLE
    # ======================================================

    ctk.CTkLabel(
        left_content,
        text="Book Your Tour",
        font=("Segoe UI", 30, "bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=10,
        pady=(5, 5)
    )

    ctk.CTkLabel(
        left_content,
        text="Fill in your booking details below.",
        font=("Segoe UI", 15),
        text_color=SUBTEXT
    ).pack(
        anchor="w",
        padx=10,
        pady=(0, 20)
    )

    # ======================================================
    # FORM CARD
    # ======================================================

    form = ctk.CTkFrame(
        left_content,
        fg_color=BACKGROUND,
        corner_radius=18
    )

    form.pack(
        fill="x",
        padx=5,
        pady=(0, 15)
    )

    # ======================================================
    # FULL NAME
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Full Name",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    name = ctk.CTkEntry(
        form,
        height=42,
        font=("Segoe UI", 14),
        placeholder_text="Enter your full name"
    )

    name.pack(
        fill="x",
        padx=20
    )

    # ======================================================
    # PHONE
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Phone Number",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(14, 5)
    )

    phone = ctk.CTkEntry(
        form,
        height=42,
        font=("Segoe UI", 14),
        placeholder_text="03XXXXXXXXX"
    )

    phone.pack(
        fill="x",
        padx=20
    )

    # ======================================================
    # EMAIL
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Email Address",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(14, 5)
    )

    email = ctk.CTkEntry(
        form,
        height=42,
        font=("Segoe UI", 14),
        placeholder_text="example@gmail.com"
    )

    email.pack(
        fill="x",
        padx=20
    )

    # ======================================================
    # DESTINATION
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Destination",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(14, 5)
    )

    destination = ctk.CTkComboBox(
        form,
        height=42,
        values=[
            "Hunza Valley",
            "Skardu",
            "Swat",
            "Murree"
        ],
        state="disabled"
    )

    destination.pack(
        fill="x",
        padx=20
    )

    destination.set(place)

    # ======================================================
    # PERSONS
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Number of Persons",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(14, 5)
    )

    persons = ctk.CTkEntry(
        form,
        height=42,
        font=("Segoe UI", 14),
        placeholder_text="Enter number of persons"
    )

    persons.pack(
        fill="x",
        padx=20
    )

    # ======================================================
    # SPECIAL REQUEST
    # ======================================================

    ctk.CTkLabel(
        form,
        text="Special Request (Optional)",
        font=("Segoe UI", 15, "bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=(14, 5)
    )

    special_request = ctk.CTkTextbox(
        form,
        height=90,
        font=("Segoe UI", 13)
    )

    special_request.pack(
        fill="x",
        padx=20,
        pady=(0, 20)
    )
        # ======================================================
    # BOOKING SUMMARY CARD
    # ======================================================

    summary_card = ctk.CTkFrame(
        right_content,
        fg_color="#EFF6FF",
        corner_radius=18
    )

    summary_card.pack(
        fill="x",
        pady=(0,18)
    )

    ctk.CTkLabel(
        summary_card,
        text="Booking Summary",
        font=("Segoe UI",20,"bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=20,
        pady=(18,15)
    )

    summary_data = [

        ("Destination", place),
        ("Package", "Premium Tour"),
        ("Duration", "5 Days / 4 Nights"),
        ("Hotel", "Luxury Hotel"),
        ("Transport", "Luxury Transport"),
        ("Meals", "Breakfast & Dinner")

    ]

    for title, value in summary_data:

        row = ctk.CTkFrame(
            summary_card,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=20,
            pady=6
        )

        ctk.CTkLabel(
            row,
            text=title,
            width=120,
            anchor="w",
            font=("Segoe UI",14,"bold")
        ).pack(side="left")

        ctk.CTkLabel(
            row,
            text=value,
            anchor="w",
            font=("Segoe UI",14),
            text_color=TEXT
        ).pack(side="left")

    # ======================================================
    # PACKAGE INCLUDES
    # ======================================================

    package_card = ctk.CTkFrame(
        right_content,
        fg_color=BACKGROUND,
        corner_radius=18
    )

    package_card.pack(
        fill="x",
        pady=(0,18)
    )

    ctk.CTkLabel(
        package_card,
        text="Package Includes",
        font=("Segoe UI",18,"bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=18,
        pady=(18,12)
    )

    package_items = [

        "🏨 Luxury Hotel Stay",
        "🚌 Comfortable Transport",
        "🍽 Breakfast & Dinner",
        "🧑‍💼 Professional Tour Guide",
        "📸 Sightseeing",
        "🛡 Travel Insurance"

    ]

    for item in package_items:

        ctk.CTkLabel(
            package_card,
            text=item,
            font=("Segoe UI",14),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=22,
            pady=3
        )

    # ======================================================
    # WHY BOOK WITH US
    # ======================================================

    why_card = ctk.CTkFrame(
        right_content,
        fg_color=BACKGROUND,
        corner_radius=18
    )

    why_card.pack(
        fill="x",
        pady=(0,18)
    )

    ctk.CTkLabel(
        why_card,
        text="Why Choose PakExplorer Pro?",
        font=("Segoe UI",18,"bold"),
        text_color=PRIMARY
    ).pack(
        anchor="w",
        padx=18,
        pady=(18,12)
    )

    benefits = [

        "✓ Premium Hotels",
        "✓ Luxury Transport",
        "✓ Professional Tour Guide",
        "✓ Breakfast & Dinner Included",
        "✓ Secure Online Booking",
        "✓ 24/7 Customer Support"

    ]

    for item in benefits:

        ctk.CTkLabel(
            why_card,
            text=item,
            font=("Segoe UI",14),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=22,
            pady=3
        )

    # ======================================================
    # IMPORTANT NOTICE
    # ======================================================

    notice = ctk.CTkFrame(
        right_content,
        fg_color="#FEF3C7",
        corner_radius=16
    )

    notice.pack(
        fill="x",
        pady=(0,20)
    )

    ctk.CTkLabel(
        notice,
        text="Important",
        font=("Segoe UI",17,"bold"),
        text_color="#92400E"
    ).pack(
        anchor="w",
        padx=18,
        pady=(16,8)
    )

    ctk.CTkLabel(
        notice,
        text="Please verify your information before proceeding to payment.\nAfter payment your booking will be confirmed.",
        justify="left",
        wraplength=300,
        font=("Segoe UI",13),
        text_color="#92400E"
    ).pack(
        anchor="w",
        padx=18,
        pady=(0,16)
    )
        # ======================================================
    # BOTTOM BUTTON BAR
    # ======================================================

    bottom_bar = ctk.CTkFrame(
        app,
        height=80,
        fg_color=WHITE,
        corner_radius=0
    )

    bottom_bar.pack(
        fill="x",
        side="bottom"
    )

    bottom_bar.pack_propagate(False)

    # ---------------- BACK BUTTON ----------------

    back_btn = ctk.CTkButton(
        bottom_bar,
        text="← Back",
        width=170,
        height=46,
        font=("Segoe UI", 15, "bold"),
        fg_color="#E5E7EB",
        hover_color="#D1D5DB",
        text_color=PRIMARY,
        command=app.destroy
    )

    back_btn.pack(
        side="left",
        padx=30,
        pady=17
    )

    # ---------------- PAYMENT BUTTON ----------------

    payment_btn = ctk.CTkButton(
        bottom_bar,
        text="Continue To Payment  →",
        width=260,
        height=46,
        font=("Segoe UI", 15, "bold"),
        fg_color=SECONDARY,
        hover_color=PRIMARY,
        text_color="white",
        command=lambda: book_tour(
            app,
            name,
            phone,
            email,
            place,
            persons
        )
    )

    payment_btn.pack(
        side="right",
        padx=30,
        pady=17
    )

    # ======================================================
    # START WINDOW
    # ======================================================

    app.mainloop()