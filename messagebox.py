import customtkinter as ctk


class CustomMessageBox:

    def __init__(self, master):
        self.master = master
        self.result = False

    def _show(
        self,
        title,
        message,
        icon,
        color,
        question=False
    ):

        self.result = False

        WIDTH = 440
        HEIGHT = 190

        window = ctk.CTkToplevel(self.master)
        window.title(title)
        window.resizable(False, False)

        self.master.update_idletasks()

        window.screen_width = self.master.winfo_screenwidth()
        window.screen_height = self.master.winfo_screenheight()
        window.geometry(f'440x190+{window.screen_width // 2 - 153}+{window.screen_height // 2 - 80}')

        window.transient(self.master)
        window.grab_set()
        window.focus_force()

        def close(value=False):
            self.result = value
            window.grab_release()
            window.destroy()

        window.protocol(
            "WM_DELETE_WINDOW",
            lambda: close(False)
        )

        root = ctk.CTkFrame(
            window,
            corner_radius=15
        )

        root.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        body = ctk.CTkFrame(
            root,
            fg_color="transparent"
        )

        body.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(15, 8)
        )

        icon_label = ctk.CTkLabel(
            body,
            text=icon,
            text_color=color,
            font=("Segoe UI Emoji", 50),
            width=60
        )

        icon_label.pack(
            side="left",
            padx=(5, 15)
        )

        text_label = ctk.CTkLabel(
            body,
            text=message,
            justify="left",
            anchor="w",
            wraplength=285,
            font=("Segoe UI", 15)
        )

        text_label.pack(
            side="left",
            fill="both",
            expand=True
        )

        buttons = ctk.CTkFrame(
            root,
            fg_color="transparent"
        )

        buttons.pack(
            pady=(0, 12)
        )
        def yes():
            close(True)

        def no():
            close(False)

        window.bind("<Escape>", lambda e: no())

        if question:
            window.bind("<Return>", lambda e: yes())
        else:
            window.bind("<Return>", lambda e: no())

        if question:

            yes_button = ctk.CTkButton(
                buttons,
                text="Yes",
                width=115,
                height=36,
                corner_radius=10,
                command=yes
            )

            yes_button.pack(
                side="left",
                padx=6
            )

            no_button = ctk.CTkButton(
                buttons,
                text="No",
                width=115,
                height=36,
                corner_radius=10,
                fg_color=("gray75", "gray28"),
                hover_color=("gray65", "gray35"),
                command=no
            )

            no_button.pack(
                side="left",
                padx=6
            )

            yes_button.focus()

        else:

            ok_button = ctk.CTkButton(
                buttons,
                text="OK",
                width=120,
                height=36,
                corner_radius=10,
                command=no
            )

            ok_button.pack()

            ok_button.focus()

        window.wait_window()

        return self.result

    def show_error(self, title, message):
        return self._show(
            title,
            message,
            "❌",
            "#ff4d4f"
        )

    def show_warning(self, title, message):
        return self._show(
            title,
            message,
            "⚠️",
            "#ffb000"
        )
    def show_info(self, title, message):
        return self._show(
            title,
            message,
            "ℹ",
            "#3b82f6"
        )

    def show_success(self, title, message):
        return self._show(
            title,
            message,
            "✔",
            "#22c55e"
        )

    def ask_yes_no(self, title, message):
        return self._show(
            title,
            message,
            "❓",
            "#3b82f6",
            True
        )

    # ---------- توابع کمکی ----------

    @staticmethod
    def show(master, title, message):
        return CustomMessageBox(master).show_info(
            title,
            message
        )

    @staticmethod
    def error(master, title, message):
        return CustomMessageBox(master).show_error(
            title,
            message
        )

    @staticmethod
    def warning(master, title, message):
        return CustomMessageBox(master).show_warning(
            title,
            message
        )

    @staticmethod
    def success(master, title, message):
        return CustomMessageBox(master).show_success(
            title,
            message
        )

    @staticmethod
    def question(master, title, message):
        return CustomMessageBox(master).ask_yes_no(
            title,
            message
        )