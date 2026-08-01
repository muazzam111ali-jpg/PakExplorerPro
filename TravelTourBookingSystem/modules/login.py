import customtkinter as ctk
from modules.theme import *
def login_success(app):

    app.destroy()

    from modules.dashboard import open_dashboard

    open_dashboard()

def open_login():

    app = ctk.CTk()

    app.title("PakExplorer Pro - Login")
    app.geometry("500x600")
    app.resizable(False, False)
    app.configure(fg_color=BACKGROUND)

    # Center Window
    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()

    x = int((screen_width - 500) / 2)
    y = int((screen_height - 600) / 2)

    app.geometry(f"500x600+{x}+{y}")

    title = ctk.CTkLabel(
        app,
        text="PakExplorer Pro",
        font=TITLE_FONT,
        text_color=PRIMARY
    )
    title.pack(pady=(40, 10))

    subtitle = ctk.CTkLabel(
        app,
        text="Login to Continue",
        font=SUBTITLE_FONT,
        text_color=SUBTEXT
    )
    subtitle.pack(pady=(0, 30))

    username = ctk.CTkEntry(
        app,
        width=320,
        height=45,
        placeholder_text="Username"
    )
    username.pack(pady=10)

    password = ctk.CTkEntry(
        app,
        width=320,
        height=45,
        placeholder_text="Password",
        show="*"
    )
    password.pack(pady=10)

    login_btn = ctk.CTkButton(
        app,
        text="Login",
        width=320,
        height=45,
        fg_color=SECONDARY,
        hover_color=BUTTON_HOVER,
        command=lambda: login_success(app)
    )
    login_btn.pack(pady=25)

    exit_btn = ctk.CTkButton(
        app,
        text="Exit",
        width=320,
        height=45,
        fg_color="#E5E7EB",
        text_color="black",
        command=app.destroy
    )
    exit_btn.pack()

    app.mainloop()