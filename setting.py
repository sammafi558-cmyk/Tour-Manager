import customtkinter as ctk
import messagebox
import database
from full_settings import *


class Setting():

    def create_backup(self):
        self.my_database.create_bc()

    def restore_backup(self):
        self.my_database.restor_bc()

    def delete_backup(self):
        self.my_database.reaset()


    def excel_passenger(self):
        self.my_database.excel_passenger()

    def excel_tour(self):
        self.my_database.excel_tour()

    def excel_buy(self):
        self.my_database.excel_buy()

    def __init__(self):
        self.master=None
    def create(self,master,home):
        self.master=master
        self.home=home
        self.messagebox = messagebox.CustomMessageBox(home)
        self.my_database = database.DB(home)
        self.my_database.clear()

        self.label_excel=ctk.CTkLabel(self.master,text='Excel',font=FONT30)

        self.btn_pass_excel=ctk.CTkButton(self.master,text='Passenger To Excel',width=250,command=self.excel_passenger)
        self.btn_tour_excel=ctk.CTkButton(self.master,text='Tour To Excel',width=250,command=self.excel_tour)
        self.btn_buy_excel =ctk.CTkButton(self.master,text='Buy To Excel',width=250,command=self.excel_buy)

        
        self.label_back=ctk.CTkLabel(self.master,text='Backup',font=FONT30)

        self.btn_create=ctk.CTkButton(self.master,text='Create Backup',width=250,command=self.create_backup)
        self.btn_restore=ctk.CTkButton(self.master,text='Restore Backup',width=250,command=self.restore_backup)
        self.btn_delete =ctk.CTkButton(self.master,text='Delete All',width=250,command=self.delete_backup)

        self.locate_widgets()

    def locate_widgets(self):
        self.label_excel.grid(row=0,column=0,padx=430,pady=20)
        self.btn_pass_excel.grid(row=1,column=0,sticky='w',padx=20,pady=20)
        self.btn_tour_excel.grid(row=1,column=0,padx=20,pady=20)
        self.btn_buy_excel.grid(row=1,column=0,sticky='e',padx=20,pady=20)

        self.label_back.grid(row=2,column=0,padx=430,pady=20)
        self.btn_create.grid(row=3,column=0,sticky='w',padx=20,pady=20)
        self.btn_restore.grid(row=3,column=0,padx=20,pady=20)
        self.btn_delete.grid(row=3,column=0,sticky='e',padx=20,pady=20)