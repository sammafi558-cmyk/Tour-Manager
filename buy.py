import customtkinter as ctk
import messagebox
import database
from tksheet import Sheet
from ctkspinbox import CTkSpinbox
from full_settings import *

class Buy():

    def calculate_delete(self):
        self.result_remin=int(self.reminder_first)+int(self.number_first)
        self.my_database.update_reminder_delete(self.result_remin,self.tour_id_u_e)
        self.my_database.change_reminder_delete(self.result_remin,self.tour_id_u_e)
    
    def delete(self):
        self.reminder_first=self.entry_reminder_de.get()
        self.number_first=self.spin_number_val_de.get()
        self.tour_id_u_e=self.entry_id_tour_de.get()
        if self.messagebox.ask_yes_no('Question','Are Your Sure To Delete Buy Information?'):
            self.my_database.delete_buy(int(self.entry_tour_id_search_de.get()),self.entry_national_id_de.get())
            self.calculate_delete()
            self.update_tree()

    def status_check_edit(self):
        try:
            self.status_db_tour=self.my_database.get_status_buy(self.entry_id_tour_de.get())
            
            if self.status_db_tour[0][0]=='Completed':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was Compelete')
               
                return False
            if self.status_db_tour[0][0]=='In Progress':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was In Progress')
           
                return False
            if self.status_db_tour[0][0]=='Cancelled':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was Cancelled')
           
                return False
            if self.status_db_tour[0][0]=='Pending':
           
                return True
        except Exception as e:
         
            self.messagebox.show_error('Error',f'Error: {e}')
            return False
    
    def tour_edit_get(self,s=None):
        if str(self.entry_id_tour_de.get())!='':
            self.t_i=self.entry_id_tour_de.get()
            self.result_t_id=self.my_database.get_next_tour_id_de(self.t_i)
            if self.status_check_edit():
                
                if not self.result_t_id:
                    self.messagebox.show_error('Edit Error','Cant Find Your Tour')
                    return False
                else:
                    self.entry_price_de.configure(state='normal')
                    self.entry_price_de.delete(0,'end')
                    self.entry_price_de.insert(0,self.result_t_id[5])
                    self.entry_price_de.configure(state='disabled')

                    self.entry_reminder_de.configure(state='normal')
                    self.entry_reminder_de.delete(0,'end')
                    self.entry_reminder_de.insert(0,self.result_t_id[6])
                    self.entry_reminder_de.configure(state='disabled')

                    self.entry_title_de.configure(state='normal')
                    self.entry_title_de.delete(0,'end')
                    self.entry_title_de.insert(0,self.result_t_id[1])
                    self.entry_title_de.configure(state='disabled')
                    return True
            else:
                self.entry_id_tour_de.delete(0,'end')
                return False

    def tour_id_validate_de(self, id):
        id = str(id)
        if id=='':
            self.messagebox.show_error('Validate Error', 'Tour ID cannot be empty')
            
            return False
        if ' ' in id:
            self.messagebox.show_error('Validate Error', 'Tour ID cannot contain spaces')
           
            return False
        if not id.isdigit():
            self.messagebox.show_error('Validate Error', 'Tour ID can only contain numbers')
         
            return False
        
        return True

    def nation_edit_get(self,e=None):
        if len(str(self.entry_national_id_de.get()))==10:
            self.n=self.entry_national_id_de.get()
            self.result_id=self.my_database.show_data_nation_id(self.n)
            if not self.result_id:
                self.messagebox.show_error('Edit Error','Cant Find Your Passenger')
                return False
            else:
                self.entry_email_de.configure(state='normal')
                self.entry_email_de.delete(0,'end')
                self.entry_email_de.insert(0,self.result_id[9])
                self.entry_email_de.configure(state='disabled')

                self.entry_phone_number_de.configure(state='normal')
                self.entry_phone_number_de.delete(0,'end')
                self.entry_phone_number_de.insert(0,self.result_id[8])
                self.entry_phone_number_de.configure(state='disabled')

                self.entry_first_name_de.configure(state='normal')
                self.entry_first_name_de.delete(0,'end')
                self.entry_first_name_de.insert(0,self.result_id[1])
                self.entry_first_name_de.configure(state='disabled')

                self.entry_last_name_de.configure(state='normal')
                self.entry_last_name_de.delete(0,'end')
                self.entry_last_name_de.insert(0,self.result_id[2])
                self.entry_last_name_de.configure(state='disabled')

                self.entry_passport_id_de.configure(state='normal')
                self.entry_passport_id_de.delete(0,'end')
                self.entry_passport_id_de.insert(0,self.result_id[3])
                self.entry_passport_id_de.configure(state='disabled')



                return True
    
    def valid_search_tour(self):
        if not self.entry_tour_id_search_de.get():
            self.messagebox.show_error('Validate Error','Your Tour Id Is Empty')
            return False
        if not self.entry_tour_id_search_de.get().isdigit():
            self.messagebox.show_error('Validate Error','Cant Use Letter In Tour id')
            return False
        else:
            return True
    def validate_rminder_price_de(self):
            try:
                if str(self.entry_rminder_price_de.get())=='':
                    self.messagebox.show_error('Validate Error','Your Reminder Price Is Empty')
                    return False
                elif (int(self.entry_rminder_price_de.get())//4)>int(self.entry_paid_de.get()):
                    self.messagebox.show_error('Validate Error','You are short on money')
                    return False
                else:
                    return True
            except:
                self.messagebox.show_error('Validate Error','Tour Paid Is Empty')
                
                return False
    def validate_num(self):
        
        if int(self.spin_number_val_de.get())>int(self.entry_reminder_de.get()):
            self.messagebox.show_error('Validate Error','Your Tour Is full')

    def get_all_passengers(self):
        self.national_id_get_update=self.entry_national_id_de.get()
        self.result_n=self.my_database.get_all_pass(self.national_id_get_update) 
        if self.result_n: 
            self.db_val_national_code_s=self.result_n[0][0]
            self.db_val_first_name_s=self.result_n[0][1]
            self.db_val_last_name_s=self.result_n[0][2]
            self.db_val_passport_id_s=self.result_n[0][3]   
            self.db_val_gender_s=self.result_n[0][4]
            self.db_val_fathers_name_s=self.result_n[0][5]
            self.db_val_birth_year_s=self.result_n[0][6]
            self.db_val_age_s=self.result_n[0][7]
            self.db_val_phone_number_s=self.result_n[0][8]   
            self.db_val_email_s=self.result_n[0][9]
            self.db_val_country_s=self.result_n[0][10]
            self.db_val_province_s=self.result_n[0][11]
            self.db_val_address_s=self.result_n[0][12]
            self.db_val_attributes_s=self.result_n[0][13]
            self.db_val_spacial_needs_s=self.result_n[0][14]
            return True
        else:
            return False
   
    def get_all_tours(self):
        self.tour_id_d=int(self.entry_id_tour_de.get())
        self.result_db=self.my_database.get_all_tours(self.tour_id_d)
        if self.result_db:
            self.db_val_tour_id_s=self.result_db[0]
            self.db_val_title_s=self.result_db[1]
            self.db_val_duration_day_s=self.result_db[4]
            self.db_val_price_s=self.result_db[5]
            self.db_val_depurture_s=self.result_db[2]
            self.db_val_destination_s=self.result_db[3]
            self.db_val_capacity_s=self.result_db[6]
            self.db_val_min_reqired_s=self.result_db[7]
            self.db_val_start_s=self.result_db[8]
            self.db_val_finish_s=self.result_db[9]
            self.db_val_status_s=self.result_db[11]
            return True
        else:
            return False

    def val_edit(self):
        a=False
        b=False
        self.entry_number_de.configure(state='normal')
        self.entry_paid_de.configure(state='normal')

        if self.national_id_validate_de(self.entry_national_id_de.get()):
            if not self.nation_edit_get():
                
                return
            else:
                a=self.nation_edit_get()
        if self.tour_id_validate_de(self.entry_id_tour_de.get()):  
            if not self.tour_edit_get():
              
                return
            else:
                b=self.tour_edit_get()

        if not self.validate_rminder_price_de():
     
            return
        else:
            d=self.validate_rminder_price_de()
        if not self.valid_search_tour():
        
            return
        else:
            e=self.valid_search_tour()

        if self.get_all_tours()==True:
            if self.get_all_passengers()==True:
                if a==True and b==True and d==True and e==True:
                    self.update_info()
                    self.reminder_update_de()

    def reminder_update_de(self):
        old_number = int(self.num)
        new_number = int(self.spin_number_val_de.get())

        old_reminder = int(self.rem)

        new_reminder = old_reminder + old_number - new_number
        self.entry_reminder_de.configure(state='normal')
        self.entry_reminder_de.delete(0, 'end')
        self.entry_reminder_de.insert(0, str(new_reminder))
        self.entry_reminder_de.configure(state='disabled')

    def update_info(self):
        self.entry_tour_id_search_de.configure(state='normal')
        self.entry_national_id_search_de.configure(state='normal')
        self.entry_national_id_de.configure(state='disabled')
        self.entry_id_tour_de.configure(state='disabled')
        self.entry_phone_number_de.configure(state='disabled')
        self.entry_paid_de.configure(state='disabled')
        self.entry_number_de.configure(state='disabled')
        self.update_n_id=self.n_i_u
        self.update_t_id=self.t_i_u
        self.up_email=self.entry_email_de.get()
        self.up_first=self.entry_first_name_de.get()
        self.up_last=self.entry_last_name_de.get()
        self.up_tourid=self.entry_id_tour_de.get()
        self.up_phnum=self.entry_phone_number_de.get()
        self.up_nation_id=self.entry_national_id_de.get()
        self.up_passport=self.entry_passport_id_de.get()
        self.up_tit=self.entry_title_de.get()
        self.up_price=self.entry_price_de.get()
        self.up_rem_t=self.entry_reminder_de.get()
        self.up_num=self.spin_number_val_de.get()
        self.up_tot=self.entry_total_price_de.get()
        self.up_paid=self.entry_paid_de.get()
        self.up_rem_p=self.entry_rminder_price_de.get()
        self.btn_delete_de.configure(state='normal')
        self.btn_save_de.configure(state='disabled')
#n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,tour_id,national_id
        if self.my_database.update_buy(self.up_nation_id, self.up_first, self.up_last,
                self.up_passport, self.up_email, self.up_phnum,
                self.up_tourid, self.up_tit, self.up_rem_t, self.up_price,
                self.up_num, self.up_tot, self.up_paid, self.up_rem_p,
                self.db_val_gender_s,self.db_val_fathers_name_s,int(self.db_val_birth_year_s),
                int(self.db_val_age_s),self.db_val_country_s,self.db_val_province_s,
                self.db_val_address_s,self.db_val_attributes_s,self.db_val_spacial_needs_s,
                self.db_val_depurture_s,self.db_val_destination_s,int(self.db_val_duration_day_s),
                int(self.db_val_min_reqired_s),self.update_t_id,self.update_n_id,self.db_val_start_s,
                self.db_val_finish_s,self.db_val_status_s,):
            self.update_tree()
            return True
        else:    
            self.messagebox.show_error('Update Error','Cant Update Your Tour')
            return False

    def normal(self):
        self.n_i_u=self.entry_national_id_de.get()
        self.t_i_u=self.entry_id_tour_de.get()
        if self.status_check_search():
            self.entry_id_tour_de.configure(state='normal')
            self.entry_national_id_de.configure(state='normal')
            self.entry_paid_de.configure(state='normal')
            self.entry_number_de.configure(state='normal')

            self.btn_save_de.configure(state='normal')

            self.btn_delete_de.configure(state='disabled')
            self.entry_email_search_de.configure(state='disabled')
            self.entry_national_id_search_de.configure(state='disabled')
            self.entry_passport_id_search_de.configure(state='disabled')
            self.entry_phone_number_search_de.configure(state='disabled')
            self.entry_tour_id_search_de.configure(state='disabled')
            self.entry_paid_de.delete(0,'end')
            self.entry_rminder_price_de.configure(state='normal')
            self.entry_rminder_price_de.delete(0,'end')
            self.entry_rminder_price_de.insert(0,'0')
            self.entry_rminder_price_de.configure(state='disabled')
        else:
            return

    def paid_de(self, e=None):
        self.calculate_reminder_de()

    def calculate_reminder_de(self):
        try:
            if int(self.entry_paid_de.get())<0:
                return False
        except:
            return False
        try:
            total_price = int(self.entry_total_price_de.get())
        except:
            total_price = 0
        try:
            paid = int(self.entry_paid_de.get())
        except ValueError:
            paid = 0
        reminder = total_price - paid
        self.entry_rminder_price_de.configure(state='normal')
        self.entry_rminder_price_de.delete(0,'end')
        self.entry_rminder_price_de.insert(0, str(reminder))
        self.entry_rminder_price_de.configure(state='disabled')

    def price_generate_de(self):
        self.price_de=self.my_database.price_get(self.entry_id_tour_de.get())
        self.price_de=self.price_de[0]
        self.number_p_de=int(self.spin_number_val_de.get())
        self.prices_de=self.price_de*self.number_p_de
        self.entry_total_price_de.configure(state='normal')
        self.entry_total_price_de.delete(0,'end')
        self.entry_total_price_de.insert(0,self.prices_de)
        self.entry_total_price_de.configure(state='disabled')
        self.entry_rminder_price_de.configure(state='normal')
        self.entry_rminder_price_de.delete(0,'end')
        self.entry_rminder_price_de.insert(0,'0')
        self.entry_rminder_price_de.configure(state='disabled')
        self.entry_paid_de.delete(0,'end')

    def edit_passenger_get(self):
        try:
            if self.get_p==1:
                self.national_id_g=self.entry_national_id_search_de.get()
                self.tour=int(self.entry_tour_id_search_de.get())
                self.result_get=self.my_database.show_data_n_id_buy(self.national_id_g,self.tour)
                if not self.result_get:
                    self.messagebox.show_error('Show','Cant Find Your Buy Information')
                    return
            if self.get_p==2:
                self.passport_id_g=self.entry_passport_id_search_de.get()
                self.tour=int(self.entry_tour_id_search_de.get())
                self.result_get=self.my_database.show_data_id_p_buy(self.passport_id_g,self.tour)
                if not self.result_get:
                    self.messagebox.show_error('Show','Cant Find Your Buy Information')
                    return
            if self.get_p==3:
                self.phone_num_g=self.entry_phone_number_search_de.get()
                self.tour=int(self.entry_tour_id_search_de.get())
                self.result_get=self.my_database.show_data_phone_number_buy(self.phone_num_g,self.tour)
                if not self.result_get:
                    self.messagebox.show_error('Show','Cant Find Your Buy Information')
                    return
            if self.get_p==4:
                self.email_g=self.entry_email_search_de.get()
                self.tour=int(self.entry_tour_id_search_de.get())
                self.result_get=self.my_database.show_data_email_buy(self.email_g,self.tour)
                if not self.result_get:
                    self.messagebox.show_error('Show','Cant Find Your Buy Information')
                    return#
            self.entry_national_id_de.configure(state='normal')
            self.entry_national_id_de.delete(0,'end')
            self.entry_national_id_de.insert(0,self.result_get[0])
            self.entry_national_id_de.configure(state='disabled')#
            self.entry_first_name_de.configure(state='normal')
            self.entry_first_name_de.delete(0,'end')
            self.entry_first_name_de.insert(0,self.result_get[1])
            self.entry_first_name_de.configure(state='disabled')
            self.entry_last_name_de.configure(state='normal')
            self.entry_last_name_de.delete(0,'end')
            self.entry_last_name_de.insert(0,self.result_get[2])
            self.entry_last_name_de.configure(state='disabled')
            self.entry_passport_id_de.configure(state='normal')
            self.entry_passport_id_de.delete(0,'end')
            self.entry_passport_id_de.insert(0,self.result_get[3])
            self.entry_passport_id_de.configure(state='disabled')
            self.entry_email_de.configure(state='normal')
            self.entry_email_de.delete(0,'end')
            self.entry_email_de.insert(0,self.result_get[4])
            self.entry_email_de.configure(state='disabled')
            self.entry_phone_number_de.configure(state='normal')
            self.entry_phone_number_de.delete(0,'end')
            self.entry_phone_number_de.insert(0,self.result_get[5])
            self.entry_phone_number_de.configure(state='disabled')
            self.entry_id_tour_de.configure(state='normal')
            self.entry_id_tour_de.delete(0,'end')
            self.entry_id_tour_de.insert(0,self.result_get[6])
            self.entry_id_tour_de.configure(state='disabled')
            self.entry_title_de.configure(state='normal')
            self.entry_title_de.delete(0,'end')
            self.entry_title_de.insert(0,self.result_get[7])
            self.entry_title_de.configure(state='disabled')
            self.entry_reminder_de.configure(state='normal')
            self.entry_reminder_de.delete(0,'end')
            self.entry_reminder_de.insert(0,self.result_get[8])
            self.entry_reminder_de.configure(state='disabled')
            self.entry_price_de.configure(state='normal')
            self.entry_price_de.delete(0,'end')
            self.entry_price_de.insert(0,self.result_get[9])
            self.entry_price_de.configure(state='disabled')
            self.entry_number_de.configure(state='normal')
            self.entry_number_de.delete(0,'end')
            self.entry_number_de.insert(0,self.result_get[10])
            self.entry_number_de.configure(state='disabled')
            self.entry_total_price_de.configure(state='normal')
            self.entry_total_price_de.delete(0,'end')
            self.entry_total_price_de.insert(0,self.result_get[11])
            self.entry_total_price_de.configure(state='disabled')
            self.entry_paid_de.configure(state='normal')
            self.entry_paid_de.delete(0,'end')
            self.entry_paid_de.insert(0,self.result_get[12])
            self.entry_paid_de.configure(state='disabled')
            self.entry_rminder_price_de.configure(state='normal')
            self.entry_rminder_price_de.delete(0,'end')
            self.entry_rminder_price_de.insert(0,self.result_get[13])
            self.entry_rminder_price_de.configure(state='disabled')
            self.btn_delete_de.configure(state='normal')
            if self.boolian:
                self.btn_edit_de.configure(state='normal')
            self.rem=self.result_get[8]
            self.num=self.result_get[10]
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')

    def valid_search_tour(self):
        if not self.entry_tour_id_search_de.get():
            self.messagebox.show_error('Validate Error','Your Tour Id Is Empty')
            return False
        if not self.entry_tour_id_search_de.get().isdigit():
            self.messagebox.show_error('Validate Error','Cant Use Letter In Tour id')
            return False
        else:
            return True
    
    def status_check_search(self):
        try:
            self.status_db_tour=self.my_database.get_status_buy(self.entry_tour_id_search_de.get())
            
            if self.status_db_tour[0][0]=='Completed':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was Compelete')
                
                return False
            if self.status_db_tour[0][0]=='In Progress':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was In Progress')
                
                return False
            if self.status_db_tour[0][0]=='Cancelled':
                self.messagebox.show_error('Tour Error','Cant Edit This Tour. This Tour Was Cancelled')
           
                return False
            if self.status_db_tour[0][0]=='Pending':
               
                return True
        except Exception as e:
           
            self.messagebox.show_error('Error',f'Error: {e}')
            return False


    def search(self):
        if self.choise_de.get()==1:
            if self.national_id_validate_de(self.entry_national_id_search_de.get()) and self.valid_search_tour():
                self.boolian=self.status_check_search()
                if self.boolian:
                    self.get_p=1
                    self.edit_passenger_get()
                else:
                    return
        if self.choise_de.get()==2:
            if self.passport_id_validate(self.entry_passport_id_search_de.get()) and self.valid_search_tour():
                if self.status_check_search():
                    self.get_p=2
                    self.edit_passenger_get()
                else:
                    return
        if self.choise_de.get()==3:
            if self.phone_number_validate(self.entry_phone_number_search_de.get()) and self.valid_search_tour():
                if self.status_check_search():
                    self.get_p=3
                    self.edit_passenger_get()
                else:
                    return
        if self.choise_de.get()==4:
            if self.email_validate(self.entry_email_search_de.get()) and self.valid_search_tour():
                if self.status_check_search():
                    self.get_p=4
                    self.edit_passenger_get() 
                else:
                    return               


    def activate_de(self):
       

        self.entry_national_id_search_de.delete(0,'end')
        self.entry_passport_id_search_de.delete(0,'end')
        self.entry_phone_number_search_de.delete(0,'end')
        self.entry_email_search_de.delete(0,'end')

        self.entry_national_id_search_de.configure(state='disabled')
        self.entry_passport_id_search_de.configure(state='disabled')
        self.entry_phone_number_search_de.configure(state='disabled')
        self.entry_email_search_de.configure(state='disabled')

        if self.choise_de.get()==1:
            self.entry_national_id_search_de.configure(state='normal')
        
        elif self.choise_de.get()==2:
            self.entry_passport_id_search_de.configure(state='normal')
            
        elif self.choise_de.get()==3:
            self.entry_phone_number_search_de.configure(state='normal')
        
        elif self.choise_de.get()==4:
            self.entry_email_search_de.configure(state='normal')

    def clear(self):
        if self.messagebox.ask_yes_no('Question','Are You Sure To Clear All Fields?'):
            widgets=[self.entry_national_id,self.entry_passport_id,self.entry_phone_number,self.entry_email,self.entry_first_name,self.entry_last_name,self.entry_id_tour,self.entry_title_tour,self.entry_reminder_tour,self.entry_price_tour,self.entry_total_price,self.entry_paid,self.entry_reminder_price,self.spin_number,]
            for i in widgets:
                i.configure(state='normal')
                i.delete(0,'end')
                i.configure(state='disabled')
            self.entry_id_tour.configure(state='normal')
            self.choise.set('-1')
            self.spin_number_val.set('1')

    def reminder(self):
        self.number=int(self.spin_number_val.get())
        self.reminde=int(self.entry_reminder_tour.get())

        self.update_remind=self.reminde-self.number
        if self.update_remind<0:
            self.update_remind=0
            
        self.entry_reminder_tour.configure(state='normal')
        self.entry_reminder_tour.delete(0,'end')
        self.entry_reminder_tour.insert(0,self.update_remind)
        self.entry_reminder_tour.configure(state='disabled')

    def reminder_update(self):
       
        self.first=int(self.result_id_tour[6])
        self.second=int(self.spin_number_val.get())
        self.result=self.first-self.second
        
        if int(self.entry_reminder_tour.get())<int(self.spin_number_val.get()):
            self.messagebox.show_error('Error','Your Reminder Is Full')
            return False

        if not self.result<0:
            self.my_database.get_capacity(self.result,self.entry_id_tour.get())
           
            return True
        else:
            self.my_database.get_capacity(0,self.entry_id_tour.get())
       
            return False
    
    def save(self):
        if self.messagebox.ask_yes_no('Question', 'Are You Sure To Save This Informations'):    

            self.number = int(self.spin_number_val.get())
            self.reminde = int(self.entry_reminder_tour.get())
            self.reminde_update = self.reminde - self.number
            

            self.first_name = self.entry_first_name.get()
            self.last_name = self.entry_last_name.get()  
            
            self.national_code = self.db_val_national_code
            self.passport_code = self.db_val_passport_id
            self.phone_number = self.db_val_phone_number
            self.email = self.db_val_email
            
            self.tour_id = int(self.entry_id_tour.get())
            self.title = self.entry_title_tour.get()
            self.reminder_t = int(self.reminde_update)
            self.price = int(self.entry_price_tour.get())
            self.total_price = int(self.entry_total_price.get())
            self.paid_p = int(self.entry_paid.get())
            self.reminder_price = int(self.entry_reminder_price.get()) 

            #n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,gen,fathe,birth,age,country,provin,addre,attr,spacial,departure,destina,duration,minrequired):
      
            result = self.my_database.save_data_buy(
                self.national_code, self.first_name, self.last_name,
                self.passport_code, self.email, self.phone_number,
                self.tour_id, self.title, self.reminder_t, self.price,
                self.number, self.total_price, self.paid_p, self.reminder_price,
                self.db_val_gender,self.db_val_fathers_name,int(self.db_val_birth_year),
                int(self.db_val_age),self.db_val_country,self.db_val_province,
                self.db_val_address,self.db_val_attributes,self.db_val_spacial_needs,
                self.db_val_depurture,self.db_val_destination,int(self.db_val_duration_day),
                int(self.db_val_min_reqired),self.db_val_start,self.db_val_finish,self.db_val_status
            )

            if result==True:
                self.my_database.update_reminder(self.reminder_t,self.tour_id)
                self.search_tour()
                self.update_tree()
    
    def validate_paid(self):
        self.paid_p=self.entry_paid.get()
        self.paid_p=str(self.paid_p)
        try:    
            self.total_p=int(self.entry_total_price.get())
        except ValueError:
            self.messagebox.show_error('Validate Error','Total Price Is Empty')
            return False

        if len(self.paid_p)==0:
            self.messagebox.show_error('Validate Error','Your Paid Price Is Empty')
            return False
        elif not self.paid_p.isdigit():
            self.messagebox.show_error('Validate Error','Dont Use Letter In Paid Price')
            return False
        elif ' ' in self.paid_p:
            self.messagebox.show_error('Validate Error','Dont Use Space In Paid Price')
            return False
        elif int(self.paid_p)<0:
            self.messagebox.show_error('Validate Error','Please Enter The Plus Number')
            return False
        elif int(self.paid_p) > self.total_p:
            self.messagebox.show_error('Validate Error','Please Enter The Correct Number')
            return False
        elif int(self.paid_p)<(self.total_p//4):
            self.messagebox.show_error('Validate Error','You Must Enter The Number Biger Than 25% Of Total Price')
            return False
        

        else:
            return True

    def validate(self):
        d, e, b, c = True, True, True, True 
        if not self.status_check():
            return
        z=self.status_check()
        if self.choise.get() == 1:
            d = self.national_id_validate_de(self.entry_national_id.get())
            if not d: return
        elif self.choise.get() == 2:
            e = self.passport_id_validate(self.entry_passport_id.get())
            if not e: return
        elif self.choise.get() == 3:
            c = self.phone_number_validate(self.entry_phone_number.get())
            if not c: return
        elif self.choise.get() == 4:
            b = self.email_validate(self.entry_email.get())
            if not b: return
        else:
            self.messagebox.show_error('Validate Error', 'You Dont Choose A Radio Button')
            return 
        
        f = self.tour_validate(self.entry_id_tour.get())
        if not f: return
        a = self.validate_paid()
        if not a:
            return

        if str(self.entry_first_name.get())=='': 
            self.messagebox.show_error('Validate Error','Please Search The Correct Passenger')
            return
        else:
            h=True

        if int(self.entry_reminder_tour.get())<int(self.spin_number_val.get()):
            self.messagebox.show_error('Error','Your Reminder Is Full')
            return 


        
        if a and b and c and d and e and f and h and z :

            if self.save():
                self.reminder_update()
                self.reminder()
                self.clear()

        else:
            self.messagebox.show_error('Save Error', 'Cant Save Your Informations')


    def paid(self, e=None):
        self.calculate_reminder()

    def calculate_reminder(self):
        try:
            if int(self.entry_paid.get())<=0:
                return False
        except:
            return False
        try:
            total_price = int(self.entry_total_price.get())
        except:
            total_price = 0
        try:
            paid = int(self.entry_paid.get())
        except ValueError:
            paid = 0
        reminder = total_price - paid
        self.entry_reminder_price.configure(state='normal')
        self.entry_reminder_price.delete(0, 'end')
        self.entry_reminder_price.insert(0, str(reminder))
        self.entry_reminder_price.configure(state='disabled')

    def price_generate(self):
        try:
            self.price_get=self.entry_id_tour.get()
            self.result_id_tour=self.my_database.get_tour_id_tour(self.price_get)
            
            self.price=self.result_id_tour[5]
            self.number_p=int(self.spin_number_val.get())
            self.prices=self.price*self.number_p
            self.entry_total_price.configure(state='normal')
            self.entry_total_price.delete(0,'end')
            self.entry_total_price.insert(0,self.prices)
            self.entry_total_price.configure(state='disabled')
            self.entry_reminder_price.configure(state='normal')
            self.entry_reminder_price.delete(0,'end')
            self.entry_reminder_price.insert(0,'0')
            self.entry_reminder_price.configure(state='disabled')
            self.entry_paid.delete(0,'end')

        except:
            self.messagebox.show_error('Error','Please Search the Tour First')

    def status_check(self):
        try:
            self.status_db_tour=self.my_database.get_status_buy(self.entry_id_tour.get())
            
            if self.status_db_tour[0][0]=='Completed':
                self.messagebox.show_error('Tour Error','Cant Buy This Tour. This Tour Was Compelete')
               
                return False
            if self.status_db_tour[0][0]=='In Progress':
                self.messagebox.show_error('Tour Error','Cant Buy This Tour. This Tour Was In Progress')
           
                return False
            if self.status_db_tour[0][0]=='Cancelled':
                self.messagebox.show_error('Tour Error','Cant Buy This Tour. This Tour Was Cancelled')
           
                return False
            if self.status_db_tour[0][0]=='Pending':
           
                return True
        except Exception as e:
         
            self.messagebox.show_error('Error',f'Error: {e}')
            return False

    def search_tour(self):
        self.id_tour=self.entry_id_tour.get()
        if not self.tour_validate(self.id_tour):
            return
        else:
            self.result_id_tour=self.my_database.get_tour_id_tour(self.id_tour)
            if not self.result_id_tour:
                self.messagebox.show_error('Show','Your Id Tour Is InCorrect')
                return False
            else:
                self.db_val_tour_id=self.result_id_tour[0]
                self.db_val_title=self.result_id_tour[1]
                self.db_val_duration_day=self.result_id_tour[4]
                self.db_val_price=self.result_id_tour[5]
                self.db_val_depurture=self.result_id_tour[2]
                self.db_val_destination=self.result_id_tour[3]
                self.db_val_capacity=self.result_id_tour[6]
                self.db_val_min_reqired=self.result_id_tour[7]
                self.db_val_start=self.result_id_tour[8]
                self.db_val_finish=self.result_id_tour[9]
                self.db_val_status=self.result_id_tour[11]

                
                self.entry_title_tour.configure(state='normal')
                self.entry_title_tour.delete(0,"end")
                self.entry_title_tour.insert(0,self.result_id_tour[1])
                self.entry_title_tour.configure(state='disabled')

                self.entry_price_tour.configure(state='normal')
                self.entry_price_tour.delete(0,"end")
                self.entry_price_tour.insert(0,self.result_id_tour[5])
                self.entry_price_tour.configure(state='disabled')

                self.entry_reminder_tour.configure(state='normal')
                self.entry_reminder_tour.delete(0,"end")
                self.entry_reminder_tour.insert(0,self.result_id_tour[6])
                self.entry_reminder_tour.configure(state='disabled')
                
                if not self.status_check():
                    return
                else:
                    self.spin_number.configure(state='normal')
                    self.spin_number_val.set('1')
                    self.entry_paid.configure(state='normal')
                    self.entry_paid.delete(0,"end")
                    self.entry_reminder_price.configure(state='normal')
                    self.entry_reminder_price.delete(0,"end")
                    self.entry_reminder_price.configure(state='disabled')
    
    def get_value_passenger(self):
        if self.vlidate_radio==1:        
            self.generate=False
            self.national_id=self.entry_national_id.get()
            self.result=self.my_database.get_national_id_passengers(self.national_id)
            if not self.result:
                self.entry_first_name.configure(state='normal')
                self.entry_last_name.configure(state='normal')
                self.entry_first_name.delete(0,'end')
                self.entry_last_name.delete(0,'end')
                self.entry_first_name.configure(state='disabled')
                self.entry_last_name.configure(state='disabled')
                self.messagebox.show_error('Show','Your National Code Is InCorrect')
                self.generate=False
                return False
        if self.vlidate_radio==2:
            self.passport_id=self.entry_passport_id.get()
            self.result=self.my_database.get_passport_id_passengers(self.passport_id)
            if not self.result:
                self.entry_first_name.configure(state='normal')
                self.entry_last_name.configure(state='normal')
                self.entry_first_name.delete(0,'end')
                self.entry_last_name.delete(0,'end')
                self.entry_first_name.configure(state='disabled')
                self.entry_last_name.configure(state='disabled')
                self.messagebox.show_error('Show','Your Passport Id Is InCorrect')
                self.generate=False
                return False
        if self.vlidate_radio==3:
            self.phone_number=self.entry_phone_number.get()
            self.result=self.my_database.get_phone_number_passengers(self.phone_number)
            if not self.result:
                self.entry_first_name.configure(state='normal')
                self.entry_last_name.configure(state='normal')
                self.entry_first_name.delete(0,'end')
                self.entry_last_name.delete(0,'end')
                self.entry_first_name.configure(state='disabled')
                self.entry_last_name.configure(state='disabled')
                self.messagebox.show_error('Show','Your Phone Number Is InCorrect')
                self.generate=False
                return False
        if self.vlidate_radio==4:
            self.email=self.entry_email.get()
            self.result=self.my_database.get_email_passengers(self.email)
            if not self.result:
                self.entry_first_name.configure(state='normal')
                self.entry_last_name.configure(state='normal')
                self.entry_first_name.delete(0,'end')
                self.entry_last_name.delete(0,'end')
                self.entry_first_name.configure(state='disabled')
                self.entry_last_name.configure(state='disabled')
                self.messagebox.show_error('Show','Your Email Is InCorrect')
                self.generate=False
                return False
        
        
        self.entry_first_name.configure(state='normal')
        self.entry_first_name.delete(0,'end')
        self.entry_first_name.insert(0,self.result[1])
        self.entry_first_name.configure(state='disabled')
            
        self.entry_last_name.configure(state='normal')
        self.entry_last_name.delete(0,'end')
        self.entry_last_name.insert(0,self.result[2])
        self.entry_last_name.configure(state='disabled')
        self.generate=True
        self.db_val_national_code=self.result[0]
        self.db_val_first_name=self.result[1]
        self.db_val_last_name=self.result[2]
        self.db_val_passport_id=self.result[3]   
        self.db_val_gender=self.result[4]
        self.db_val_fathers_name=self.result[5]
        self.db_val_birth_year=self.result[6]
        self.db_val_age=self.result[7]
        self.db_val_phone_number=self.result[8]   
        self.db_val_email=self.result[9]
        self.db_val_country=self.result[10]
        self.db_val_province=self.result[11]
        self.db_val_address=self.result[12]
        self.db_val_attributes=self.result[13]
        self.db_val_spacial_needs=self.result[14]  

    def tour_validate(self,id_tour):
        id_tour = str(id_tour)
        if len(id_tour) == 0:
            self.messagebox.show_error('Validate Error', 'Your Tour ID is empty')
            return False
        elif not id_tour.isdigit():
            self.messagebox.show_error('Validate Error', 'Just use digits in Tour ID')
            return False
        elif ' ' in id_tour:
            self.messagebox.show_error('Validate Error', 'Do not use space in your Tour ID')
            return False
        else:
            return True
        
    def national_id_validate_de(self, n_id):
        n_id = str(n_id)
        if len(n_id) == 0:
            self.messagebox.show_error('Validate Error', 'Your National ID is empty')
            return False
        elif not n_id.isdigit():
            self.messagebox.show_error('Validate Error', 'Just use digits in National ID')
            return False
        elif ' ' in n_id:
            self.messagebox.show_error('Validate Error', 'Do not use space in your National ID')
            return False
        elif len(n_id) != 10:
            self.messagebox.show_error('Validate Error', 'You must enter exactly 10 digits in your National ID')
            return False
        else:
            return True
    
    def passport_id_validate(self,p_id):
        p_id = str(p_id)

        if len(p_id) == 0:
            self.messagebox.show_error('Validate Error','Your Passport Id Is Empty')
            return False
        elif ' ' in p_id:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your Passport Id')
            return False
        elif len(p_id) != 9:
            self.messagebox.show_error('Validate Error','You Must Enter The 9 Number In Your Passport Id')
            return False
        elif not p_id[0].isupper():
            self.messagebox.show_error('Validate Error', 'Just Start With Uppercase In Passport ID')
            return False
        else:
            return True

    def phone_number_validate(self,ph_num):
        ph_num = str(ph_num)

        if len(ph_num) == 0:
            self.messagebox.show_error('Validate Error','Your Phone Number Is Empty')
            return False
        elif ' ' in ph_num:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your Phone Number')
            return False
        elif not ph_num.isdigit():
            self.messagebox.show_error('Validate Error','Just Enter The Number In the Phone Number')
            return False
        elif len(ph_num) != 11:
            self.messagebox.show_error('Validate Error','Please enter the 11 numbers In Phone Number')
            return False
        elif not ph_num.startswith('09'):
            self.messagebox.show_error('Validate Error','Please Start The Phone Number With (09)')
            return False
        else:
            return True

    def email_validate(self,email):
        email = str(email)
        if len(email) == 0:
            self.messagebox.show_error('Validate Error','Your Email Is Empty')
            return False
        elif ' ' in email:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your Email')
            return False
        elif email.count('@') != 1:
            self.messagebox.show_error('Validate Error','Please enter The One @ In Your Email')
            return False
        elif email.count('.') < 1:
            self.messagebox.show_error('Validate Error','Please Enter At Least One ( . ) In Your Email')
            return False
        else:
            return True

    def search_passenger(self):
        if self.choise.get()==1:
            if self.national_id_validate_de(self.entry_national_id.get()):
                self.vlidate_radio=1
                self.get_value_passenger()

        if self.choise.get()==2:
            if self.passport_id_validate(self.entry_passport_id.get()):
                self.vlidate_radio=2
                self.get_value_passenger()
        
        if self.choise.get()==3:
            if self.phone_number_validate(self.entry_phone_number.get()):
                self.vlidate_radio=3
                self.get_value_passenger()

        if self.choise.get()==4:
            if self.email_validate(self.entry_email.get()):
                self.vlidate_radio=4
                self.get_value_passenger()
       
        if self.choise.get()==-1:
            self.messagebox.show_error('Validate Error','Please Choose The RaidoButton')

    def activate(self):

        self.entry_national_id.delete(0,'end')
        self.entry_passport_id.delete(0,'end')
        self.entry_phone_number.delete(0,'end')
        self.entry_email.delete(0,'end')
        
        self.entry_national_id.configure(state='disabled')
        self.entry_passport_id.configure(state='disabled')
        self.entry_phone_number.configure(state='disabled')
        self.entry_email.configure(state='disabled')
        
        
        if self.choise.get()==1:
            self.entry_national_id.configure(state='normal')
        
        elif self.choise.get()==2:
            self.entry_passport_id.configure(state='normal')
            
        elif self.choise.get()==3:
            self.entry_phone_number.configure(state='normal')
        
        elif self.choise.get()==4:
            self.entry_email.configure(state='normal')
    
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

        self.choise=ctk.IntVar()
        
        self.choise_national_id=ctk.CTkRadioButton(self.add_tab,text="National Code:",variable=self.choise,value=1,command=self.activate)
        self.choise_passport_id=ctk.CTkRadioButton(self.add_tab,text="ID Passport:",variable=self.choise,value=2,command=self.activate)
        self.choise_phone_number=ctk.CTkRadioButton(self.add_tab,text="Phone Number:",variable=self.choise,value=3,command=self.activate)
        self.choise_email=ctk.CTkRadioButton(self.add_tab,text="Email:",variable=self.choise,value=4,command=self.activate)

        self.entry_national_id=ctk.CTkEntry(self.add_tab,width=250,state='disabled')
        self.entry_passport_id=ctk.CTkEntry(self.add_tab,width=250,state='disabled')
        self.entry_phone_number=ctk.CTkEntry(self.add_tab,width=250,state='disabled')
        self.entry_email=ctk.CTkEntry(self.add_tab,width=250,state='disabled')

        self.first_name=ctk.CTkLabel(self.add_tab,text='First Name:',font=('Arial',13,))
        self.last_name=ctk.CTkLabel(self.add_tab,text='Last Name:',font=('Arial',13,))

        self.entry_first_name=ctk.CTkEntry(self.add_tab,width=250,text_color='#909090')
        self.entry_last_name=ctk.CTkEntry(self.add_tab,width=250,text_color='#909090')
        
        self.btn_show_passenger=ctk.CTkButton(self.add_tab,text='Show Passenger',width=750,corner_radius=150,command=self.search_passenger)

        self.label_id_tour=ctk.CTkLabel(self.add_tab,text='Tour ID:',font=('Arial',13,))
        self.label_title=ctk.CTkLabel(self.add_tab,text='Title:',font=('Arial',13,))
        self.label_reminder=ctk.CTkLabel(self.add_tab,text='Reminder:',font=('Arial',13,))
        self.label_price=ctk.CTkLabel(self.add_tab,text='Price:',font=('Arial',13,))

        self.entry_id_tour=ctk.CTkEntry(self.add_tab,width=250)
        self.entry_title_tour=ctk.CTkEntry(self.add_tab,width=250,state='disabled',text_color='#909090')
        self.entry_reminder_tour=ctk.CTkEntry(self.add_tab,width=250,state='disabled',text_color='#909090')
        self.entry_price_tour=ctk.CTkEntry(self.add_tab,width=250,state='disabled',text_color='#909090')

        self.btn_show_tour=ctk.CTkButton(self.add_tab,text='Show Tour',width=750,corner_radius=150,command=self.search_tour)

        self.label_number=ctk.CTkLabel(self.add_tab,text='Number:',font=('Arial',13,))
        self.label_total_price=ctk.CTkLabel(self.add_tab,text='Total Price:',font=('Arial',13,))
        self.label_paid=ctk.CTkLabel(self.add_tab,text='Paid:',font=('Arial',13,))
        self.label_reminder_price=ctk.CTkLabel(self.add_tab,text='Reminder Price:',font=('Arial',13,))

        self.spin_number_val = ctk.StringVar(value='0')
        self.spin_number = CTkSpinbox(self.add_tab,state='disabled',from_=1,to=199, increment=1,textvariable=self.spin_number_val,command=self.price_generate)
     
        self.entry_total_price=ctk.CTkEntry(self.add_tab,width=250,text_color='#909090')
        self.entry_paid=ctk.CTkEntry(self.add_tab,width=250,text_color='#909090')
        self.entry_paid.bind('<KeyRelease>',self.paid)
        self.entry_reminder_price=ctk.CTkEntry(self.add_tab,width=250,text_color='#909090')

        self.btn_save=ctk.CTkButton(self.add_tab,text='Save',width=250,corner_radius=150,command=self.validate)
        self.btn_clear=ctk.CTkButton(self.add_tab,text='Clear',width=250,corner_radius=150,command=self.clear)
        



        self.choise_de=ctk.IntVar()
        
        self.choise_national_id_search_de=ctk.CTkRadioButton(self.edit_tab,text="National Code:",variable=self.choise_de,value=1,command=self.activate_de)
        self.choise_passport_id_search_de=ctk.CTkRadioButton(self.edit_tab,text="ID Passport:",variable=self.choise_de,value=2,command=self.activate_de)
        self.choise_phone_number_search_de=ctk.CTkRadioButton(self.edit_tab,text="Phone Number:",variable=self.choise_de,value=3,command=self.activate_de)
        self.choise_email_search_de=ctk.CTkRadioButton(self.edit_tab,text="Email:",variable=self.choise_de,value=4,command=self.activate_de)
        self.label_tour=ctk.CTkLabel(self.edit_tab,text='Which Tour Id:',font=('Arial',13,))

        self.entry_national_id_search_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_passport_id_search_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_phone_number_search_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_email_search_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_tour_id_search_de=ctk.CTkEntry(self.edit_tab,width=250)       
        self.btn_search_de=ctk.CTkButton(self.edit_tab,text='Search',width=250,command=self.search)

        self.label_national_id_de=ctk.CTkLabel(self.edit_tab,text='National Code:',font=FONT13)
        self.label_passport_id_de=ctk.CTkLabel(self.edit_tab,text='Passport ID:',font=FONT13)
        self.label_phone_number_de=ctk.CTkLabel(self.edit_tab,text='Phone Number:',font=FONT13)
        self.label_email_de=ctk.CTkLabel(self.edit_tab,text='Email:',font=FONT13)
        self.label_first_name_de=ctk.CTkLabel(self.edit_tab,text='First Name:',font=FONT13)
        self.label_last_name_de=ctk.CTkLabel(self.edit_tab,text='Last Name:',font=FONT13)
        self.label_id_tour_de=ctk.CTkLabel(self.edit_tab,text='ID Tour:',font=FONT13)
        self.label_title_de=ctk.CTkLabel(self.edit_tab,text='Title:',font=FONT13)
        self.label_reminder_de=ctk.CTkLabel(self.edit_tab,text='Reminder:',font=FONT13)
        self.label_price_de=ctk.CTkLabel(self.edit_tab,text='Price:',font=FONT13)
        self.label_number_de=ctk.CTkLabel(self.edit_tab,text='Number:',font=FONT13)
        self.label_total_price_de=ctk.CTkLabel(self.edit_tab,text='Total Price:',font=FONT13)
        self.label_paid_de=ctk.CTkLabel(self.edit_tab,text='Paid:',font=FONT13)
        self.label_rminder_price_de=ctk.CTkLabel(self.edit_tab,text='Reminder Paice:',font=FONT13)

        self.entry_national_id_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_passport_id_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_phone_number_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_email_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_first_name_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_last_name_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_id_tour_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_title_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_reminder_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_price_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.spin_number_val_de = ctk.StringVar(value='1')

        self.entry_number_de=CTkSpinbox(self.edit_tab,from_=1,to=6,increment=1,textvariable=self.spin_number_val_de,state='disabled',command=self.price_generate_de)
        self.entry_total_price_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_paid_de=ctk.CTkEntry(self.edit_tab,width=250)
        self.entry_paid_de.bind('<KeyRelease>',self.paid_de)
        self.entry_rminder_price_de=ctk.CTkEntry(self.edit_tab,width=250)

        self.btn_edit_de=ctk.CTkButton(self.edit_tab,text='Edit',state='disabled',width=250,command=self.normal)
        self.btn_save_de=ctk.CTkButton(self.edit_tab,text='Save',state='disabled',width=250,command=self.val_edit)
        self.btn_delete_de=ctk.CTkButton(self.edit_tab,text='Delete',state='disabled',width=250,command=self.delete)

        self.entry_national_id_de.bind('<KeyRelease>',self.nation_edit_get)
        self.entry_id_tour_de.bind('<KeyRelease>',self.tour_edit_get)



        self.label_national_id_show=ctk.CTkLabel(self.show_tab,text='National Code:',font=FONT13)
        self.label_passport_id_show=ctk.CTkLabel(self.show_tab,text='passport ID:',font=FONT13)
        self.label_phone_number_show=ctk.CTkLabel(self.show_tab,text='Phone Number:',font=FONT13)
        self.label_email_show=ctk.CTkLabel(self.show_tab,text='Email:',font=FONT13)
        self.label_first_name_show=ctk.CTkLabel(self.show_tab,text='First Name:',font=FONT13)
        self.label_last_name_show=ctk.CTkLabel(self.show_tab,text='Last Name:',font=FONT13)
        self.label_tour_id_show=ctk.CTkLabel(self.show_tab,text='Tour ID:',font=FONT13)
        self.label_reminder_show=ctk.CTkLabel(self.show_tab,text='Reminder:',font=FONT13)

        self.entry_national_id_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_passport_id_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_phone_number_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_email_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_first_name_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_last_name_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_tour_id_show=ctk.CTkEntry(self.show_tab,width=250)
        self.entry_reminder_show=ctk.CTkEntry(self.show_tab,width=250)

        self.sheet = Sheet(
            self.show_tab,
            headers=[
        "National Code",
        "First Name",
        "Last Name",
        "Passport Id",
        "Email",
        "Phone Number",
        "Tour ID",
        "Title",
        "Reminder",
        "Price",
        "Number",
        "Total Price",
        "Paid",
        "Reminder Price",
        "Gender",
        "Fathers Name",
        "Birth Year",
        "Age",
        "Country",
        "Province",
        "Address",
        "Attributes",
        "Spacial Needs",
        "Departure",
        "Destination",
        "Duration Day",
        "Capacity",
        "Min Required",
        "Start Date",
        "Return Date",
        "Tour Status"],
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

        self.entry_national_id_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_passport_id_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_phone_number_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_email_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_first_name_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_last_name_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_tour_id_show.bind('<KeyRelease>',self.filter_data_live)
        self.entry_reminder_show.bind('<KeyRelease>',self.filter_data_live)
       
        self.update_tree()

        self.sheet.set_options(default_row_height=32)

        self.locate_widgets()

    def filter_data_live(self,e=None):
        s_natio = self.entry_national_id_show.get().lower().strip()
        s_pass = self.entry_passport_id_show.get().lower().strip()
        s_phon = self.entry_phone_number_show.get().lower().strip()
        s_email = self.entry_email_show.get().lower().strip()
        s_first = self.entry_first_name_show.get().lower().strip()
        s_last = self.entry_last_name_show.get().lower().strip()
        s_tour_i =self.entry_tour_id_show.get().lower().strip()
        s_remin = self.entry_reminder_show.get().lower().strip()


        all_buys = self.my_database.fetch_all_buys()

   
        for item in self.sheet.get_children():
            self.sheet.delete(item)

        filtered = []
        for row in all_buys:
   
            r_natio = str(row[0] or "").lower()
            r_first = str(row[1] or "").lower()
            r_last = str(row[2] or "").lower()
            r_pass = str(row[3] or "").lower()
            r_email = str(row[4] or "").lower()
            r_phon = str(row[5] or "").lower()
            r_tour_i = str(row[6] or "").lower()
            r_remin = str(row[8] or "").lower()

   
            if (s_natio in r_natio and 
                s_pass in r_pass and 
                s_phon in r_phon and 
                s_email in r_email and 
                s_first in r_first and 
                s_last in r_last and
                s_tour_i in r_tour_i and 
                s_remin in r_remin ):

                filtered.append(list(row))

        self.sheet.set_sheet_data(filtered)

    def update_tree(self):
        tour= self.my_database.fetch_all_buys()
        self.sheet.set_sheet_data(tour)
        widths = [120, 150, 150, 120, 200, 150, 100, 80, 150, 220, 120, 120, 300, 250, 300,250,250,250,250,250,250,250,250,250,250,250,250,250,250,250,250,250]

        self.sheet.set_column_widths(widths)

    def locate_widgets(self):
        self.tabview.grid(row=0,column=1,sticky="nsew",padx=2,pady=2)

        self.show_tab.grid_rowconfigure(1, weight=0)
        self.show_tab.grid_rowconfigure(2, weight=0)
        self.show_tab.grid_rowconfigure(3, weight=1)

        self.show_tab.grid_columnconfigure(0, weight=1)
        
        self.choise_national_id.grid(row=0,column=0,padx=25,pady=20)
        self.choise_passport_id.grid(row=0,column=2,padx=25,pady=20)
        self.choise_phone_number.grid(row=1,column=0,padx=25,pady=20)
        self.choise_email.grid(row=1,column=2,padx=25,pady=20)

        self.entry_national_id.grid(row=0,column=1,padx=20)
        self.entry_passport_id.grid(row=0,column=3,padx=40)
        self.entry_phone_number.grid(row=1,column=1,padx=20)
        self.entry_email.grid(row=1,column=3,padx=40)

        self.first_name.grid(row=2,column=0,pady=20)
        self.last_name.grid(row=2,column=2)

        self.entry_first_name.grid(row=2,column=1)
        self.entry_last_name.grid(row=2,column=3)

        self.btn_show_passenger.grid(row=3,column=0,padx=25,columnspan=4,pady=15)

        self.label_id_tour.grid(row=4,column=0,padx=25,pady=20)
        self.label_title.grid(row=4,column=2,padx=25,pady=20)
        self.label_reminder.grid(row=5,column=0,padx=25,pady=20)
        self.label_price.grid(row=5,column=2,padx=25,pady=20)

        self.entry_id_tour.grid(row=4,column=1)
        self.entry_title_tour.grid(row=4,column=3)
        self.entry_reminder_tour.grid(row=5,column=1)
        self.entry_price_tour.grid(row=5,column=3)

        self.btn_show_tour.grid(row=6,column=0,padx=25,pady=15,columnspan=4)

        self.label_number.grid(row=7,column=0,padx=25,pady=20)
        self.label_total_price.grid(row=7,column=2,padx=25,pady=20)
        self.label_paid.grid(row=8,column=0,padx=25,pady=20)
        self.label_reminder_price.grid(row=8,column=2,padx=25,pady=20)

        self.spin_number.grid(row=7,column=1,padx=20)
        self.entry_total_price.grid(row=7,column=3,padx=20)
        self.entry_paid.grid(row=8,column=1,padx=20)
        self.entry_reminder_price.grid(row=8,column=3,padx=20)

        self.btn_save.grid(row=9,column=0,sticky='w',padx=40,columnspan=4,pady=15)
        self.btn_clear.grid(row=9,column=3,sticky='e',padx=40,columnspan=4)

        self.choise_national_id_search_de.grid(row=0, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_national_id_search_de.grid(row=0, column=1, padx=(20,40))

        self.choise_passport_id_search_de.grid(row=0, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_passport_id_search_de.grid(row=0, column=3, padx=(20,25))

        self.choise_phone_number_search_de.grid(row=1, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_phone_number_search_de.grid(row=1, column=1, padx=(20,40))

        self.choise_email_search_de.grid(row=1, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_email_search_de.grid(row=1, column=3, padx=(20,25))

        self.label_tour.grid(row=2, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_tour_id_search_de.grid(row=2, column=1, padx=(20,40))

        self.btn_search_de.grid(row=2, column=2, columnspan=2, padx=25, pady=15, sticky="ew")

        self.label_national_id_de.grid(row=3, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_national_id_de.grid(row=3, column=1, padx=(20,40))

        self.label_passport_id_de.grid(row=3, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_passport_id_de.grid(row=3, column=3, padx=(20,25))

        self.label_phone_number_de.grid(row=4, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_phone_number_de.grid(row=4, column=1, padx=(20,40))

        self.label_email_de.grid(row=4, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_email_de.grid(row=4, column=3, padx=(20,25))

        self.label_first_name_de.grid(row=5, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_first_name_de.grid(row=5, column=1, padx=(20,40))

        self.label_last_name_de.grid(row=5, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_last_name_de.grid(row=5, column=3, padx=(20,25))

        self.label_id_tour_de.grid(row=6, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_id_tour_de.grid(row=6, column=1, padx=(20,40))

        self.label_title_de.grid(row=6, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_title_de.grid(row=6, column=3, padx=(20,25))

        self.label_reminder_de.grid(row=7, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_reminder_de.grid(row=7, column=1, padx=(20,40))

        self.label_price_de.grid(row=7, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_price_de.grid(row=7, column=3, padx=(20,25))

        self.label_number_de.grid(row=8, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_number_de.grid(row=8, column=1, padx=(20,40))

        self.label_total_price_de.grid(row=8, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_total_price_de.grid(row=8, column=3, padx=(20,25))

        self.label_paid_de.grid(row=9, column=0, padx=(20,10), pady=15, sticky="w")
        self.entry_paid_de.grid(row=9, column=1, padx=(20,40))

        self.label_rminder_price_de.grid(row=9, column=2, padx=(20,10), pady=15, sticky="w")
        self.entry_rminder_price_de.grid(row=9, column=3, padx=(20,25))

        self.btn_save_de.grid(row=10,column=0,pady=25,padx=100,columnspan=10)
        self.btn_edit_de.grid(row=10,column=0,pady=25,padx=20,columnspan=2,sticky='w')
        self.btn_delete_de.grid(row=10,column=3,pady=20,padx=20,columnspan=2,sticky='e')

        self.label_national_id_show.grid(row=0,column=0,pady=20,padx=40)
        self.label_passport_id_show.grid(row=0,column=2,pady=20,padx=40)
        self.label_phone_number_show.grid(row=1,column=0,pady=20,padx=40)
        self.label_email_show.grid(row=1,column=2,pady=20,padx=40)
        self.label_first_name_show.grid(row=2,column=0,pady=20,padx=40)
        self.label_last_name_show.grid(row=2,column=2,pady=20,padx=40)
        self.label_tour_id_show.grid(row=3,column=0,pady=20,padx=40)
        self.label_reminder_show.grid(row=3,column=2,pady=20,padx=40)

        self.entry_national_id_show.grid(row=0,column=1)
        self.entry_passport_id_show.grid(row=0,column=3)
        self.entry_phone_number_show.grid(row=1,column=1)
        self.entry_email_show.grid(row=1,column=3)
        self.entry_first_name_show.grid(row=2,column=1)
        self.entry_last_name_show.grid(row=2,column=3)
        self.entry_tour_id_show.grid(row=3,column=1)
        self.entry_reminder_show.grid(row=3,column=3)

        self.sheet.grid(row=4,column=0,padx=20,columnspan=4,sticky='we')