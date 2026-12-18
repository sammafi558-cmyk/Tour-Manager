import customtkinter as ctk
from full_settings import *

class CustomMenu:
    def __init__(
        self,
        master,
        tearoff=0,
        bg="#252526",
        fg="#CCCCCC",
        activebackground="#094771",
        activeforeground="#FFFFFF",
        font=("Segoe UI", 10),
        **kwargs
    ):
        self.master = master
        self.bg = bg
        self.fg = fg
        self.activebackground = activebackground
        self.activeforeground = activeforeground
        self.font = font

        self.items = []
        self.window = None

    def add_command(self, label="", command=None, **kwargs):
        self.items.append({
            "type": "command",
            "label": label,
            "command": command
        })

    def add_separator(self, **kwargs):
        self.items.append({
            "type": "separator"
        })

    def post(self, x, y):
        self.close()

        self.window = ctk.CTkToplevel(self.master)
        self.window.overrideredirect(True)
        self.window.attributes("-topmost", True)

        self.window.configure(
            fg_color=self.bg
        )

        container = ctk.CTkFrame(
            self.window,
            fg_color=self.bg,
            corner_radius=6,
            border_width=2,
            border_color='#383838'
        )

        container.pack(
            fill="both",
            expand=True,
            padx=1,
            pady=1
        )

        for item in self.items:

            if item["type"] == "separator":

                separator = ctk.CTkFrame(
                    container,
                    height=1,
                    fg_color="#3A3A3A"
                )

                separator.pack(
                    fill="x",
                    padx=8,
                    pady=5
                )

            else:

                button = ctk.CTkButton(
                    container,
                    text=item["label"],
                    command=lambda cmd=item["command"]: self.execute(cmd),

                    height=32,
                    corner_radius=4,

                    fg_color="transparent",
                    hover_color=self.activebackground,

                    text_color=self.fg,

                    font=FONT14,

                    anchor="w"
                )

                button.pack(
                    fill="x",
                    padx=4,
                    pady=1
                )

        self.window.update_idletasks()

        width = 210
        height = self.window.winfo_reqheight()

        self.window.geometry(
            f"{width}x{height}+{x}+{y}"
        )

        self.master.bind(
            "<Button-1>",
            self._outside_click,
            add="+"
        )

    def execute(self, command):

        self.close()

        if command:
            command()

    def _outside_click(self, event):

        if self.window is None:
            return

        x = event.x_root
        y = event.y_root

        wx = self.window.winfo_rootx()
        wy = self.window.winfo_rooty()

        ww = self.window.winfo_width()
        wh = self.window.winfo_height()

        if not (
            wx <= x <= wx + ww
            and
            wy <= y <= wy + wh
        ):
            self.close()

    def close(self):

        if self.window:
            try:
                self.window.destroy()
            except:
                pass

            self.window = None