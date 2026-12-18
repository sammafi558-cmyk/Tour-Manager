import customtkinter as ctk
import messagebox
import database
from ctkspinbox import CTkSpinbox
import datetime
from tksheet import Sheet
from full_settings import *

class Tour():

    def delete(self):
        if self.messagebox.ask_yes_no('Question','Are Your Sure To Delete Tour?'):
            self.my_database.delete_tour(int(self.tour_id_entry_search.get()))
            self.update_tree()
            return True
        else:
            return False

    def disabled(self):
        self.entry_duration_day_deleteedit.configure(state='disabled')
        self.entry_price_deleteedit.configure(state='disabled')
        self.entry_title_deleteedit.configure(state='disabled')
        self.destination_combobox_deleteedit.configure(state='disabled')
        self.departure_combobox_deleteedit.configure(state='disabled')
        self.spin_capacity_deleteedit.configure(state='disabled')
        self.spin_min_required_deleteedit.configure(state='disabled')
        self.entry_start_tour_de.configure(state='disabled')
    
    def edits(self):
        if self.messagebox.ask_yes_no('Question','Are You Sure To Edit This Informations?'):
            self.tour_id_ed = int(self.entry_id_tour_deleteedit.get())
            self.result_db=self.my_database.get_all_tours(self.tour_id_ed)
            self.status=self.result_db[11]
            self.duration_day_ed = self.entry_duration_day_deleteedit.get()
            self.price_ed = int(self.entry_price_deleteedit.get())
            self.title_ed = self.entry_title_deleteedit.get()
            self.departure_ed = self.departure_var_deleteedit.get()
            self.destination_ed = self.destination_var_deleteedit.get()
            self.capacity_ed = int(self.spin_capacity_value_deleteedit.get())
            self.min_required_ed = int(self.spin_min_required_value_deleteedit.get())
            self.start_tour_ed = self.start_ed
            self.finish_tour_ed = self.entry_finish_tour_de.get()
            #self, tit, dep, des, dur, pri, capa, min_e, tour_id, start, finish, status
            if self.my_database.edit_tour(self.title_ed, self.departure_ed, self.destination_ed,
                self.duration_day_ed, self.price_ed, self.capacity_ed, self.min_required_ed,
                int(self.tour_id_entry_search.get()),self.start_tour_ed,self.finish_tour_ed,self.status):
                self.btn_save_de.configure(state='disabled')
                self.btn_delete_de.configure(state='normal')
                self.disabled()
                self.my_database.validate_status()
                self.update_tree()
    
    def duration_validates(self,day):
        day=str(day)
        if len(day)==0:
            self.messagebox.show_error('Validate Error','Your Duration Day Is Empty')
        elif not day.isdigit()==True:
            self.messagebox.show_error('Validate Error','Your Duration Day Is Not Fill With Number')
        elif day.isspace()==True:
            self.messagebox.show_error('Validate Error','You Fill The Duration Day With Space')    
        elif ' ' in day:
            self.messagebox.show_error('Validate Error','Dont Use The Space In Duration Day ')
        elif int(day)>99 or int(day)<1:
            self.messagebox.show_error('Validate Error','Enter The Number (99 > number,1 < number) in Duration Day')
        else:
            return True


    def combobox_validates(self):
        if self.departure_var_deleteedit.get()=='':
            self.messagebox.show_error('Validate Error','Your Departure Is Empty.')
            return False
        elif self.destination_var_deleteedit.get()=='':
            self.messagebox.show_error('Validate Error','Your Destination Is Empty.')
            return False
        else:
            return True

    
    def price_validates(self):
        price = self.entry_price_deleteedit.get().strip()

        if not price:
            self.messagebox.show_error('Validate Error', 'Your Price Is Empty')
            return False

        if ' ' in price:
            self.messagebox.show_error('Validate Error', 'Dont Use Space In Price')
            return False

        if not price.isdigit():
            self.messagebox.show_error('Validate Error', 'Dont Use Letter In Price')
            return False

        if int(price) < 5_000_000:
            self.messagebox.show_error('Validate Error', 'Dont Enter Price Under 5_000_000')
            return False
        if int(price) <= 0:
            self.messagebox.show_error('Validate Error', 'Dont Enter Price Under 0 Or 0')
            return False

        return True
    
    def calculate_date_De(self):
        try:
            add_date_de = int(self.entry_duration_day_deleteedit.get())
            self.start_ed = self.entry_start_tour_de.get()

            date_start = datetime.datetime.strptime(self.start_ed, '%Y-%m-%d')

            date_finish = date_start + datetime.timedelta(days=add_date_de)

            self.entry_finish_tour_de.delete(0,'end')

            self.entry_finish_tour_de.configure(state='normal')
            self.entry_finish_tour_de.delete(0,'end')
            self.entry_finish_tour_de.insert(0, date_finish.strftime('%Y-%m-%d'))
            self.entry_finish_tour_de.configure(state='disabled')

            return True

        except Exception as e:
            self.messagebox.show_error('Error', f'Error: {e}')
            return False

    def date_validate_de(self):
        start = self.entry_start_tour_de.get()

        if len(start) != 10:
            self.messagebox.show_error('Validate Error','Enter The Correct Date In Start Date: YYYY-MM-DD')
            return False

        try:
            now = datetime.datetime.today()
            self.date = datetime.datetime.strptime(start, '%Y-%m-%d')

            if now > self.date:
                self.messagebox.show_error('Validate Error','Your Date Cannot Be In Past')
                return False

            return True

        except Exception as e:
            self.messagebox.show_error('Validate Error', f'Error: {e}')
            return False

    def validate_update(self):
        if not self.price_validates():
            return  
        if not self.title_validate(self.entry_title_deleteedit.get()):
            return
        if not self.combobox_validates():
            return  
        if not self.duration_validates(self.entry_duration_day_deleteedit.get()):
            return
        if not self.date_validate_de():
            return
        if not self.calculate_date_De():
            return  
      
       
        a = self.title_validate(self.entry_title_deleteedit.get())
        b = self.combobox_validates()
        c = self.duration_validate(self.entry_duration_day_deleteedit.get())
        e = self.price_validates()
        f = self.date_validate_de() 
        g = self.calculate_date_De()

        if a==True and b==True and c==True and e==True and f==True and g==True:
            self.edits()
        else:
            self.messagebox.show_error('Error','Cant Edit Your Informations')
   
    def normal(self):

        self.entry_duration_day_deleteedit.configure(state='normal',text_color='#fff')
        self.entry_price_deleteedit.configure(state='normal',text_color='#fff')
        self.entry_title_deleteedit.configure(state='normal',text_color='#fff')
        self.destination_combobox_deleteedit.configure(state='normal',text_color='#fff')
        self.departure_combobox_deleteedit.configure(state='normal',text_color='#fff')
        self.spin_capacity_deleteedit.configure(state='readonly')
        self.spin_min_required_deleteedit.configure(state='readonly')
        self.entry_start_tour_de.configure(state='normal',text_color='#fff')

        self.btn_delete_de.configure(state='disabled')
        self.btn_save_de.configure(state='normal')

    def get_tour_values_ed(self):
        capacity2 = int(self.spin_capacity_value_deleteedit.get())
        min_required2 = int(self.spin_min_required_value_deleteedit.get())

        if min_required2 >= capacity2:
            new_min_required2 = max(1, capacity2)
            self.spin_min_required_value_deleteedit.set(str(new_min_required2))
            return False

    def update_destination_combobox_deleteedit(self, event=None):
        selected_departure = self.departure_var_deleteedit.get()

        self.destination_combobox_deleteedit["values"] = [
            city for city in self.all_location
            if city != selected_departure
        ]

        if self.destination_var_deleteedit.get() == selected_departure:
            self.destination_var_deleteedit.set('')

    def update_departure_combobox_deleteedit(self, event=None):
        selected_destination = self.destination_var_deleteedit.get()

        self.departure_combobox_deleteedit["values"] = [
            city for city in self.all_location
            if city != selected_destination
        ]

        if self.departure_var_deleteedit.get() == selected_destination:
            self.departure_var_deleteedit.set('')
    
    def edit_date_validate(self):
        try:
            start = self.entry_start_tour_de.get()
            now = datetime.datetime.today()
            self.date = datetime.datetime.strptime(start, '%Y-%m-%d')

            if now > self.date:
                self.messagebox.show_error('Validate Error','Your Tour Start Date Has Already Passed. You Cannot Edit This.')
                return False
            else:
                return True

        except Exception as e:
            self.messagebox.show_error('Validate Error', f'Error: {e}')
            return False

    def get_value_id_tour(self):
        self.tour_id = self.tour_id_entry_search.get()
        self.result_tour_id = self.my_database.show_data_id_tour(self.tour_id)

        if not self.result_tour_id:
            self.messagebox.show_error('Show Error', 'Your Tour Id Is InCorrect')
        else:
            self.departure_combobox_deleteedit.configure(state='normal')
            self.departure_combobox_deleteedit.set('')
            self.departure_combobox_deleteedit.set(self.result_tour_id[0][2])
            self.departure_var_deleteedit.set(self.result_tour_id[0][2])
            self.departure_combobox_deleteedit.configure(state='disabled')

            self.destination_combobox_deleteedit.configure(state='normal')
            self.destination_combobox_deleteedit.set('')
            self.destination_combobox_deleteedit.set(self.result_tour_id[0][3])
            self.destination_combobox_deleteedit.configure(state='disabled')

            self.spin_capacity_deleteedit.configure(state='normal')
            self.spin_capacity_value_deleteedit.set(self.result_tour_id[0][6])
            self.spin_capacity_deleteedit.configure(state='disabled')

            self.spin_min_required_deleteedit.configure(state='normal')
            self.spin_min_required_value_deleteedit.set(self.result_tour_id[0][7])
            self.spin_min_required_deleteedit.configure(state='disabled')

            self.entry_id_tour_deleteedit.configure(state='normal')
            self.entry_id_tour_deleteedit.delete(0, 'end')
            self.entry_id_tour_deleteedit.insert(0, self.result_tour_id[0][0])
            self.entry_id_tour_deleteedit.configure(state='disabled')

            self.entry_title_deleteedit.configure(state='normal')
            self.entry_title_deleteedit.delete(0, 'end')
            self.entry_title_deleteedit.insert(0, self.result_tour_id[0][1])
            self.entry_title_deleteedit.configure(state='disabled')

            self.entry_price_deleteedit.configure(state='normal')
            self.entry_price_deleteedit.delete(0, 'end')
            self.entry_price_deleteedit.insert(0, self.result_tour_id[0][5])
            self.entry_price_deleteedit.configure(state='disabled')

            self.entry_duration_day_deleteedit.configure(state='normal')
            self.entry_duration_day_deleteedit.delete(0, 'end')
            self.entry_duration_day_deleteedit.insert(0, self.result_tour_id[0][4])
            self.entry_duration_day_deleteedit.configure(state='disabled')

            self.entry_start_tour_de.configure(state='normal')
            self.entry_start_tour_de.delete(0,'end')
            self.entry_start_tour_de.insert(0,self.result_tour_id[0][8])
            self.entry_start_tour_de.configure(state='disabled')
            
            self.entry_finish_tour_de.configure(state='normal')
            self.entry_finish_tour_de.delete(0,'end')
            self.entry_finish_tour_de.insert(0,self.result_tour_id[0][9])
            self.entry_finish_tour_de.configure(state='disabled')

            self.btn_delete_de.configure(state='normal')
            if self.edit_date_validate():
                self.btn_edit_de.configure(state='normal')
            else:
                self.btn_edit_de.configure(state='disabled')


    def clear(self):
        if self.messagebox.ask_yes_no('Question', 'Are You Sure To Clear All Filds'):
            self.entry_id_tour.delete(0, 'end')
            self.entry_duration_day.delete(0, 'end')
            self.entry_title.delete(0, 'end')
            self.entry_price.delete(0, 'end')
            self.entry_start_tour.delete(0, 'end')
            self.entry_duration_day.configure(placeholder_text='Enter The Duration Day')
            self.entry_title.configure(placeholder_text='Enter the Title')
            self.entry_price.configure(placeholder_text='Enter The Price')
            self.entry_start_tour.configure(placeholder_text='YYYY-MM-DD')
            self.entry_finish_tour.configure(state='normal')
            self.entry_finish_tour.delete(0, 'end')
            self.entry_finish_tour.insert(0,'YYYY-MM-DD')
            self.entry_finish_tour.configure(state='disabled')


            self.spin_capacity_value.set(5)
            self.spin_min_required_value.set(1)
            self.departure_var_de.set('')
            self.destination_var_de.set('')
            self.entry_title.focus_set()

    def show_next_tour_id(self):
        self.next_id = self.my_database.get_next_tour_id()

        self.entry_id_tour.configure(state="normal")
        self.entry_id_tour.delete(0, 'end')
        self.entry_id_tour.insert(0, str(self.next_id))
        self.entry_id_tour.configure(state="disabled")
    
    def save(self):
        if self.messagebox.ask_yes_no('Question','Are Your Sure To Save This Tour?'):
            self.show_next_tour_id()
            self.tour_id = self.entry_id_tour.get()
            self.duration_day = self.entry_duration_day.get()
            self.price = self.entry_price.get()
            self.title = self.entry_title.get()
            self.departure = self.departure_var_de.get()
            self.destination = self.destination_var_de.get()
            self.capacity = self.spin_capacity_value.get()
            self.min_required = self.spin_min_required_value.get()
            self.start_tour = self.start
            self.finish_tour = self.entry_finish_tour.get()
            now=datetime.datetime.now()
            time=now.strftime('%H:%M:%S')
            date=now.strftime('%Y:%m:%d')
            msg=f'{date} - {time}'
            
            if self.my_database.save_data_tour(self.title, self.departure, self.destination,
                self.duration_day, self.price, self.capacity, self.min_required, self.start_tour, self.finish_tour,msg):
                self.show_next_tour_id()
                self.my_database.validate_status()
                self.update_tree()

            self.clear()
   
    def title_validate(self,tit):
        if len(str(tit))==0:
            self.messagebox.show_error('Validate Error','Your Title Is Empty')
            return False
        elif str(tit).isspace():
            self.messagebox.show_error('Validate Error','Cannot Contain Title With Only Space')
            return False
        else:
            return True 
               
    def duration_validate(self,day):
        day=str(day)
        if len(day)==0:
            self.messagebox.show_error('Validate Error','Your Duration Day Is Empty')
        elif not day.isdigit()==True:
            self.messagebox.show_error('Validate Error','Your Duration Day Is Not Fill With Number')
        elif day.isspace()==True:
            self.messagebox.show_error('Validate Error','You Fill The Duration Day With Space')    
        elif ' ' in day:
            self.messagebox.show_error('Validate Error','Dont Use The Space In Duration Day ')
        elif int(day)>99 or int(day)<1:
            self.messagebox.show_error('Validate Error','Enter The Number (99 > number,1 < number) in Duration Day')
        else:
            return True

    def price_validate(self):
        price = self.entry_price.get().strip()

        if not price:
            self.messagebox.show_error('Validate Error', 'Your Price Is Empty')
            return False

        if ' ' in price:
            self.messagebox.show_error('Validate Error', 'Dont Use Space In Price')
            return False

        if not price.isdigit():
            self.messagebox.show_error('Validate Error', 'Dont Use Letter In Price')
            return False

        if int(price) < 5_000_000:
            self.messagebox.show_error('Validate Error', 'Dont Enter Price Under 5_000_000')
            return False

        return True
    
    def date_validate(self):
        start = self.entry_start_tour.get()

        if len(start) != 10:
            self.messagebox.show_error('Validate Error','Enter The Correct Date In Start Date: YYYY-MM-DD')
            return False

        try:
            now = datetime.datetime.today()
            self.date = datetime.datetime.strptime(start, '%Y-%m-%d')

            if now > self.date:
                self.messagebox.show_error('Validate Error','The Departure Date Cannot Be In The Past')
                return False

            return True

        except Exception as e:
            self.messagebox.show_error('Validate Error', f'Error: {e}')
            return False

    def calculate_date(self):
        try:
            add_date = int(self.entry_duration_day.get())
            self.start = self.entry_start_tour.get()

            date_start = datetime.datetime.strptime(self.start, '%Y-%m-%d')

            date_finish = date_start + datetime.timedelta(days=add_date)

            self.entry_finish_tour.delete(0,'end')

            self.entry_finish_tour.configure(state='normal')
            self.entry_finish_tour.delete(0,'end')
            self.entry_finish_tour.insert(0, date_finish.strftime('%Y-%m-%d'))
            self.entry_finish_tour.configure(state='disabled')

            return True

        except Exception as e:
            self.messagebox.show_error('Error', f'Error: {e}')
            return False

    def combobox_validate(self):
        if self.departure_var_de.get()=='':
            self.messagebox.show_error('Validate Error','Your Departure Is Empty.')
            return False
        elif self.destination_var_de.get()=='':
            self.messagebox.show_error('Validate Error','Your Destination Is Empty.')
            return False
        else:
            return True


    def validates(self):
        
        if not self.title_validate(self.entry_title.get()):
            return
        if not self.combobox_validate():
            return  
        if not self.duration_validate(self.entry_duration_day.get()):
            return  
        if not self.price_validate():
            return  
        if not self.date_validate():
            return
        if not self.calculate_date():
            return
      
       
        a = self.title_validate(self.entry_title.get())
        b = self.combobox_validate()
        c = self.duration_validate(self.entry_duration_day.get())
        d = self.price_validate()
        e = self.date_validate()
        f = self.calculate_date()

        if a == True and b==True and c==True and d==True and e==True and f==True:
            self.save()
        else:
            self.messagebox.show_error('Save Error',
                           "You can't save because some fields are invalid.")

    def update_departure_combobox_de(self, value=None):
        selected_destination = self.destination_var_de.get()

        filtered_departures = [
            city for city in self.all_locations_formatted
            if city != selected_destination
        ]

        self.departure_combobox_de.configure(values=filtered_departures)

        if self.departure_var_de.get() == selected_destination:
            self.departure_var_de.set("")
            self.departure_combobox_de.set("")

    def update_destination_combobox_de(self, value=None):
        selected_departure = self.departure_var_de.get()

        filtered_destinations = [
            city for city in self.all_locations_formatted
            if city != selected_departure
        ]

        self.destination_combobox_de.configure(values=filtered_destinations)

        if self.destination_var_de.get() == selected_departure:
            self.destination_var_de.set("")
            self.destination_combobox_de.set("")

    def get_tour_values(self):
        capacity = int(self.spin_capacity_value.get())
        min_required = int(self.spin_min_required_value.get())

        if min_required >= capacity:
            new_min_required = max(1, capacity)
            self.spin_min_required_value.set(str(new_min_required))
            return False

    def __init__(self):
        self.tabview=None
    def create(self,master,home):
        self.master=master
        self.messagebox = messagebox.CustomMessageBox(home)
        self.my_database = database.DB(home)
        if self.tabview and self.tabview.winfo_exists():
            return

        self.tabview = ctk.CTkTabview(master,anchor='nw',fg_color="#252526",corner_radius=0,border_width=1,border_color="#232323")
        self.add_tab  = self.tabview.add("  Add  ")
        self.edit_tab = self.tabview.add("  Delete & Edit  ")
        self.show_tab = self.tabview.add("  Show  ")

        self.label_id_tour=ctk.CTkLabel(self.add_tab,text='ID Tour:',font=FONT18)
        self.label_title=ctk.CTkLabel(self.add_tab,text='Title:',font=FONT18)
        self.label_departure=ctk.CTkLabel(self.add_tab,text='Departure:',font=FONT18)
        self.label_destination=ctk.CTkLabel(self.add_tab,text='Destination:',font=FONT18)
        self.label_duration_day=ctk.CTkLabel(self.add_tab,text='Duration Day:',font=FONT18)
        self.label_price=ctk.CTkLabel(self.add_tab,text='Price:',font=FONT18)
        self.label_capacity=ctk.CTkLabel(self.add_tab,text='Capacity:',font=('Arial',18))
        self.label_min_equired=ctk.CTkLabel(self.add_tab,text='Min Required:',font=('Arial',18))
        self.label_start_tour=ctk.CTkLabel(self.add_tab,text='Start Date:',font=('Arial',18))
        self.label_finish_tour=ctk.CTkLabel(self.add_tab,text='Return Date:',font=('Arial',18))

        self.entry_id_tour=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16,state='disabled',text_color="#7E7E7E")
        self.entry_title=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16,placeholder_text='Enter The Title')
        
        self.spin_capacity_value = ctk.StringVar(value="5")
        self.spin_capacity = CTkSpinbox(self.add_tab,from_=5,to=200,increment=5,textvariable=self.spin_capacity_value,state='readonly',command=self.get_tour_values)

        self.spin_min_required_value = ctk.StringVar(value="1")
        self.spin_min_required = CTkSpinbox(self.add_tab,from_=1,to=199, increment=1,textvariable=self.spin_min_required_value,state='readonly',command=self.get_tour_values )
        self.get_tour_values()

        self.entry_duration_day=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16,placeholder_text='Enter The Duration Day')
        self.entry_price=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16,placeholder_text='Enter The Price')

        self.province_data_de = {
            "Iran": ["Tehran", "Isfahan", "Fars", "Razavi Khorasan", "East Azerbaijan"],
            "United States": ["California", "Texas", "Florida", "New York", "Illinois"],
            "Turkiye": ["Istanbu", "Ankara", "Izmir", "Antalya", "Bursa"],
            "Germany": ["Bayern", "Berlin", "Hamborg", "Hessen", "Saxony"],
            "Spain": ["Madrid", "Barcelon", "Valencia", "Sevlla", "Malaga"]
        }

        self.all_locations_formatted = sorted([f"{country}, {province}" for country, provinces in self.province_data_de.items() for province in provinces])

        self.departure_var_de = ctk.StringVar(value='')
        self.destination_var_de = ctk.StringVar(value='')

        self.departure_combobox_de = ctk.CTkComboBox(self.add_tab,width=250,height=33,variable=self.departure_var_de,values=self.all_locations_formatted,state="readonly",command=self.update_destination_combobox_de)
        
        self.destination_combobox_de = ctk.CTkComboBox(self.add_tab,width=250,height=33,variable=self.destination_var_de,values=[],state="readonly",command=self.update_departure_combobox_de)

        self.entry_start_tour=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16,placeholder_text='YYYY-MM-DD')
        self.entry_finish_tour=ctk.CTkEntry(self.add_tab,width=250,height=33,font=FONT16)
        
        self.entry_finish_tour.configure(state='normal')
        self.entry_finish_tour.delete(0, 'end')
        self.entry_finish_tour.insert(0,'YYYY-MM-DD')
        self.entry_finish_tour.configure(state='disabled')

        self.btn_save=ctk.CTkButton(self.add_tab,text='Save',width=250,corner_radius=10,command=self.validates)
        self.btn_clear=ctk.CTkButton(self.add_tab,text='Clear',width=250,corner_radius=10,command=self.clear)


        
        
        
        
        self.label_tour_id_edit_delete=ctk.CTkLabel(self.edit_tab,text='ID Tour:',font=FONT15)
        self.btn_search=ctk.CTkButton(self.edit_tab,text='Search',width=500,command=self.get_value_id_tour)
        self.tour_id_entry_search=ctk.CTkEntry(self.edit_tab,width=250)

        self.lable_tour_id_deleteedit=ctk.CTkLabel(self.edit_tab,text='ID Tour:',font=FONT15)
        self.lable_title_deleteedit=ctk.CTkLabel(self.edit_tab,text='Title:',font=FONT15)
        self.lable_departure_deleteedit=ctk.CTkLabel(self.edit_tab,text='Departure:',font=FONT15)
        self.lable_destination_deleteedit=ctk.CTkLabel(self.edit_tab,text='Destination:',font=FONT15)
        self.lable_duration_day_deleteedit=ctk.CTkLabel(self.edit_tab,text='Duretion Day:',font=FONT15)
        self.lable_price_deleteedit=ctk.CTkLabel(self.edit_tab,text='Price:',font=FONT15)
        self.lable_capacity_deleteedit=ctk.CTkLabel(self.edit_tab,text='Capacity:',font=FONT15)
        self.lable_min_required_deleteedit=ctk.CTkLabel(self.edit_tab,text='Min Required:  ',font=FONT15)
        
        self.entry_id_tour_deleteedit=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_title_deleteedit=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_duration_day_deleteedit=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_price_deleteedit=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')

        self.province_data_deleteedit = {
            "Iran": ["Tehran", "Isfahan", "Fars", "Razavi Khorasan", "East Azerbaijan"],
            "United States": ["California", "Texas", "Florida", "New York", "Illinois"],
            "Turkiye": ["Istanbu", "Ankara", "Izmir", "Antalya", "Bursa"],
            "Germany": ["Bayern", "Berlin", "Hamborg", "Hessen", "Saxony"],
            "Spain": ["Madrid", "Barcelon", "Valencia", "Sevlla", "Malaga"]

        }

        self.all_location = sorted([f"{country}, {province}" for country, provinces in self.province_data_deleteedit.items() for province in provinces])

        self.departure_var_deleteedit = ctk.StringVar()
        self.destination_var_deleteedit = ctk.StringVar()
        self.departure_var_deleteedit.set('')
        self.destination_var_deleteedit.set('')

        self.departure_combobox_deleteedit = ctk.CTkComboBox(self.edit_tab,width=250,variable=self.departure_var_deleteedit,values=self.all_location,state='disabled',command=self.update_destination_combobox_deleteedit)

        self.destination_combobox_deleteedit = ctk.CTkComboBox(self.edit_tab,width=250,variable=self.destination_var_deleteedit,values=self.all_location,state='disabled',command=self.update_departure_combobox_deleteedit)        

        self.spin_capacity_value_deleteedit = ctk.StringVar(value="0")
        self.spin_capacity_deleteedit = CTkSpinbox(self.edit_tab,from_=5,to=200, increment=5,textvariable=self.spin_capacity_value_deleteedit,state='disabled',command=self.get_tour_values )
        
        self.spin_min_required_value_deleteedit = ctk.StringVar(value="0")
        self.spin_min_required_deleteedit = CTkSpinbox(self.edit_tab,from_=1,to=199, increment=1,textvariable=self.spin_min_required_value_deleteedit,state='disabled',command=self.get_tour_values_ed)
        self.get_tour_values_ed()

        self.label_start_tour_de=ctk.CTkLabel(self.edit_tab,text='Start Date:',font=FONT15)
        self.label_finish_tour_de=ctk.CTkLabel(self.edit_tab,text='Return Date:',font=FONT15)


        self.entry_start_tour_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_finish_tour_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')

        self.btn_edit_de=ctk.CTkButton(self.edit_tab,text='Edit',state='disabled',width=250,command=self.normal)
        self.btn_save_de=ctk.CTkButton(self.edit_tab,text='Save',state='disabled',width=250,command=self.validate_update)
        self.btn_delete_de=ctk.CTkButton(self.edit_tab,text='Delete',state='disabled',width=250,command=self.delete)


        self.label_id_tour_show=ctk.CTkLabel(self.show_tab,text='ID Tour:',font=FONT15)
        self.label_title_show=ctk.CTkLabel(self.show_tab,text='Title:',font=FONT15)
        self.label_duration_day_show=ctk.CTkLabel(self.show_tab,text='Duration Day:',font=FONT15)
        self.label_price_show=ctk.CTkLabel(self.show_tab,text='Price:',font=FONT15)
        self.label_departure_show=ctk.CTkLabel(self.show_tab,text='Departure:',font=FONT15)
        self.label_destination_show=ctk.CTkLabel(self.show_tab,text='Destination:',font=FONT15)

        self.entry_id_tour_show_e=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_title_show_e=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_price_show_e=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_duration_day_show_e=ctk.CTkEntry(self.show_tab,width=250)
        
        self.sheet = Sheet(
            self.show_tab,
            headers=[
                "ID Tour",
                "Title",
                "Duration Day",
                "Departure",
                "Destination",
                "Price",
                "Capacity",
                "Min Required",
                "Start Date",
                "Return Date",
                "Issue Date",
                "Tour Statue",
            ],
        )
        
        self.sheet.set_options(
            table_bg="#3F3F3F",
            table_fg="white",
            header_bg="#525252",
            header_fg="white",
            index_bg="#434242",
            index_fg="white",
            selected_rows_bg="#1F6AA5",
            selected_columns_bg="#1F6AA5",
            selected_cells_bg="#1F6AA5",
        )
        self.sheet.enable_bindings("column_width_resize")

        self.entry_id_tour_show_e.bind("<KeyRelease>", self.filter_data_live)
        self.entry_title_show_e.bind("<KeyRelease>", self.filter_data_live)
        self.entry_price_show_e.bind("<KeyRelease>", self.filter_data_live)
        self.entry_duration_day_show_e.bind("<KeyRelease>", self.filter_data_live)

        self.sheet.set_options(default_row_height=32)

        self.update_tree()
        self.show_next_tour_id()
        self.locate_widgets()

    def filter_data_live(self,e=None):
        s_tid = self.entry_id_tour_show_e.get().lower().strip()
        s_tit = self.entry_title_show_e.get().lower().strip()
        s_dur = self.entry_duration_day_show_e.get().lower().strip()
        s_pri = self.entry_price_show_e.get().lower().strip()

        all_tours = self.my_database.fetch_all_tours()


        filtered = []
        for row in all_tours:
   
            r_tid = str(row[0] or "").lower()
            r_tit = str(row[1] or "").lower()
            r_dur = str(row[2] or "").lower()
            r_pri = str(row[5] or "").lower()

   
            if (s_tid in r_tid and 
                s_tit in r_tit and 
                s_dur in r_dur and 
                s_pri in r_pri):

                filtered.append(list(row))

        self.sheet.set_sheet_data(filtered)

    def update_tree(self):
        tour= self.my_database.fetch_all_tours()
        self.sheet.set_sheet_data(tour)
        widths = [120, 150, 150, 120, 100, 150, 100, 80, 150, 220, 120, 120, 300, 250, 300]

        self.sheet.set_column_widths(widths)

    def locate_widgets(self):
        self.tabview.grid(row=0,column=1,sticky="nsew",padx=2,pady=2)

        self.show_tab.grid_rowconfigure(1, weight=0)
        self.show_tab.grid_rowconfigure(2, weight=0)
        self.show_tab.grid_rowconfigure(3, weight=1)

        self.show_tab.grid_columnconfigure(0, weight=1)

        self.label_id_tour.grid(row=0,column=0,padx=20,pady=30,sticky='w')
        self.label_title.grid(row=0,column=2,padx=20,pady=30,sticky='w')
        self.label_duration_day.grid(row=1,column=0,padx=20,pady=30,sticky='w')
        self.label_price.grid(row=1,column=2,padx=20,pady=30,sticky='w')
        self.label_departure.grid(row=3,column=0,padx=20,pady=30,sticky='w')
        self.label_destination.grid(row=3,column=2,padx=20,pady=30,sticky='w')
        self.label_capacity.grid(row=2,column=0,padx=20,pady=30,sticky='w')
        self.label_min_equired.grid(row=2,column=2,padx=20,pady=30,sticky='w')
        self.label_start_tour.grid(row=4,column=0,padx=20,pady=30,sticky='w')
        self.label_finish_tour.grid(row=4,column=2,padx=20,pady=30,sticky='w')

        self.entry_id_tour.grid(row=0,column=1,padx=40,pady=30)
        self.entry_title.grid(row=0,column=3,padx=40,pady=30)
        self.entry_duration_day.grid(row=1,column=1,padx=40,pady=30)
        self.entry_price.grid(row=1,column=3,padx=40,pady=30)
        self.spin_capacity.grid(row=2,column=1,padx=40,pady=30)
        self.spin_min_required.grid(row=2,column=3,padx=40,pady=30)
        self.departure_combobox_de.grid(row=3,column=1,padx=40,pady=30)
        self.destination_combobox_de.grid(row=3,column=3,padx=40,pady=30)
        self.entry_start_tour.grid(row=4,column=1,padx=40,pady=30)
        self.entry_finish_tour.grid(row=4,column=3,padx=40,pady=30)

        self.btn_save.grid(row=5,column=0,sticky='w',columnspan=3,padx=20,pady=30)
        self.btn_clear.grid(row=5,column=3,sticky='e',columnspan=3,padx=40)

        self.label_tour_id_edit_delete.grid(row=0,column=0,padx=30,pady=30,sticky='w')
        self.lable_tour_id_deleteedit.grid(row=1,column=0,padx=30,pady=30,sticky='w')
        self.lable_title_deleteedit.grid(row=1,column=2,padx=30,pady=30,sticky='w')
        self.lable_duration_day_deleteedit.grid(row=2,column=0,padx=30,pady=30,sticky='w')
        self.lable_price_deleteedit.grid(row=2,column=2,padx=30,pady=30,sticky='w')
        self.lable_departure_deleteedit.grid(row=3,column=0,padx=30,pady=30,sticky='w')
        self.lable_destination_deleteedit.grid(row=3,column=2,padx=30,pady=30,sticky='w')
        self.lable_min_required_deleteedit.grid(row=4,column=0,padx=30,pady=30,sticky='w')
        self.lable_capacity_deleteedit.grid(row=4,column=2,padx=30,pady=30,sticky='w')
        self.label_start_tour_de.grid(row=5,column=0,padx=30,pady=30,sticky='w')
        self.label_finish_tour_de.grid(row=5,column=2,padx=30,pady=30,sticky='w')

        self.tour_id_entry_search.grid(row=0,column=1,columnspan=3,sticky='ew',padx=20)
        self.entry_id_tour_deleteedit.grid(row=1,column=1,padx=20)
        self.entry_title_deleteedit.grid(row=1,column=3,padx=20)
        self.entry_duration_day_deleteedit.grid(row=2,column=1,padx=20)
        self.entry_price_deleteedit.grid(row=2,column=3,padx=20)
        self.departure_combobox_deleteedit.grid(row=3,column=1,padx=20)
        self.destination_combobox_deleteedit.grid(row=3,column=3,padx=20)
        self.spin_capacity_deleteedit.grid(row=4,column=3,padx=20)
        self.spin_min_required_deleteedit.grid(row=4,column=1,padx=20)
        self.entry_start_tour_de.grid(row=5,column=1,padx=20)
        self.entry_finish_tour_de.grid(row=5,column=3,padx=20)

        self.btn_save_de.grid(row=6,column=0,pady=20,padx=100,columnspan=10)
        self.btn_edit_de.grid(row=6,column=0,pady=20,padx=20,columnspan=2,sticky='w')
        self.btn_delete_de.grid(row=6,column=3,pady=20,padx=20,columnspan=2,sticky='e')

        self.btn_search.grid(row=7,column=0,sticky='ew',padx=20,columnspan=4)

        self.label_id_tour_show.grid(row=0,column=0,padx=40)
        self.label_title_show.grid(row=0,column=2,padx=40)
        self.label_duration_day_show.grid(row=1,column=0,padx=40)
        self.label_price_show.grid(row=1,column=2,padx=40)
        
        self.entry_id_tour_show_e.grid(row=0,column=1,padx=20,pady=10)
        self.entry_title_show_e.grid(row=0,column=3,padx=20)
        self.entry_duration_day_show_e.grid(row=1,column=1,padx=20,pady=10)
        self.entry_price_show_e.grid(row=1,column=3,padx=20)

        self.sheet.grid(row=2,column=0,sticky='we',columnspan=4,pady=80,padx=40)


