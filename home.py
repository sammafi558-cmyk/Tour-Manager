import datetime
from full_settings import *
import messagebox
import customtkinter as ctk
from PIL import Image 
from passenger import Passenger
import database
from login import Login
from tour import Tour
from buy import Buy
from setting import Setting
from account_settings import AccountSettings
import os
import sys
import tkinter as tk
from menu import CustomMenu

def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')
class Home(ctk.CTk):

    def show_menu(self):
        menu=CustomMenu(self)
        menu.add_separator()
        menu.add_separator()
        menu.add_command(label='About Me',command=self.about_me)
        menu.add_separator()
        menu.add_command(label='Account Settings',command=self.account_settings)
        menu.add_separator()
        menu.add_command(label='Settings',command=self.settings_open)
        menu.add_separator()
        menu.add_command(label='Logout',command=self.logout)
        menu.post(self.btn_menu.winfo_rootx()-210,self.btn_menu.winfo_rooty()+100)

    def menu_clicked(self):
        self.select_button(self.btn_menu)
        self.show_menu()

    def logout(self):
        for widget in self.winfo_children():
            widget.grid_forget()        
        self.auth = Login(self, self.login_success)
        
    def about_me(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        import customtkinter as ctk

        about_text = """Tour Manager v1.0

        A modern tour management application designed to simplify
        passenger, tour, booking, and travel information management.

        Built with Python & CustomTkinter
        Database: MySQL

        Developer: Sam Mafi
        © 2026 Tour Manager
        """

        label = ctk.CTkLabel(
            self.content_frame,
            text=about_text,
            font=FONT15,
            justify="left",
            anchor="w").grid(row=0,column=0,padx=10,pady=10,sticky='w')

    def account_settings(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        account=AccountSettings()
        account.create(self.content_frame,self,self.username)


        
    def exit_clicked(self):
        if self.messagebox.ask_yes_no("Exit","Are You Sure You Want To Exit?"):
            self.destroy()

    def passenger_clicked(self):
        
            self.select_button(self.btn_passenger)
            self.passenger_open()

    def tour_clicked(self):
            self.select_button(self.btn_tour)
            self.tour_open()
 
    def buy_clicked(self):
            self.select_button(self.btn_buy)
            self.buy_open()
    
    def select_button(self, button):
        self.btn_passenger.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        self.btn_tour.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        self.btn_buy.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        #self.btn_setting.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        self.btn_exit.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        self.btn_menu.configure(fg_color=BUTTON_COLOR_HOME_SIDE)
        button.configure(fg_color="#002F61")

    def tour_open(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.tour=Tour()
        self.tour.create(self.content_frame,self)
    
    def buy_open(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.buys=Buy()
        self.buys.create(self.content_frame,self)


    
    def settings_open(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        setting=Setting()
        setting.create(self.content_frame,self)

    def passenger_open(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.passengers=Passenger()
        self.passengers.create(self.content_frame,self)   
    def update_clock(self):

        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        self.clock_label.configure(text=f'{current_time}\n{self.date()}')

        self.after(1000, self.update_clock)
    def date(self):
        current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        return current_date
    def login_success(self, username):
        self.username = username
        self.name.configure(text=f'Tour Manager   |   {self.username}')
    def __init__(self):
        super().__init__()
        self.title('Home Page')
        self.screen_width = self.winfo_screenwidth()
        self.screen_height = self.winfo_screenheight()
        self.geometry(f'1050x750+{self.screen_width // 2 - 525}+{self.screen_height // 2 - 400}')
        self.configure(fg_color=BACKGROUND)
        self.resizable(False,False)
        self.messagebox = messagebox.CustomMessageBox(self)
        self.protocol('WM_DELETE_WINDOW',self.exit_clicked)
        self.create_loading_screen()
        self.after(10000, self.check_system)
        self.mainloop()

    def check_system(self):
        try:
            self.loading_text.configure(text='Checking connection...')
            self.update_idletasks()

            import socket

            online = False

            try:
                socket.create_connection(("1.1.1.1", 53), timeout=1)
                online = True
            except Exception:
                online = False

            if online:
                self.loading_text.configure(text='Connection OK')
            else:
                self.loading_text.configure(text='Offline Mode')
                self.update_idletasks()

                self.messagebox.show_error(
                    "Offline Mode",
                    "Internet connection is not available.\n\nThe application will now close."
                )

                self.destroy()
                return

            self.update_idletasks()

            self.loading_text.configure(text='Checking database...')
            self.update_idletasks()

            self.my_database = database.DB(self)
            self.my_database.create_admin_user()

            self.loading_text.configure(text='Checking application...')
            self.update_idletasks()

            self.create_widgets()
            self.locate_widgets()

            self.loading_text.configure(text='Ready')
            self.update_idletasks()

            self.loading_bar.stop()
            self.loading_frame.destroy()

            self.auth=Login(self, self.login_success)

        except Exception as e:
            self.loading_bar.stop()

            if hasattr(self, 'loading_frame'):
                self.loading_frame.destroy()

            self.messagebox.showerror(
                "Startup Error",
                f"An error occurred while starting the application:\n\n{e}"
            )

    def create_loading_screen(self):
        self.loading_frame = ctk.CTkFrame(
            self,
            fg_color=BACKGROUND,
            corner_radius=0
        )
        self.loading_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.loading_title = ctk.CTkLabel(
            self.loading_frame,
            text='Tour Manager',
            font=FONT20,
            text_color='white'
        )
        self.loading_title.place(relx=0.5, rely=0.40, anchor='center')

        self.loading_text = ctk.CTkLabel(
            self.loading_frame,
            text='Loading...',
            font=FONT15,
            text_color='#A9A9A9'
        )
        self.loading_text.place(relx=0.5, rely=0.47, anchor='center')

        self.loading_bar = ctk.CTkProgressBar(
            self.loading_frame,
            width=260,
            height=8,
            corner_radius=5,
            fg_color=FRAME_COLOR,
            progress_color="#025CBD"
        )
        self.loading_bar.place(relx=0.5, rely=0.54, anchor='center')
        self.loading_bar.set(0)
        self.loading_bar.start()

        self.update_idletasks()

    def create_widgets(self):
        self.sidebar=ctk.CTkFrame(self,corner_radius=8,width=65,fg_color=FRAME_COLOR,border_width=1,border_color="#383838")
        self.content_frame=ctk.CTkScrollableFrame(self,corner_radius=5,fg_color=FRAME_COLOR,border_width=1,border_color='#383838')
        self.header_frame=ctk.CTkFrame(self,corner_radius=8,fg_color=FRAME_COLOR,border_width=1,border_color='#383838',height=55)

        self.name=ctk.CTkLabel(self.header_frame,text=f'Tour Manager',font=FONT20,corner_radius=8)
    
        self.clock_label=ctk.CTkLabel(self.header_frame,text='',font=FONT15,corner_radius=8)
        self.clock_label.grid(row=0,column=1,padx=10,pady=10,sticky='e')
        self.update_clock()

        self.menu_icon = ctk.CTkImage(
            light_image=Image.open(resource_path(r"icons/menu(1).png")),
            dark_image=Image.open(resource_path(r"icons/menu(1).png")),
            size=(24, 24))

        self.btn_menu = ctk.CTkButton(
            self.header_frame,
            image=self.menu_icon,
            text="",
            width=60,
            height=60,
            fg_color=BUTTON_COLOR_HOME_SIDE,
            font=FONT16,
            command=self.menu_clicked)
        
        self.user_icon = ctk.CTkImage(
            light_image=Image.open(resource_path(r"icons/user(1).png")),
            dark_image=Image.open(resource_path(r"icons/user(1).png")),
            size=(24, 24))

        self.btn_passenger = ctk.CTkButton(
            self.sidebar,
            image=self.user_icon,
            text="",
            width=60,
            height=60,
            fg_color=BUTTON_COLOR_HOME_SIDE,
            font=FONT16,
            command=self.passenger_clicked)
         
        self.tour_icon = ctk.CTkImage(
            light_image=Image.open(resource_path(r"icons/airplane(1).png")),
            dark_image=Image.open(resource_path(r"icons/airplane(1).png")),
            size=(24, 24))

        self.btn_tour = ctk.CTkButton(
            self.sidebar,
            image=self.tour_icon,
            text="",
            width=60,
            height=60,
            fg_color=BUTTON_COLOR_HOME_SIDE,
            font=FONT16,
            command=self.tour_clicked)
         
        self.buy_icon = ctk.CTkImage(
            light_image=Image.open(resource_path(r"icons/money(1).png")),
            dark_image=Image.open(resource_path(r"icons/money(1).png")),
            size=(24, 24))

        self.btn_buy = ctk.CTkButton(
            self.sidebar,
            image=self.buy_icon,
            text="",
            width=60,
            height=60,
            fg_color=BUTTON_COLOR_HOME_SIDE,
            font=FONT16,
            command=self.buy_clicked) 
       
        self.exit_icon = ctk.CTkImage(
            light_image=Image.open(resource_path(r"icons/exit(1).png")),
            dark_image=Image.open(resource_path(r"icons/exit(1).png")),
            size=(24, 24))

        self.btn_exit = ctk.CTkButton(
            self.sidebar,
            image=self.exit_icon,
            text="",
            width=60,
            height=60,
            fg_color=BUTTON_COLOR_HOME_SIDE,
            font=FONT16,
            command=self.exit_clicked) 
        
        #self.setting_icon = ctk.CTkImage(
        #    light_image=Image.open(resource_path(r"icons/settings(1).png")),
        #    dark_image=Image.open(resource_path(r"icons/settings(1).png")),
        #    size=(24, 24))
#
        #self.btn_setting = ctk.CTkButton(
        #    self.sidebar,
        #    image=self.setting_icon,
        #    text="",
        #    width=60,
        #    height=60,
        #    fg_color=BUTTON_COLOR_HOME_SIDE,
        #    font=FONT16,
        #    command=self.setting_clicked) 
        


    def locate_widgets(self):
        self.grid_rowconfigure(1,weight=1)
        self.grid_columnconfigure(1,weight=1)
        self.header_frame.grid(row=0,column=0,columnspan=2,sticky='ew')
        self.name.grid(row=0,column=0,padx=10,pady=10,sticky='w')
        self.sidebar.grid(row=1,column=0,sticky='wns')
        self.content_frame.grid(row=1,column=1,sticky='news')
        self.btn_menu.grid(row=0,column=4,padx=(610,0),pady=5,sticky='e')
        self.btn_passenger.grid(row=1,column=0,padx=3,pady=5)
        self.btn_tour.grid(row=2,column=0,padx=3,pady=5)
        self.btn_buy.grid(row=3,column=0,padx=3,pady=5)
        #self.btn_setting.grid(row=4,column=0,padx=3,pady=5)
        self.btn_exit.grid(row=5,column=0,padx=3,pady=5)
