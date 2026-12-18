import customtkinter as ctk
import messagebox
import database
from PIL import Image
from full_settings import *
import os
import sys
import requests
import threading
import json

# =========================================================
# Notification Settings
# =========================================================

# ---------------- Bale ----------------
# Put your Bale bot token here.
BALE_TOKEN  = '1851401917:4WRnrGT_eBK7bD1zBSt2nmkNSkglRzvrdI4'

# Chat ID is learned automatically when the manager sends /start.
BALE_ADMIN_CHAT_ID_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "bale_admin_chat_id.json"
)


def _load_bale_admin_chat_id():
    try:
        if os.path.exists(BALE_ADMIN_CHAT_ID_FILE):
            with open(BALE_ADMIN_CHAT_ID_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data.get("chat_id")
    except Exception as e:
        print(f"Bale chat ID load error: {e}")
    return None


def _save_bale_admin_chat_id(chat_id):
    try:
        with open(BALE_ADMIN_CHAT_ID_FILE, "w", encoding="utf-8") as file:
            json.dump({"chat_id": chat_id}, file)
    except Exception as e:
        print(f"Bale chat ID save error: {e}")


BALE_ADMIN_CHAT_ID = _load_bale_admin_chat_id()


def _send_bale_message(text):
    
    if not BALE_TOKEN or BALE_TOKEN == "YOUR_BALE_BOT_TOKEN":
        print("Bale notification skipped: BALE_TOKEN is not configured.")
        return

    if not BALE_ADMIN_CHAT_ID:
        print("Bale notification skipped: manager has not started the bot yet.")
        return

    try:
        url = f"https://tapi.bale.ai/bot{BALE_TOKEN}/sendMessage"
        response = requests.post(
            url,
            json={
                "chat_id": BALE_ADMIN_CHAT_ID,
                "text": text
            },
            timeout=15
        )

        if not response.ok:
            print(f"Bale notification error: {response.text}")

    except Exception as e:
        print(f"Bale notification error: {e}")


def send_login_notifications(username):
    _send_bale_message(
        f"Tour Manager Login \nUser: {username} \nStatus: Successful Login"
    )


def start_bale_admin_listener():
    
    global BALE_ADMIN_CHAT_ID

    if not BALE_TOKEN or BALE_TOKEN == "YOUR_BALE_BOT_TOKEN":
        print("Bale listener skipped: BALE_TOKEN is not configured.")
        return

    try:
        from bale import Bot

        bale_bot = Bot(token=BALE_TOKEN)

        @bale_bot.event
        async def on_message(message):
            global BALE_ADMIN_CHAT_ID

            try:
                chat_id = message.chat.id

                # Only the manager's first /start should register the chat.
                if str(message.content).strip().lower() == "/start":
                    BALE_ADMIN_CHAT_ID = chat_id
                    _save_bale_admin_chat_id(chat_id)

                    await message.reply("Tour Manager notification system connected successfully.")
            except Exception as e:
                print(f"Bale listener error: {e}")

        bale_bot.run()

    except Exception as e:
        print(f"Bale listener stopped: {e}")


def start_notification_services():
    
    thread = threading.Thread(
        target=start_bale_admin_listener,
        daemon=True
    )
    thread.start()

start_notification_services()


def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)




class Login():

    def username_validate(self, user):
        if str(user) == '':
            self.messagebox.show_error(
                'Error',
                'Username Cannot Be Empty'
            )
            return False

        if str(user).isspace():
            self.messagebox.show_error(
                'Error',
                'Username Cannot Be Empty'
            )
            return False

        return True

    def password_validate(self, passport):
        if str(passport) == '':
            self.messagebox.show_error(
                'Error',
                'Password Cannot Be Empty'
            )
            return False

        if str(passport).isspace():
            self.messagebox.show_error(
                'Error',
                'Password Cannot Be Empty'
            )
            return False

        if str(passport).isalpha():
            self.messagebox.show_error(
                'Error',
                'Password Must Contain At Least One Number'
            )
            return False

        if str(passport).isdigit():
            self.messagebox.show_error(
                'Error',
                'Password Must Contain At Least One Letter'
            )
            return False

        return True

    # =====================================================
    # Init
    # =====================================================

    def __init__(self, master, login_callback=None):

        self.logged_user = None
        self.login_callback = login_callback

        self.messagebox = messagebox.CustomMessageBox(master)

        self.master = master

        # ---------- Overlay ----------

        self.overlay = ctk.CTkFrame(
            master,
            fg_color=BACKGROUND,
            corner_radius=0
        )

        self.overlay.place(
            relwidth=1,
            relheight=1
        )

        # ---------- Card ----------

        self.card = ctk.CTkFrame(
            self.overlay,
            width=430,
            height=520,
            corner_radius=20
        )

        self.card.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        self.card.grid_propagate(False)

        self.card.grid_rowconfigure(
            0,
            weight=1
        )

        self.card.grid_columnconfigure(
            0,
            weight=1
        )

        # ---------- Content ----------

        self.content = ctk.CTkFrame(
            self.card,
            fg_color="transparent"
        )

        self.content.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=30,
            pady=30
        )

        self.content.grid_columnconfigure(
            0,
            weight=1
        )

        self.show_login()

    # =====================================================
    # Clear
    # =====================================================

    def clear(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # =====================================================
    # Show Password
    # =====================================================

    def show_pass(self, e=None):

        self.password.configure(show='')

        user = ctk.CTkImage(
            light_image=Image.open(
                resource_path(r'icons/hide(1).png')
            ),
            dark_image=Image.open(
                resource_path(r'icons/hide(1).png')
            ),
            size=(24, 24)
        )

        self.btn_hide.configure(
            image=user
        )

    # =====================================================
    # Hide Password
    # =====================================================

    def hide_pass(self, e=None):

        self.password.configure(show='•')

        user = ctk.CTkImage(
            light_image=Image.open(
                resource_path(r"icons\eye(1).png")
            ),
            dark_image=Image.open(
                resource_path(r"icons\eye(1).png")
            ),
            size=(24, 24)
        )

        self.btn_hide.configure(
            image=user
        )

    # =====================================================
    # Login UI
    # =====================================================

    def show_login(self):

        self.clear()

        title = ctk.CTkLabel(
            self.content,
            text="✈ Welcome",
            font=FONT28AUTH
        )

        title.grid(
            row=0,
            column=0,
            pady=(0, 10)
        )

        sub = ctk.CTkLabel(
            self.content,
            text="Login to continue"
        )

        sub.grid(
            row=1,
            column=0,
            pady=(0, 25)
        )

        self.username = ctk.CTkEntry(
            self.content,
            width=320,
            height=40,
            placeholder_text="Username"
        )

        self.username.grid(
            row=2,
            column=0,
            pady=8
        )

        self.Framepass = ctk.CTkFrame(
            self.content,
            width=320,
            height=40
        )

        self.password = ctk.CTkEntry(
            self.Framepass,
            width=280,
            height=40,
            placeholder_text="Password",
            show="•"
        )

        self.Framepass.grid(
            row=3,
            column=0,
            pady=8
        )

        self.password.grid(
            row=0,
            column=0
        )

        self.user_icon = ctk.CTkImage(
            light_image=Image.open(
                resource_path(r"icons\eye(1).png")
            ),
            dark_image=Image.open(
                resource_path(r"icons\eye(1).png")
            ),
            size=(24, 24)
        )

        self.btn_hide = ctk.CTkButton(
            self.Framepass,
            image=self.user_icon,
            text="",
            width=40,
            height=40,
            border_width=2,
            border_color="#555555",
            fg_color="#393939",
            font=FONT16
        )

        self.btn_hide.grid(
            row=0,
            column=1
        )

        self.btn_hide.bind(
            '<ButtonPress-1>',
            self.show_pass
        )

        self.btn_hide.bind(
            '<ButtonRelease-1>',
            self.hide_pass
        )

        login_btn = ctk.CTkButton(
            self.content,
            width=320,
            height=42,
            text="Login",
            command=self.login
        )

        login_btn.grid(
            row=5,
            column=0
        )
    # =====================================================
    # Login
    # =====================================================

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()

        if not self.username_validate(username):
            return

        if not self.password_validate(password):
            return

        self.my_database = database.DB(
            self.master
        )

        # ---------- Validate User ----------

        if self.my_database.validate_user(
            username,
            password
        ):

            self.messagebox.show_info(
                'Success',
                'Login Successful'
            )

            self.logged_user = username

            # =============================================
            # Send Bale Notification
            # =============================================
            threading.Thread(
                target=send_login_notifications,
                args=(username,),
                daemon=True
            ).start()

            # =============================================

            self.clear()

            self.destroy()

            if self.login_callback:
                self.login_callback(username)

            return username

        else:

            self.messagebox.show_error(
                'Error',
                'Your Password Or Username Is InCorrect'
            )

        return False

    # =====================================================
    # Full Name Validation
    # =====================================================

    def fullname_validates(self, Full):

        if str(Full) == '':
            self.messagebox.show_error(
                'Error',
                'Full Name Cannot Be Empty'
            )
            return False

        if str(Full).isspace():
            self.messagebox.show_error(
                'Error',
                'Full Name Cannot Be Empty'
            )
            return False

        if str(Full).count(' ') != 1:
            self.messagebox.show_error(
                'Error',
                'Full Name Must Have One Space'
            )
            return False

        return True

    # =====================================================
    # Username Validation
    # =====================================================

    def username_validates(self, user):

        if str(user) == '':
            self.messagebox.show_error(
                'Error',
                'Username Cannot Be Empty'
            )
            return False

        if str(user).isspace():
            self.messagebox.show_error(
                'Error',
                'Username Cannot Be Empty'
            )
            return False

        return True

    # =====================================================
    # Password Validation
    # =====================================================

    def password_validates(self, passport, confrim):

        if str(passport) == '':
            self.messagebox.show_error(
                'Error',
                'Password Cannot Be Empty'
            )
            return False

        if str(passport).isspace():
            self.messagebox.show_error(
                'Error',
                'Password Cannot Be Empty'
            )
            return False

        if str(passport).isalpha():
            self.messagebox.show_error(
                'Error',
                'Password Must Contain At Least One Number'
            )
            return False

        if str(passport).isdigit():
            self.messagebox.show_error(
                'Error',
                'Password Must Contain At Least One Letter'
            )
            return False

        if str(passport).isalnum():
            self.messagebox.show_error(
                'Error',
                'Password Must Contain At Least One Special Character'
            )
            return False

        if confrim != passport:
            self.messagebox.show_error(
                'Error',
                'Password Can\'t Be A Different By Confrim'
            )

        return True

    # =========================

#==========================
    # Destroy
    # =====================================================

    def destroy(self):

        self.overlay.destroy()