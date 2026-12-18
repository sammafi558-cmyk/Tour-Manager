import customtkinter as ctk
import messagebox
from full_settings import *
import database
import os
import sys
from PIL import Image

def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


class AccountSettings():
    def validate_username(self, username):
        if len(username) < 3:
            self.messagebox.show_error("Error", "Username must be at least 3 characters long.")
            return False
        if not username.isalnum():
            self.messagebox.show_error("Error", "Username can only contain letters and numbers.")
            return False
        return True
    def validate_password(self, password):
        if len(password) < 6:
            self.messagebox.show_error("Error", "Password must be at least 6 characters long.")
            return False
        if not any(char.isdigit() for char in password):
            self.messagebox.show_error("Error", "Password must contain at least one number.")
            return False
        if not any(char.isalpha() for char in password):
            self.messagebox.show_error("Error", "Password must contain at least one letter.")
            return False
        return True
    def validate_confirm_password(self, password, confirm_password):
        if password != confirm_password:
            self.messagebox.show_error("Error", "Passwords do not match.")
            return False
        return True
    def valid_all(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_entry.get()
        add_user = self.attribute_add.get()
        delete_user = self.attribute_delete.get()
        change_password = self.attribute_change_password.get()

        if not self.validate_username(username):
            return
        if not self.validate_password(password):
            return
        if not self.validate_confirm_password(password, confirm_password):
            return

        self.add_user_to_database(username, password, add_user, delete_user, change_password)
    def add_user_to_database(self, username, password, add_user, delete_user, change_password):

        try:
            self.my_database.add_user( username, password, add_user, delete_user, change_password)
            
        except Exception as e:
            self.messagebox.show_error("Error", f"Failed to add user: {str(e)}")

    def add_user(self):
        for i in self.master.winfo_children():
            i.destroy()

        frame=ctk.CTkFrame(self.master,height=500,corner_radius=14,fg_color=FRAME_COLOR,border_width=1,border_color="#383538")
        frame.grid(row=0,column=0,sticky='nsew',padx=35,pady=35)
        frame.grid_columnconfigure(0, weight=1)

        label=ctk.CTkLabel(frame,text='Add User',font=FONT30)
        label.grid(row=0,column=0,pady=(35,45))

        self.username_label=ctk.CTkLabel(frame,text='Username:',font=FONT16)
        self.username_label.grid(row=1,column=0,padx=(90,20),pady=18,sticky='w')

        self.username_entry=ctk.CTkEntry(frame,width=250,font=FONT16)
        self.username_entry.grid(row=1,column=0,padx=(20,90),pady=18,sticky='e')

        self.password_label=ctk.CTkLabel(frame,text='Password:',font=FONT16)
        self.password_label.grid(row=2,column=0,padx=(90,20),pady=18,sticky='w')

        self.password_entry=ctk.CTkEntry(frame,width=250,font=FONT16,show='•')
        self.password_entry.grid(row=2,column=0,padx=(20,90),pady=18,sticky='e')

        self.confirm_label=ctk.CTkLabel(frame,text='Confirm Password:',font=FONT16)
        self.confirm_label.grid(row=3,column=0,padx=(90,20),pady=18,sticky='w')

        self.confirm_entry=ctk.CTkEntry(frame,width=250,font=FONT16,show='•')
        self.confirm_entry.grid(row=3,column=0,padx=(20,90),pady=18,sticky='e')

        self.add_perrm_label=ctk.CTkLabel(frame,text='Access:',font=FONT16)
        self.add_perrm_label.grid(row=4,column=0,padx=(90,20),pady=(28,12),sticky='w')

        self.attribute_add = ctk.IntVar()
        self.attribute_delete = ctk.IntVar()
        self.attribute_change_password = ctk.IntVar()

        self.checkbox_add = ctk.CTkCheckBox(frame, text="Add User", variable=self.attribute_add, offvalue=0, onvalue=1)
        self.checkbox_del = ctk.CTkCheckBox(frame, text="Delete User", variable=self.attribute_delete, offvalue=0, onvalue=1)
        self.checkbox_change = ctk.CTkCheckBox(frame, text="Change Password", variable=self.attribute_change_password, offvalue=0, onvalue=1)

        self.checkbox_add.grid(row=5, column=0, pady=12,sticky='w', padx=(90,10))
        self.checkbox_del.grid(row=5, column=0, padx=10, pady=12)
        self.checkbox_change.grid(row=5, column=0, padx=(10,90), pady=12,sticky='e')

        btn_add=ctk.CTkButton(frame,text='Add User',width=320,font=FONT16,height=48,corner_radius=12,command=lambda: self.valid_all())
        btn_add.grid(row=8,column=0,padx=20,pady=(35,20),columnspan=2)

        btn_back=ctk.CTkButton(frame,text='Back',width=180,height=40,corner_radius=10,font=FONT16,
                               fg_color=BUTTON_COLOR_HOME_SIDE,command=lambda: self.create(self.master,self.home,self.username))
        btn_back.grid(row=9,column=0,padx=20,pady=(5,40),columnspan=2)

    def get_all_usernames(self):
        try:
            return self.my_database.get_all_usernames()
        except Exception as e:
            self.messagebox.show_error("Error", f"Failed to retrieve usernames: {str(e)}")
            return []

    def change_password(self):
        username = self.username_combo.get()
        new_password = self.password_entry_edit.get()
        confirm_password = self.confirm_entry_edit.get()

        if not self.validate_password(new_password):
            return
        if not self.validate_confirm_password(new_password, confirm_password):
            return

        try:
            self.my_database.change_password(username, new_password)
            self.messagebox.show_info("Success", "Password changed successfully.")
        except Exception as e:
            self.messagebox.show_error("Error", f"Failed to change password: {str(e)}")

    def edit_user_info(self):
        for i in self.master.winfo_children():
            i.destroy()

        frame=ctk.CTkFrame(self.master,height=500,corner_radius=14,fg_color=FRAME_COLOR,border_width=1,border_color="#383538")
        frame.grid(row=0,column=0,sticky='nsew',padx=35,pady=35)
        frame.grid_columnconfigure(0, weight=1)

        label=ctk.CTkLabel(frame,text='Edit User Info',font=FONT30)
        label.grid(row=0,column=0,pady=(35,45))

        self.username_label_edit=ctk.CTkLabel(frame,text='Username:',font=FONT16)
        self.username_label_edit.grid(row=1,column=0,padx=(90,20),pady=22,sticky='w')

        self.username_combo=ctk.CTkComboBox(frame,width=250,font=FONT16,values=self.my_database.get_all_usernames())
        self.username_combo.grid(row=1,column=0,padx=(20,90),pady=22,sticky='e')

        self.password_label_edit=ctk.CTkLabel(frame,text='New Password:',font=FONT16)
        self.password_label_edit.grid(row=2,column=0,padx=(90,20),pady=22,sticky='w')

        self.password_entry_edit=ctk.CTkEntry(frame,width=250,font=FONT16,show='•')
        self.password_entry_edit.grid(row=2,column=0,padx=(20,90),pady=22,sticky='e')

        self.confirm_label_edit=ctk.CTkLabel(frame,text='Confirm Password:',font=FONT16)
        self.confirm_label_edit.grid(row=3,column=0,padx=(90,20),pady=22,sticky='w')

        self.confirm_entry_edit=ctk.CTkEntry(frame,width=250,font=FONT16,show='•')
        self.confirm_entry_edit.grid(row=3,column=0,padx=(20,90),pady=22,sticky='e')

        btn_change=ctk.CTkButton(frame,text='Change Password',width=320,font=FONT16,height=48,corner_radius=12,command=lambda: self.change_password())
        btn_change.grid(row=4,column=0,padx=20,pady=(30,20),columnspan=2)

        btn_back=ctk.CTkButton(frame,text='Back',width=180,height=40,corner_radius=10,font=FONT16,
                               fg_color=BUTTON_COLOR_HOME_SIDE,command=lambda: self.create(self.master,self.home,self.username))
        btn_back.grid(row=5,column=0,padx=20,pady=(5,40),columnspan=2)

    def delete_user(self):
        for i in self.master.winfo_children():
            i.destroy()

        self.master.grid_rowconfigure(0, weight=1)
        self.master.grid_columnconfigure(0, weight=1)

        frame=ctk.CTkFrame(self.master,height=500,corner_radius=14,fg_color=FRAME_COLOR,border_width=1,border_color="#383538")
        frame.grid(row=0,column=0,sticky='nsew',padx=35,pady=35)
        frame.grid_columnconfigure(0, weight=1)

        label=ctk.CTkLabel(frame,text='Delete User',font=FONT30)
        label.grid(row=0,column=0,pady=(60,45))

        self.combobox_label=ctk.CTkLabel(frame,text='Select User:',font=FONT16)
        self.combobox_label.grid(row=1,column=0,padx=(90,20),pady=20,sticky='w')

        self.username_combo_delete=ctk.CTkComboBox(frame,width=250,font=FONT16,values=self.my_database.get_all_usernames())
        self.username_combo_delete.grid(row=1,column=0,padx=(20,90),pady=20,sticky='e')

        btn_delete=ctk.CTkButton(frame,text='Delete User',width=320,font=FONT16,height=48,corner_radius=12,
                                 command=lambda: self.delete_user_from_database())
        btn_delete.grid(row=2,column=0,padx=20,pady=(35,20),columnspan=2)


        btn_back=ctk.CTkButton(frame,text='Back',width=180,height=40,corner_radius=10,font=FONT16,
                               fg_color=BUTTON_COLOR_HOME_SIDE,command=lambda: self.create(self.master,self.home,self.username))
        btn_back.grid(row=3,column=0,padx=20,pady=(10,50),columnspan=2)
    def edit_user_info_clicked(self):
        permissions = self.my_database.get_user_permissions(self.username)
        if permissions and permissions[2]:  # Check if change_password permission is granted
            self.edit_user_info()
        else:
            self.messagebox.show_error("Permission Denied", "You do not have permission to change passwords.")
    def add_user_clicked(self):
        permissions = self.my_database.get_user_permissions(self.username)
        if permissions and permissions[0]:  # Check if add_user permission is granted
            self.add_user()
        else:
            self.messagebox.show_error("Permission Denied", "You do not have permission to add users.")
    def delete_user_clicked(self):
        permissions = self.my_database.get_user_permissions(self.username)
        if permissions and permissions[1]:  # Check if delete_user permission is granted
            self.delete_user()
        else:
            self.messagebox.show_error("Permission Denied", "You do not have permission to delete users.")

    def delete_user_from_database(self):
        username = self.username_combo_delete.get()
        if not username:
            self.messagebox.show_error("Error", "Please select a user to delete.")
            return
        try:
            self.my_database.delete_user(username)
            self.messagebox.show_info("Success", f"User '{username}' deleted successfully.")
            # Update the combobox values after deletion
            self.username_combo_delete.configure(values=self.my_database.get_all_usernames())
        except Exception as e:
            self.messagebox.show_error("Error", f"Failed to delete user: {str(e)}")

    def __init__(self):
        self.tabview=None
    def create(self,master,home,username):
        for i in master.winfo_children():
            i.destroy()
        self.master=master
        self.home=home
        self.username=username
        self.messagebox = messagebox.CustomMessageBox(home)
        self.my_database = database.DB(home)
        if self.tabview and self.tabview.winfo_exists():
            return
        self.master.grid_rowconfigure(0, weight=1)
        self.master.grid_columnconfigure(0, weight=1)

        self.label_account=ctk.CTkLabel(self.master,text='Account Settings',font=FONT30)

        self.btn_change_password=ctk.CTkButton(self.master,text='Edit User Info',width=260,height=48,corner_radius=12,font=FONT16,command=self.edit_user_info_clicked)
        self.btn_add_user=ctk.CTkButton(self.master,text='Add User',width=260,height=48,corner_radius=12,font=FONT16,command=self.add_user_clicked)
        self.btn_delete_user=ctk.CTkButton(self.master,text='Delete User',width=260,height=48,corner_radius=12,font=FONT16,command=self.delete_user_clicked)

        self.locate_widgets()
    def locate_widgets(self):

        self.label_account.grid(row=0,column=0,padx=20,pady=(60,45))
        self.btn_add_user.grid(row=1,column=0,sticky='w',padx=(80,20),pady=20)
        self.btn_change_password.grid(row=1,column=0,padx=20,pady=20)
        self.btn_delete_user.grid(row=1,column=0,sticky='e',padx=(20,80),pady=20)

