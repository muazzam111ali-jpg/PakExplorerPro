import customtkinter as ctk


def show_splash():

    splash = ctk.CTk()

    splash.geometry("900x500")
    splash.title("PakExplorer Pro")
    splash.resizable(False, False)

    splash.configure(fg_color="#0F172A")

    title = ctk.CTkLabel(
        splash,
        text="PakExplorer Pro",
        font=("Segoe UI", 42, "bold"),
        text_color="white"
    )

    title.pack(pady=(120, 15))

    subtitle = ctk.CTkLabel(
        splash,
        text="Discover the Beauty of Pakistan",
        font=("Segoe UI", 20),
        text_color="#CBD5E1"
    )

    subtitle.pack()

    progress = ctk.CTkProgressBar(
        splash,
        width=400
    )

    progress.pack(pady=60)

    progress.set(0)

    value = 0

    def loading():

        nonlocal value

        value += 0.02

        progress.set(value)

        if value < 1:

            splash.after(30, loading)

        else:

            splash.destroy()

            from modules.welcome import start_app

            start_app()

    loading()

    splash.mainloop()
