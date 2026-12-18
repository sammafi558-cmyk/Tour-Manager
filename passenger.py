from tkinter import ttk
from tksheet import Sheet
import customtkinter as ctk
import jdatetime
import database
import messagebox
from full_settings import *

class Passenger():

    def delete(self):
        self.data=self.result[0]
        if self.messagebox.ask_yes_no('Question','Are You Sure To Delete Passenger?'):
            bool=self.my_database.delete_passenger(self.data)

            if bool:
                self.messagebox.show_info('Delete','Your Information Delete Is Complete')
                self.update_tree()

    def phone_number_validate_D(self,ph_num):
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


    def national_id_validate_D(self,n_id):
        n_id = str(n_id)

        if len(n_id) == 0:
            self.messagebox.show_error('Validate Error','Your National Id Is Empty')
            return False
        elif ' ' in n_id:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your National Id')
            return False
        elif not n_id.isdigit():
            self.messagebox.show_error('Validate Error','Just Use Digits In National Id')
            return False
        elif len(n_id) != 10:
            self.messagebox.show_error('Validate Error','You Must Enter The 10 Number In Your National Id')
            return False
        else:
            return True
        

    def passport_id_validate_D(self,p_id):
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
    

    def name_validate_D(self,name):
        name = str(name)

        if len(name) == 0:
            self.messagebox.show_error('Validate Error','Your Name Is Empty')
            return False
        elif name.isspace():
            self.messagebox.show_error('Validate Error','Dont Fill Your Name With Space')
            return False
        elif any(char.isdigit() for char in name):
            self.messagebox.show_error('Validate Error','Dont Use Digits In Your Name')
            return False
        elif len(name.strip()) < 2:
            self.messagebox.show_error('Validate Error','Your Name Is Too Short')
            return False
        else:
            return True

            
    def last_name_validate_D(self,lname):
        lname = str(lname)
        if len(lname) == 0:
            self.messagebox.show_error('Validate Error','Your Last Name Is Empty')
            return False
        elif lname.isspace():
            self.messagebox.show_error('Validate Error','Dont Fill Your Last Name With Space')
            return False
        elif any(i.isdigit() for i in lname):
            self.messagebox.show_error('Validate Error','Dont Use Digits In Your Last Name')
            return False
        elif len(lname.strip()) < 4:
            self.messagebox.show_error('Validate Error','Your Last Name Is Too Short')
            return False
        else:
            return True


    def gender_validate_D(self,gender_value):
        gender_value = self.gender.get()
        if gender_value == -1:
            self.messagebox.show_error('Validate Error', 'Please Choose One Of The Genders')
            return False
        else:
            return True
        

    def fathers_name_validate_D(self,father_name):
        father_name = str(father_name)
        if len(father_name) == 0:
            self.messagebox.show_error('Validate Error','Your Fathers Name Is Empty')
            return False
        elif father_name.isspace():
            self.messagebox.show_error('Validate Error','Dont Fill Your Fathers Name With Space')
            return False
        elif any(char.isdigit() for char in father_name):
            self.messagebox.show_error('Validate Error','Dont Use Digits In Your Fathers Name')
            return False
        elif len(father_name.strip()) < 2:
            self.messagebox.show_error('Validate Error','Your Father Name Is Too Short')
            return False
        elif father_name == self.entry_frist_name_ed.get():
            self.messagebox.show_error('Validate Error','Please Enter The Different Name In Fathers Name')
            return False
        else:
            return True
        

    def birth_year_validate_D(self,year):
        year = str(year)

        if len(year) == 0:
            self.messagebox.show_error('Validate Error','Your Birth Date Is Empty')
            return False
        elif ' ' in year:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your Birth Date')
            return False
        elif not year.isdigit():
            self.messagebox.show_error('Validate Error','Just Enter The Number In the Birth Date')
            return False
        elif not (1305 <= int(year) <= 1405 or 1926 <= int(year) <= 2026):
            self.messagebox.show_error('Validate Error','Please enter the number between the (1926-2026) or (1305-1405) For Your Birth Date')
            return False
        else:
            return True

        
    def email_validate_D(self,email):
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
        

    def comboboxs_validate_D(self, country_value, province_value):
        province_value = self.province_var_de.get()
        country_value = self.country_var_de.get()

        if province_value == '':
            self.messagebox.show_error('Validate Error', 'Please Choose The Province')
            return False

        if country_value == '':
            self.messagebox.show_error('Validate Error', 'Please Choose The Country')
            return False

        return True

        
        
    def address_validate_D(self,address):
        address = str(address)
        if len(address.strip()) == 0:
            self.messagebox.show_error('Validate Error','Your Address Is Empty')
            return False
        if address.isspace():
            self.messagebox.show_error('Validate Error','Cannot Contain Address Only With Spaces')
            return False
        return True
            
        
    def check_box1_validate_D(self):
        self.choises = [
            self.attribute_tour_guide_de,
            self.attribute_insurance_de,
            self.attribute_transfer_de,
            self.attribute_book_hotel_de,
            self.attribute_vip_de
        ]

        selected = [var.get() for var in self.choises]

        if sum(selected) > 3:
            self.messagebox.show_error('Validate Error', 'Please Choose Maximum 3 Options')
            return False
        else:
            return True

    def disabled(self):
        self.btn_delete_de.configure(state='normal')
        self.btn_save_de.configure(state='disabled')

        widgets=[self.entry_national_id_ed,
        self.entry_id_passport_ed,
        self.entry_phone_number_ed,
        self.entry_email_ed,
        self.entry_frist_name_ed,
        self.entry_last_name_ed,
        self.entry_birth_year_ed,
        self.entry_address_ed,
        self.entry_fathers_name_ed,
        self.gen_female_deletedit,
        self.gen_male_deletedit,
        self.gen_other_deletedit,
        self.country_combobox_de,
        self.province_combobox_de,
        self.checkbox_wheelchair_de,
        self.checkbox_childset_de,
        self.checkbox_extera_luggage_de, 
        self.checkbox_pet_friendly_de,
        self.checkbox_vip_de, 
        self.checkbox_book_hotel_de,
        self.checkbox_transfer_de, 
        self.checkbox_insurance_de,
        self.checkbox_tourguide_de,]
        for i in widgets:
            i.configure(state='disabled',text_color='#909090')

    def gen_validate_d(self):
        selected_gender_value = int(self.gen_deletedit.get())
        if selected_gender_value == 4:
            self.gender_s_ed = 'Male'
            return True
        if selected_gender_value == 5:
            self.gender_s_ed = 'Female'
            return True
        if selected_gender_value == 6:
            self.gender_s_ed = 'Other'
            return True
        if self.gen_deletedit.get()==-1:
            self.messagebox.show_error('validate','Please Chosse Any One')
            return False

    def age_validate_d(self):
        self.birth_yea=self.entry_birth_year_ed.get()
        if int(self.birth_yea)>=1305 and int(self.birth_yea)<1405:
            self.age=1405-int(self.birth_yea)
            self.entry_age_ed.configure(state='normal')
            self.entry_age_ed.delete(0,'end')
            self.entry_age_ed.insert(0,self.age)
            self.entry_age_ed.configure(state='disabled')
            return True
        
        if int(self.birth_yea)>=1926 and int(self.birth_yea)<2026:
            self.age=2026-int(self.birth_yea)
            self.entry_age_ed.configure(state='normal')
            self.entry_age_ed.delete(0,'end')
            self.entry_age_ed.insert(0,self.age)
            self.entry_age_ed.configure(state='disabled')
            return True
        
        else:
            return False

    def update(self):
        
        self.name_s = self.entry_frist_name_ed.get()
        if not self.name_validate_D(self.name_s):
            return
        
        a=self.name_validate_D(self.name_s)

        self.last_name_s = self.entry_last_name_ed.get()
        if not self.last_name_validate_D(self.last_name_s):
            return
        
        b=self.last_name_validate_D(self.last_name_s)

        self.national_id_s = self.entry_national_id_ed.get()
        if not self.national_id_validate_de(self.national_id_s):
            return
        
        c=self.national_id_validate_de(self.national_id_s)


        self.passport_id_s = self.entry_id_passport_ed.get()
        if not self.passport_id_validate_D(self.passport_id_s):
            return
        
        d=self.passport_id_validate_D(self.passport_id_s)

        self.fathers_name_s = self.entry_fathers_name_ed.get()
        if not self.fathers_name_validate_D(self.fathers_name_s):
            return

        e=self.fathers_name_validate_D(self.fathers_name_s)
        
        self.email_s = self.entry_email_ed.get()
        if not self.email_validate_D(self.email_s):
            return
        
        f=self.email_validate_D(self.email_s)

        self.birth_year_s_d = int(self.entry_birth_year_ed.get())
        if not self.birth_year_validate_D(self.birth_year_s_d):
            return
        
        g=self.birth_year_validate_D(self.birth_year_s_d)

        self.phone_number_s = self.entry_phone_number_ed.get()
        if not self.phone_number_validate_D(self.phone_number_s):
            return
        
        h=self.phone_number_validate_D(self.phone_number_s)

        self.address_s = self.entry_address_ed.get()
        if not self.address_validate_D(self.address_s):
            return
        
        i=self.address_validate_D(self.address_s)

        
            

        self.country_s = self.country_combobox_de.get()
        self.province_s = self.province_combobox_de.get()
        if not self.comboboxs_validate_D(self.country_s,self.province_s):
            return
        
        j=self.comboboxs_validate_D(self.country_s,self.province_s)

        
        attributes = []
        if self.attribute_tour_guide_de.get() == 1: attributes.append("Tour Guide")
        if self.attribute_insurance_de.get() == 1: attributes.append("Insurance")
        if self.attribute_transfer_de.get() == 1: attributes.append("Transfer")
        if self.attribute_book_hotel_de.get() == 1: attributes.append("Book Hotel")
        if self.attribute_vip_de.get() == 1: attributes.append("VIP")
        attributes = "', '".join(attributes)
        self.attributes_s = f"('{attributes}')"

        
        special_needs = []
        if self.special_needs_pet_friendly_de.get() == 1: special_needs.append("Pet Friendly")
        if self.special_needs_extera_lg_de.get() == 1: special_needs.append("Extra Luggage")
        if self.special_needs_childset_de.get() == 1: special_needs.append("Child Set")
        if self.special_needs_wheelchair_de.get() == 1: special_needs.append("Wheelchair")
        special_needs = "', '".join(special_needs)
        self.spacial_needs_s = f"('{special_needs}')"

        self.data=self.result[0]

        if not self.check_box1_validate_D():
            return
        l=self.check_box1_validate_D()

        if not self.gen_validate_d():
            return
        k=self.gen_validate_d()
        
        
        if not self.age_validate_d():
            return
        s=self.age_validate_d()
        
        if int(self.entry_birth_year_ed.get())>=1305 and int(self.entry_birth_year_ed.get())<1405:
            self.birth_year_up=jdatetime.date(int(self.entry_birth_year_ed.get()),1,1).togregorian().year
        else:
            self.birth_year_up=int(self.entry_birth_year_ed.get())
        if all([a, b, c, d, e, f, g, h, i, j, l,k,s]):
            self.update_save()

    def update_save(self):
        if self.messagebox.ask_yes_no('Edit Question','Are You Sure To Edit This Informations?'):
            if self.my_database.update_passenger(
                self.data,self.national_id_s, self.name_s, self.last_name_s, self.passport_id_s,
                self.gender_s_ed, self.fathers_name_s, self.birth_year_up, self.age,
                self.phone_number_s, self.email_s, self.country_s, self.province_s,
                self.address_s, (self.attributes_s), (self.spacial_needs_s)):
                self.update_tree()
                self.disabled()
                nation=self.entry_national_id_ed.get()
                
                self.entry_national_id_de.delete(0,'end')
                self.entry_national_id_de.insert(0,nation)


    def edit(self):
        self.btn_delete_de.configure(state='disabled')
        self.btn_save_de.configure(state='normal')

        self.entry_national_id_ed.configure(state='normal',text_color="#ffffff")
        self.entry_id_passport_ed.configure(state='normal',text_color='#ffffff')
        self.entry_phone_number_ed.configure(state='normal',text_color='#ffffff')
        self.entry_email_ed.configure(state='normal',text_color='#ffffff')
        self.entry_frist_name_ed.configure(state='normal',text_color='#ffffff')
        self.entry_last_name_ed.configure(state='normal',text_color='#ffffff')
        self.entry_birth_year_ed.configure(state='normal',text_color='#ffffff')
        self.entry_address_ed.configure(state='normal',text_color='#ffffff')
        self.entry_fathers_name_ed.configure(state='normal',text_color='#ffffff')
        self.gen_female_deletedit.configure(state='normal',text_color='#ffffff')
        self.gen_male_deletedit.configure(state='normal',text_color='#ffffff')
        self.gen_other_deletedit.configure(state='normal',text_color='#ffffff')
        self.country_combobox_de.configure(state='normal',text_color='#ffffff')
        self.province_combobox_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_wheelchair_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_childset_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_extera_luggage_de.configure(state='normal',text_color='#ffffff') 
        self.checkbox_pet_friendly_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_vip_de.configure(state='normal',text_color='#ffffff') 
        self.checkbox_book_hotel_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_transfer_de.configure(state='normal',text_color='#ffffff') 
        self.checkbox_insurance_de.configure(state='normal',text_color='#ffffff')
        self.checkbox_tourguide_de.configure(state='normal',text_color='#ffffff')

    def show_val(self):
        if self.get_value==1:
            self.national_id=self.entry_national_id_de.get()
            self.result=self.my_database.show_data_n_id(self.national_id)
            if not self.result:
                self.messagebox.show_error('Show','Your National Id Is InCorrect')
                return
        if self.get_value==2:
            self.passport_id=self.entry_passport_id_de.get()
            self.result=self.my_database.show_data_id_p(self.passport_id)
            if not self.result:
                self.messagebox.show_error('Show','Your Passport Is InCorrect')
                return
        if self.get_value==3:
            self.phone_number=self.entry_phone_number_de.get()
            self.result=self.my_database.show_data_phone_number(self.phone_number)
            if not self.result:
                self.messagebox.show_error('Show','Your Phone Number Is InCorrect')
                return
        if self.get_value==4:
            self.email=self.entry_email_de.get()
            self.result=self.my_database.show_data_email(self.email)
            if not self.result:
                self.messagebox.show_error('Show','Your Email Is InCorrect')
                return


        if self.result!=None: 
            self.entry_national_id_ed.configure(state='normal')
            self.entry_national_id_ed.delete(0, 'end')
            self.entry_national_id_ed.insert(0, self.result[0])
            self.entry_national_id_ed.configure(state='disabled')
            
            self.entry_id_passport_ed.configure(state='normal')
            self.entry_id_passport_ed.delete(0, 'end')
            self.entry_id_passport_ed.insert(0, self.result[3])
            self.entry_id_passport_ed.configure(state='disabled')
        
            self.entry_frist_name_ed.configure(state='normal')
            self.entry_frist_name_ed.delete(0, 'end')
            self.entry_frist_name_ed.insert(0, self.result[1])
            self.entry_frist_name_ed.configure(state='disabled')
        
            self.entry_last_name_ed.configure(state='normal')
            self.entry_last_name_ed.delete(0, 'end')
            self.entry_last_name_ed.insert(0, self.result[2])
            self.entry_last_name_ed.configure(state='disabled')
        
        
            self.country_combobox_de.configure(state='normal')
            self.country_combobox_de.set('')
            self.country_var_de.set(self.result[10])
            self.country_combobox_de.configure(state='disabled')
            
            self.province_combobox_de.configure(state='normal')
            self.province_combobox_de.set('')
            self.province_var_de.set(self.result[11])
            self.province_combobox_de.configure(state='disabled')
            
            self.entry_fathers_name_ed.configure(state='normal')
            self.entry_fathers_name_ed.delete(0, 'end')
            self.entry_fathers_name_ed.insert(0, self.result[5])
            self.entry_fathers_name_ed.configure(state='disabled')
            
            self.entry_birth_year_ed.configure(state='normal')
            self.entry_birth_year_ed.delete(0, 'end')
            self.entry_birth_year_ed.insert(0, self.result[6])
            self.entry_birth_year_ed.configure(state='disabled')

            
            self.entry_age_ed.configure(state='normal')
            self.entry_age_ed.delete(0, 'end')
            self.entry_age_ed.insert(0, self.result[7])
            self.entry_age_ed.configure(state='disabled')
            
            self.entry_phone_number_ed.configure(state='normal')
            self.entry_phone_number_ed.delete(0, 'end')
            self.entry_phone_number_ed.insert(0, self.result[8])
            self.entry_phone_number_ed.configure(state='disabled')
            
            self.entry_email_ed.configure(state='normal')
            self.entry_email_ed.delete(0, 'end')
            self.entry_email_ed.insert(0, self.result[9])
            self.entry_email_ed.configure(state='disabled')

            self.entry_address_ed.configure(state='normal')
            self.entry_address_ed.delete(0, 'end')
            self.entry_address_ed.insert(0, self.result[12])
            self.entry_address_ed.configure(state='disabled')
            
            self.gen_deletedit.set(-1)
            if self.result[4]=='Male':
                self.gen_male_deletedit.configure(state='normal')
                self.gen_deletedit.set(4)
                self.gen_male_deletedit.configure(state='disabled')
            elif self.result[4]=='Female':
                self.gen_female_deletedit.configure(state='normal')
                self.gen_deletedit.set(5)
                self.gen_female_deletedit.configure(state='disabled')
            else:
                self.gen_other_deletedit.configure(state='normal')
                self.gen_deletedit.set(6)
                self.gen_other_deletedit.configure(state='disabled')

            self.special_needs_wheelchair_de.set(0)
            self.special_needs_childset_de.set(0)
            self.special_needs_extera_lg_de.set(0) 
            self.special_needs_pet_friendly_de.set(0)
            self.attribute_vip_de.set(0) 
            self.attribute_book_hotel_de.set(0)
            self.attribute_transfer_de.set(0) 
            self.attribute_insurance_de.set(0)
            self.attribute_tour_guide_de.set(0)
            
            self.checkbox_wheelchair_de.configure(state='normal')
            self.checkbox_childset_de.configure(state='normal')
            self.checkbox_extera_luggage_de.configure(state='normal') 
            self.checkbox_pet_friendly_de.configure(state='normal')
            self.checkbox_vip_de.configure(state='normal') 
            self.checkbox_book_hotel_de.configure(state='normal')
            self.checkbox_transfer_de.configure(state='normal') 
            self.checkbox_insurance_de.configure(state='normal')
            self.checkbox_tourguide_de.configure(state='normal')

            if 'VIP' in self.result[13]:
                self.attribute_vip_de.set(1)
            if 'Book Hotel' in self.result[13]:
                self.attribute_book_hotel_de.set(1)
            if 'Transfer' in self.result[13]:
                self.attribute_transfer_de.set(1)
            if 'Insurance' in self.result[13]:
                self.attribute_insurance_de.set(1)
            if 'Tour Guide' in self.result[13]:
                self.attribute_tour_guide_de.set(1)
            
            if 'Wheelchair' in self.result[14]:
                self.special_needs_wheelchair_de.set(1)
            if 'Child Set' in self.result[14]:
                self.special_needs_childset_de.set(1)
            if 'Extra Luggage' in self.result[14]:
                self.special_needs_extera_lg_de.set(1) 
            if 'Pet Friendly' in self.result[14]:
                self.special_needs_pet_friendly_de.set(1)

            self.checkbox_wheelchair_de.configure(state='disabled')
            self.checkbox_childset_de.configure(state='disabled')
            self.checkbox_extera_luggage_de.configure(state='disabled') 
            self.checkbox_pet_friendly_de.configure(state='disabled')
            self.checkbox_vip_de.configure(state='disabled') 
            self.checkbox_book_hotel_de.configure(state='disabled')
            self.checkbox_transfer_de.configure(state='disabled') 
            self.checkbox_insurance_de.configure(state='disabled')
            self.checkbox_tourguide_de.configure(state='disabled')

            self.btn_edit_de.configure(state='normal')
            self.btn_delete_de.configure(state='normal')
                
            self.btn_edit_de.configure(state='normal')
            self.btn_delete_de.configure(state='normal')

    def national_id_validate_de(self, n_id):
        n_id = str(n_id).strip()
        if len(n_id) == 0:
            self.messagebox.show_error('Validate Error', 'Your National ID is empty')
            return False
        elif ' ' in n_id:
            self.messagebox.show_error('Validate Error', 'Do not use space in your National ID')
            return False
        elif not n_id.isdigit():
            self.messagebox.show_error('Validate Error', 'Just use digits in National ID')
            return False
        elif len(n_id) != 10:
            self.messagebox.show_error('Validate Error', 'You must enter exactly 10 digits in your National ID')
            return False
        else:
            return True

    def search(self):
        widgets=[self.entry_national_id_ed,self.entry_id_passport_ed,
        self.entry_phone_number_ed,self.entry_email_ed,self.entry_frist_name_ed,
        self.entry_last_name_ed,self.entry_birth_year_ed,self.entry_address_ed,
        self.entry_fathers_name_ed,self.gen_female_deletedit,self.gen_male_deletedit,
        self.gen_other_deletedit,self.country_combobox_de,self.province_combobox_de,
        self.checkbox_wheelchair_de,self.checkbox_childset_de,self.checkbox_extera_luggage_de,
        self.checkbox_pet_friendly_de,self.checkbox_vip_de, self.checkbox_book_hotel_de,
        self.checkbox_transfer_de, self.checkbox_insurance_de,self.checkbox_tourguide_de]
        for i in widgets:
            i.configure(text_color='#909090')

        if self.choise.get()==1:
            if self.national_id_validate_de(self.entry_national_id_de.get()):
                self.get_value=1
                self.show_val()       
        if self.choise.get()==2:
            if self.passport_id_validate(self.entry_passport_id_de.get()):
                self.get_value=2
                self.show_val()
        if self.choise.get()==3:
            if self.phone_number_validate(self.entry_phone_number_de.get()):
                self.get_value=3
                self.show_val()
        if self.choise.get()==4:
            if self.email_validate(self.entry_email_de.get()):
                self.get_value=4
                self.show_val()

    def activate(self):
        
        self.entry_national_id_de.delete(0,'end')
        self.entry_passport_id_de.delete(0,'end')
        self.entry_phone_number_de.delete(0,'end')
        self.entry_email_de.delete(0,'end')
        
        self.entry_national_id_de.configure(state='disabled')
        self.entry_passport_id_de.configure(state='disabled')
        self.entry_phone_number_de.configure(state='disabled')
        self.entry_email_de.configure(state='disabled')
        
        
        if self.choise.get()==1:
            self.entry_national_id_de.configure(state='normal')
        
        elif self.choise.get()==2:
            self.entry_passport_id_de.configure(state='normal')
            
        elif self.choise.get()==3:
            self.entry_phone_number_de.configure(state='normal')
        
        elif self.choise.get()==4:
            self.entry_email_de.configure(state='normal')


    def save(self):
        if self.messagebox.ask_yes_no('Question','Are You Sure To Save Information?'):
            self.name_s = self.entry_frist_name.get()
            self.last_name_s = self.entry_last_name.get()
            self.national_id_s = self.entry_national_id.get()
            self.passport_id_s = self.entry_id_passport.get()
            self.fathers_name_s = self.entry_fathers_name.get()
            self.email_s = self.entry_email.get()
            self.birth_year_s = jdatetime.date(int(self.entry_birth_year.get()),1,1).togregorian().year
            self.age_s = int(self.entry_age.get())
            self.phone_number_s = self.entry_phone_number.get()
            self.address_s = self.entry_address.get()

            
            gender_value = self.gender.get()
            if gender_value == 1:
                self.gender_s = 'Male'
            elif gender_value == 2:
                self.gender_s = 'Female'
            else:
                self.gender_s = 'Other'
            

            
            self.country_S = self.country_var.get()
            self.province_s = self.province_var.get()

            
            attributes = []
            if self.attribute_tour_guide.get() == 1: attributes.append("Tour Guide")
            if self.attribute_insurance.get() == 1: attributes.append("Insurance")
            if self.attribute_transfer.get() == 1: attributes.append("Transfer")
            if self.attribute_book_hotel.get() == 1: attributes.append("Book Hotel")
            if self.attribute_vip.get() == 1: attributes.append("VIP")
            attributes = "', '".join(attributes)
            self.attributes_s = f"('{attributes}')"

            
            special_needs = []
            if self.special_needs_pet_friendly.get() == 1: special_needs.append("Pet Friendly")
            if self.special_needs_extera_lg.get() == 1: special_needs.append("Extra Luggage")
            if self.special_needs_childset.get() == 1: special_needs.append("Child Set")
            if self.special_needs_wheelchair.get() == 1: special_needs.append("Wheelchair")
            special_needs = "', '".join(special_needs)
            self.spacial_needs_s = f"('{special_needs}')"
            
            self.my_database.save_data(
                self.national_id_s, self.name_s, self.last_name_s, self.passport_id_s,
                self.gender_s, self.fathers_name_s, self.birth_year_s, self.age_s,
                self.phone_number_s, self.email_s, self.country_S, self.province_s,
                self.address_s, (self.attributes_s), (self.spacial_needs_s)
            )

            self.clear()
            self.update_tree()
    
    def national_id_validate(self,n_id):
        n_id=str(n_id)
        if len(n_id)==0:
            self.messagebox.show_error('Validate Error','Your National Id Is Empty')
            return
        if n_id.isspace():
            self.messagebox.show_error('Validate Error','National Id Cannot Contain Only Spaces')
            return
        elif not n_id.isdigit():
            self.messagebox.show_error('Validate Error','Just Use Digits In National Id')
            return 
        elif ' ' in n_id:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your National Id')
            return
        elif len(n_id)!=10:
            self.messagebox.show_error('Validate Error','You Must Enter The 10 Number In Your National Id')
            return
        else:
            return True
        
    def passport_id_validate(self,p_id):
        p_id = str(p_id)
        if len(p_id)==0:
            self.messagebox.show_error('Validate Error','Your Passport Id Is Empty')
            return
        elif not p_id[0].isupper():
            self.messagebox.show_error      ('Validate Error', 'Just Start With Uppercase In Passport ID')
            return 
        elif ' ' in p_id:
            self.messagebox.show_error('Validate Error','Dont Use Space In Your  Passport Id')
            return
        elif len(p_id)!=9:
            self.messagebox.show_error('Validate Error','You Must Enter The 9 Number In Your  Passport Id')
            return
        else:
            return True
    
    def name_validate(self,name):
        name=str(name)
        if len(name)==0:
            self.messagebox.show_error('Validate Error','First Name Is Empty')
            return
        elif name.isspace():
            self.messagebox.show_error('Validate Error','First Name Cannot Contain Only Spaces')
            return
        elif name.isdigit():
            self.messagebox.show_error('Validate Error','First Name Cannot Contain With Digits')
            return 
        elif len(name)<2:
            self.messagebox.show_error('Validate Error','First Name Is Too Short')
            return
        else:
            return True
        
    def last_name_validate(self,lname):
        lname=str(lname)
        if len(lname)==0:
            self.messagebox.show_error('Validate Error','Last Name Is Empty')
            return
        elif lname.isspace():
            self.messagebox.show_error('Validate Error','Last Name Cannot Contain Only Spaces')
            return
        elif lname.isdigit():
            self.messagebox.show_error('Validate Error','Last Name Cannot Contain With Digits')
            return 
        elif len(lname)<4:
            self.messagebox.show_error('Validate Error','Last Name Is Too Short')
            return
        else:
            return True

    def gender_validate(self,gender_value):
        gender_value = self.gender.get()
        if gender_value == -1:
            self.messagebox.show_error('Validate Error', 'Please Select A Gender')
            return 
        else:
            return True
        
    def fathers_name_validate(self,father_name):
        father_name=str(father_name)
        if len(father_name)==0:
            self.messagebox.show_error('Validate Error','Father\'s Name Is Empty')
            return
        elif father_name.isspace():
            self.messagebox.show_error('Validate Error','Father\'s Name Cannot Contain Only Spaces')
            return
        elif father_name.isdigit():
            self.messagebox.show_error('Validate Error','Father\'s Name Cannot Contain With Digits')
            return 
        elif len(father_name)<2:
            self.messagebox.show_error('Validate Error','Father\'s Name Is Too Short')
            return
        elif father_name.strip().lower()==self.entry_frist_name.get().strip().lower():
            self.messagebox.show_error('Validate Error','Father\'s Name Must Be Different From The First Name')
        else:
            return True
        
    def birth_year_validate(self,year):
        if len(str(year))==4:
            if not str(year).isdigit():
                self.messagebox.show_error('Validate Error','Just Enter The Number In the Birth Date')
                return 
            elif len(str(year))==0:
                self.messagebox.show_error('Validate Error','Your Birth Date Is Empty')
                return
            elif ' ' in str(year):
                self.messagebox.show_error('Validate Error','Dont Use Space In Your Brith Date')
                return
            elif not (1305 <= int(year) <= 1405 or 1926 <= int(year) <= 2026):
                self.messagebox.show_error('Validate Error','Please enter the number between the (1926-2026)or(1305-1405) For Your Birth Date')
                return
            else:
                self.calculate_age(year)
                return True
        else:
            return False
        
    def phone_number_validate(self,ph_num):
        if len(str(ph_num))==0:
            self.messagebox.show_error('Validate Error','Phone Number Is Empty')
            return
        elif ' ' in str(ph_num):
            self.messagebox.show_error('Validate Error','Phone Number Cannot Contain Only Spaces')
            return
        elif not str(ph_num).isdigit():
            self.messagebox.show_error('Validate Error','Phone Number Must Contain Only Digits')
            return 
        elif len(str(ph_num))!=11:
            self.messagebox.show_error('Validate Error','Phone Number Must Be Exactly 11 Digits')
            return
        elif not str(ph_num).startswith('09'):
            self.messagebox.show_error('Validate Error',' Phone Number Must Start With 09')
            return
        else:
            return True
        
    def email_validate(self,email):
        email=str(email)
        if len(str(email))==0:
            self.messagebox.show_error('Validate Error','Your Email Is Empty')
            return
        elif ' ' in str(email):
            self.messagebox.show_error('Validate Error','Dont Use Space In Your Email')
            return
        elif str(email).count('@')!=1:
            self.messagebox.show_error('Validate Error','Please enter The One @ In Your Email')
            return
        elif email.count('.')!=1:
            self.messagebox.show_error('Validate Error','Please Enter The One ( . ) In Your Email')
            return
        else:
            return True
        
    def comboboxs_validate_province(self):
        province_value = self.province_var.get()
        if province_value == '':
            self.messagebox.show_error  ('Validate Error', 'Please Choose The Province ')
        else:
            return True
        
    def comboboxs_validate_country(self):  
        country_value = self.country_var.get()
        if country_value == '':
            self.messagebox.show_error('Validate Error', 'Please Choose The Country ')
            return 
        else:
            return True
        
    def address_validate(self,email):
        email=str(email)
        if len(str(email))==0:
            self.messagebox.show_error('Validate Error','Your Address Is Empty')
            return
        elif str(email).isspace():
            self.messagebox.show_error('Validate Error','Dont Fill The Address With Space')
            return
        else:
            return True
            
    def calculate_age(self,birth):
        if int(birth)>=1305 and int(birth)<1405:
            self.age=1405-int(birth)
            self.entry_age.configure(state='normal')
            self.entry_age.delete(0,'end')
            self.entry_age.insert(0,self.age)
            self.entry_age.configure(state='disabled')
        
        if int(birth)>=1926 and int(birth)<2026:
            self.age=2026-int(birth)
            self.entry_age.configure(state='normal')
            self.entry_age.delete(0,'end')
            self.entry_age.insert(0,self.age)
            self.entry_age.configure(state='disabled')

        return True
        
    def check_box1_validate(self):
        self.choises=[self.attribute_tour_guide,self.attribute_insurance,self.attribute_transfer,self.attribute_book_hotel,self.attribute_vip]
        selected = [var.get() for var in self.choises]
        if sum(selected) > 3:
            self.messagebox.show_error('Validate Error', 'Please Choose Minimum 3 Options')
            return False
        
        else:
            return True
            
    
    def validate(self):
        if not self.national_id_validate(self.entry_national_id.get()):
            return 

        if not self.passport_id_validate(self.entry_id_passport.get()):
            return

        if not self.name_validate(self.entry_frist_name.get()):
            return 

        if not self.last_name_validate(self.entry_last_name.get()):
            return 

        if not self.gender_validate(self.gender): 
            return 

        if not self.fathers_name_validate(self.entry_fathers_name.get()):
            return 

        if not self.birth_year_validate(self.entry_birth_year.get()):
            return 

        if not self.phone_number_validate(self.entry_phone_number.get()):
            return 

        if not self.email_validate(self.entry_email.get()):
            return 
        
        if not self.comboboxs_validate_country():
            return
        
        if not self.comboboxs_validate_province():
            return

        if not self.address_validate(self.entry_address.get()):
            return
        
        if not self.check_box1_validate():
            return
        
        
        
        a=self.national_id_validate(self.entry_national_id.get())

        b=self.passport_id_validate(self.entry_id_passport.get())

        c=self.name_validate(self.entry_frist_name.get())

        d=self.name_validate(self.entry_last_name.get())

        e=self.gender_validate(self.gender)

        f=self.fathers_name_validate(self.entry_fathers_name.get())

        g=self.birth_year_validate(self.entry_birth_year.get())

        h=self.calculate_age(self.entry_birth_year.get())

        i=self.phone_number_validate(self.entry_phone_number.get())
        
        j=self.email_validate(self.entry_email.get())

        q=self.address_validate(self.entry_address.get())

        l=self.comboboxs_validate_country()

        z=self.comboboxs_validate_province()
        
        m=self.check_box1_validate()
        

        if all([a, b, c, d, e, f, g, h, i, j, q, l, m, z]):
            self.save()
        else:
            return
    
    def clear(self):
        msgb=self.messagebox.ask_yes_no('Clear','Are You Sure To Clear All Fields?') 
        if msgb==True:  
            widgets=[self.entry_frist_name,self.entry_last_name,self.entry_national_id,self.entry_id_passport,self.entry_fathers_name,self.entry_birth_year,self.entry_phone_number,self.entry_email,self.entry_address]
            for i in widgets:
                i.delete(0,'end')
                i.configure(placeholder_text='Enter Your '+i._placeholder_text.split(None)[-1])
            self.entry_age.configure(state='normal')
            self.entry_age.delete(0,'end')
            self.entry_age.configure(state='disabled')
            self.gender.set(-1)
            for i in ([self.attribute_tour_guide,self.attribute_insurance,self.attribute_transfer,self.attribute_book_hotel,self.attribute_vip]):
                i.set(0)
            for j in ([self.special_needs_pet_friendly,self.special_needs_extera_lg,self.special_needs_childset,self.special_needs_wheelchair]):
                j.set(0)
            self.country_var.set('')
            self.province_var.set('')
            self.entry_national_id.focus_set()
    
    def update_on_country(self, choice):
        provinces = self.province_data[choice]
        self.province_combobox.configure(values=provinces)
        self.province_combobox.set(provinces[0])

    def update_on_province_de(self, choice):
        for country, provinces in self.province_data_de.items():
            if choice in provinces:
                self.country_combobox_de.set(country)

    def update_on_country_de(self, choice):
        provinces = self.province_data_de[choice]
        self.province_combobox_de.configure(values=provinces)
        self.province_combobox_de.set(provinces[0])

    def update_on_province(self, choice):
        for country, provinces in self.province_data.items():
            if choice in provinces:
                self.country_combobox.set(country)
  
    def __init__(self):
        self.tabview = None

    def create(self, master,home):
      
        self.master=master
        self.messagebox = messagebox.CustomMessageBox(home)
        self.my_database = database.DB(home)
        if self.tabview and self.tabview.winfo_exists():
            return

        self.tabview = ctk.CTkTabview(master,anchor='nw',fg_color="#252526",corner_radius=0,border_width=1,border_color="#232323")
        self.add_tab  = self.tabview.add("  Add  ")
        self.edit_tab = self.tabview.add("  Delete & Edit  ")
        self.show_tab = self.tabview.add("  Show  ")

        self.lable_national_cade=ctk.CTkLabel(self.add_tab,text='National Code:',font=FONT13)
        self.lable_first_name=ctk.CTkLabel(self.add_tab,text='First Name:',font=FONT13)
        self.lable_last_name=ctk.CTkLabel(self.add_tab,text='Last Name:',font=FONT13)
        self.lable_id_passport=ctk.CTkLabel(self.add_tab,text='ID Passport:',font=FONT13)
        self.lable_gender=ctk.CTkLabel(self.add_tab,text='Gender:',font=FONT13)
        self.lable_fathers_name=ctk.CTkLabel(self.add_tab,text='Fathes Name:',font=FONT13)
        self.lable_birth_year=ctk.CTkLabel(self.add_tab,text='Birth year:',font=FONT13)
        self.lable_age=ctk.CTkLabel(self.add_tab,text='Age: (Auto)',font=FONT13)
        self.lable_phone_number=ctk.CTkLabel(self.add_tab,text='Phone Number:',font=FONT13)
        self.lable_email=ctk.CTkLabel(self.add_tab,text='Email:',font=FONT13)
        self.lable_country=ctk.CTkLabel(self.add_tab,text='Country:',font=FONT13)
        self.lable_province=ctk.CTkLabel(self.add_tab,text='Province:',font=FONT13)
        self.lable_address=ctk.CTkLabel(self.add_tab,text='Address:',font=FONT13)
        self.lable_attributes=ctk.CTkLabel(self.add_tab,text='Attributes:',font=FONT13)
        self.lable_special_needs=ctk.CTkLabel(self.add_tab,text='Spacial Needs:',font=FONT13)

        self.entry_national_id=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your National Code')
        self.entry_id_passport=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your ID Passport')
        self.entry_frist_name=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your First Name')
        self.entry_last_name=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your Last Name')
        self.entry_fathers_name=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your Father\'s Name')
        self.entry_birth_year=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your Birth Year')
        self.entry_birth_year.bind('<KeyRelease>', lambda event: self.birth_year_validate(self.entry_birth_year.get()))
        self.entry_age=ctk.CTkEntry(self.add_tab,width=250,state='disabled')
        self.entry_phone_number=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your Phone Number')
        self.entry_email=ctk.CTkEntry(self.add_tab,width=250,placeholder_text='Enter Your Email')
        self.entry_address=ctk.CTkEntry(self.add_tab,width=720,placeholder_text='Enter Your Addressz')

        self.gender=ctk.IntVar(value=-1)
        self.gender_male=ctk.CTkRadioButton(self.add_tab,text="Male",variable=self.gender,value=1)
        self.gender_female=ctk.CTkRadioButton(self.add_tab,text="Female",variable=self.gender,value=2)
        self.gender_other=ctk.CTkRadioButton(self.add_tab,text="Other",variable=self.gender,value=3)

        self.province_data = {
            "Iran": ["Tehran","Isfahan","Fars","Razavi Khorasan","East Azerbaijan"],
            "United States": ["California","Texas","Florida","New York","Illinois"],
            "Turkiye":["Istanbu","Ankara","Izmir","Antalya","Bursa"],
            "Germany": ["Bayern","Berlin","Hamborg","Hessen","Saxony"],
            "Spain": ["Madrid","Barcelon","Valencia","Sevlla","Malaga"]
        }

        self.all_province = sorted([province for province_list in self.province_data.values() for province in province_list])

        self.country_var =ctk.StringVar()
        self.province_var =ctk.StringVar()
        self.country_var.set('')
        self.province_var.set('')

        self.country_combobox = ctk.CTkComboBox(self.add_tab,width=250,values=list(self.province_data.keys()),variable=self.country_var,command=self.update_on_country)
        self.province_combobox = ctk.CTkComboBox(self.add_tab,width=250,values=self.all_province,variable=self.province_var,command=self.update_on_province)

        self.attribute_vip = ctk.IntVar()
        self.attribute_book_hotel = ctk.IntVar()
        self.attribute_transfer = ctk.IntVar()
        self.attribute_insurance = ctk.IntVar()
        self.attribute_tour_guide = ctk.IntVar()

        self.checkbox_vip = ctk.CTkCheckBox(self.add_tab, text="VIP", variable=self.attribute_vip, offvalue=0, onvalue=1)
        self.checkbox_bookhotel = ctk.CTkCheckBox(self.add_tab, text="Book Hotel", variable=self.attribute_book_hotel, offvalue=0, onvalue=1)
        self.checkbox_transfer = ctk.CTkCheckBox(self.add_tab, text="Transfer", variable=self.attribute_transfer, offvalue=0, onvalue=1)
        self.checkbox_insurance = ctk.CTkCheckBox(self.add_tab, text="Insurance", variable=self.attribute_insurance, offvalue=0, onvalue=1)
        self.checkbox_tourguide = ctk.CTkCheckBox(self.add_tab, text="Tour Guide", variable=self.attribute_tour_guide, offvalue=0, onvalue=1)
        
        self.special_needs_wheelchair = ctk.IntVar()
        self.special_needs_childset = ctk.IntVar()
        self.special_needs_extera_lg = ctk.IntVar()
        self.special_needs_pet_friendly = ctk.IntVar()
        
        self.checkbox_wheelchair = ctk.CTkCheckBox(self.add_tab, text="Wheel Chair", variable=self.special_needs_wheelchair, offvalue=0, onvalue=1)
        self.checkbox_childset = ctk.CTkCheckBox(self.add_tab, text="Child Set", variable=self.special_needs_childset, offvalue=0, onvalue=1)
        self.checkbox_extera_luggage = ctk.CTkCheckBox(self.add_tab, text="Extera Luggage", variable=self.special_needs_extera_lg, offvalue=0, onvalue=1)
        self.checkbox_pet_friendly = ctk.CTkCheckBox(self.add_tab, text="Pet Friendly", variable=self.special_needs_pet_friendly ,offvalue=0, onvalue=1)

        self.btn_save=ctk.CTkButton(self.add_tab,text='Save',corner_radius=10,width=250,command=self.validate)
        self.btn_clear=ctk.CTkButton(self.add_tab,text='Clear',corner_radius=10,width=250,command=self.clear)

        self.choise=ctk.IntVar()
        self.choise.set(-1)
        self.choise_national_id=ctk.CTkRadioButton(self.edit_tab,text="National Code:",variable=self.choise,value=1,command=self.activate)
        self.choise_passport_id=ctk.CTkRadioButton(self.edit_tab,text="ID Passport:",variable=self.choise,value=2,command=self.activate)
        self.choise_phone_number=ctk.CTkRadioButton(self.edit_tab,text="Phone Number:",variable=self.choise,value=3,command=self.activate)
        self.choise_email=ctk.CTkRadioButton(self.edit_tab,text="Email:",variable=self.choise,value=4,command=self.activate)

        self.entry_national_id_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_passport_id_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_phone_number_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')
        self.entry_email_de=ctk.CTkEntry(self.edit_tab,width=250,state='disabled')

        self.btn_search=ctk.CTkButton(self.edit_tab,text='Search',corner_radius=10,width=500,command=self.search)

        self.lable_national_cade_de=ctk.CTkLabel(self.edit_tab,text='National Code:',font=FONT14)
        self.lable_first_name_de=ctk.CTkLabel(self.edit_tab,text='First Name:',font=FONT14)
        self.lable_last_name_de=ctk.CTkLabel(self.edit_tab,text='Last Name:',font=FONT14)
        self.lable_id_passport_de=ctk.CTkLabel(self.edit_tab,text='ID Passport:',font=FONT14)
        self.lable_gender_de=ctk.CTkLabel(self.edit_tab,text='Gender:',font=FONT14)
        self.lable_fathers_name_de=ctk.CTkLabel(self.edit_tab,text='Fathes Name:',font=FONT14)
        self.lable_birth_year_de=ctk.CTkLabel(self.edit_tab,text='Birth year:',font=FONT14)
        self.lable_age_de=ctk.CTkLabel(self.edit_tab,text='Age:',font=FONT14)
        self.lable_phone_number_de=ctk.CTkLabel(self.edit_tab,text='Phone Number:',font=FONT14)
        self.lable_email_de=ctk.CTkLabel(self.edit_tab,text='Email:',font=FONT14)
        self.lable_country_de=ctk.CTkLabel(self.edit_tab,text='Country:',font=FONT14)
        self.lable_province_de=ctk.CTkLabel(self.edit_tab,text='Province:',font=FONT14)
        self.lable_address_de=ctk.CTkLabel(self.edit_tab,text='Address:',font=FONT14)
        self.lable_attributes_de=ctk.CTkLabel(self.edit_tab,text='Attributes:',font=FONT14)
        self.lable_special_needs_de=ctk.CTkLabel(self.edit_tab,text='Spacial Needs:',font=FONT14)

        self.entry_national_id_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_id_passport_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_frist_name_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_last_name_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_fathers_name_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_birth_year_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_age_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_phone_number_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_email_ed=ctk.CTkEntry(self.edit_tab,width=250,state='disabled',text_color='#909090')
        self.entry_address_ed=ctk.CTkEntry(self.edit_tab,width=720,state='disabled',text_color='#909090')

        self.gen_deletedit=ctk.IntVar()
        self.gen_male_deletedit=ctk.CTkRadioButton(self.edit_tab,text="Male",variable=self.gen_deletedit,value=4,state='disabled')
        self.gen_female_deletedit=ctk.CTkRadioButton(self.edit_tab,text="Female",variable=self.gen_deletedit,value=5,state='disabled')
        self.gen_other_deletedit=ctk.CTkRadioButton(self.edit_tab,text="Other",variable=self.gen_deletedit,value=6,state='disabled')

        self.province_data_de = {
            "Iran": ["Tehran","Isfahan","Fars","Razavi Khorasan","East Azerbaijan"],
            "United States": ["California","Texas","Florida","New York","Illinois"],
            "Turkiye":["Istanbu","Ankara","Izmir","Antalya","Bursa"],
            "Germany": ["Bayern","Berlin","Hamborg","Hessen","Saxony"], 
            "Spain": ["Madrid","Barcelon","Valencia","Sevlla","Malaga"] 
        }

        self.all_province_de = sorted([province_de for province_de in self.province_data_de.values() for province_de in province_de])


        self.country_var_de = ctk.StringVar()
        self.province_var_de = ctk.StringVar()
        self.country_var_de.set('')
        self.province_var_de.set('')

        self.country_combobox_de = ctk.CTkComboBox(self.edit_tab,width=250,values=list(self.province_data_de.keys()),variable=self.country_var_de,command=self.update_on_country_de,state="disabled")
        self.province_combobox_de = ctk.CTkComboBox(self.edit_tab,width=250,values=self.all_province_de,variable=self.province_var_de,command=self.update_on_province_de,state="disabled")

        self.attribute_vip_de = ctk.IntVar()
        self.attribute_book_hotel_de = ctk.IntVar()
        self.attribute_transfer_de = ctk.IntVar()
        self.attribute_insurance_de = ctk.IntVar()
        self.attribute_tour_guide_de = ctk.IntVar()

        self.checkbox_vip_de = ctk.CTkCheckBox(self.edit_tab, text="VIP", variable=self.attribute_vip_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_book_hotel_de = ctk.CTkCheckBox(self.edit_tab, text="Book Hotel", variable=self.attribute_book_hotel_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_transfer_de = ctk.CTkCheckBox(self.edit_tab, text="Transfer", variable=self.attribute_transfer_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_insurance_de = ctk.CTkCheckBox(self.edit_tab, text="Insurance", variable=self.attribute_insurance_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_tourguide_de = ctk.CTkCheckBox(self.edit_tab, text="Tour Guide", variable=self.attribute_tour_guide_de, offvalue=0, onvalue=1, state='disabled')
        
        self.special_needs_wheelchair_de = ctk.IntVar()
        self.special_needs_childset_de = ctk.IntVar()
        self.special_needs_extera_lg_de = ctk.IntVar()
        self.special_needs_pet_friendly_de = ctk.IntVar()
        
        self.checkbox_wheelchair_de = ctk.CTkCheckBox(self.edit_tab, text="Wheel Chair", variable=self.special_needs_wheelchair_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_childset_de = ctk.CTkCheckBox(self.edit_tab, text="Child Set", variable=self.special_needs_childset_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_extera_luggage_de = ctk.CTkCheckBox(self.edit_tab, text="Extera Luggage", variable=self.special_needs_extera_lg_de, offvalue=0, onvalue=1, state='disabled')
        self.checkbox_pet_friendly_de = ctk.CTkCheckBox(self.edit_tab, text="Pet Friendly", variable=self.special_needs_pet_friendly_de, offvalue=0, onvalue=1, state='disabled')

        self.btn_edit_de=ctk.CTkButton(self.edit_tab,text='Edit',corner_radius=10,width=200,state='disabled',command=self.edit)
        self.btn_save_de=ctk.CTkButton(self.edit_tab,text='Save',corner_radius=10,width=400,state='disabled',command=self.update)
        self.btn_delete_de=ctk.CTkButton(self.edit_tab,text='Delete',corner_radius=10,width=200,state='disabled',command=self.delete)
        
        self.lable_national_id_show=ctk.CTkLabel(self.show_tab,text='National Code:',font=FONT13)     
        self.lable_id_passport_show=ctk.CTkLabel(self.show_tab,text='Passport ID:',font=FONT13)         
        self.lable_phone_number_show=ctk.CTkLabel(self.show_tab,text='Phone Number:',font=FONT13)              
        self.lable_email_show=ctk.CTkLabel(self.show_tab,text='Email:',font=FONT13)     
        self.lable_first_name_show=ctk.CTkLabel(self.show_tab,text='First Name:',font=FONT13)     
        self.lable_last_name_show=ctk.CTkLabel(self.show_tab,text='Last Name:',font=FONT13)     
        
        self.entry_national_id_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='National Code')     
        self.entry_id_passport_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='Passport ID')         
        self.entry_phone_number_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='Phone Number')              
        self.entry_email_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='Email')     
        self.entry_first_name_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='First Name')     
        self.entry_last_name_show=ctk.CTkEntry(self.show_tab,width=250,font=FONT13,placeholder_text='Last Name') 
        
        self.sheet = Sheet(
            self.show_tab,
            headers=[
                "National Code",
                "First Name",
                "Last Name",
                "Passport ID",
                "Gender",
                "Father's Name",
                "Birth Year",
                "Age",
                "Phone Number",
                "Email",
                "Country",
                "Province",
                "Address",
                "Attributes",
                "Special Needs"
            ]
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

        self.sheet.set_options(default_row_height=32)

        self.update_tree()
        self.entry_national_id_show.bind("<KeyRelease>", lambda e: self.filter_data_live())
        self.entry_first_name_show.bind("<KeyRelease>", lambda e: self.filter_data_live())
        self.entry_last_name_show.bind("<KeyRelease>", lambda e: self.filter_data_live())
        self.entry_id_passport_show.bind("<KeyRelease>", lambda e: self.filter_data_live())
        self.entry_phone_number_show.bind("<KeyRelease>", lambda e: self.filter_data_live())
        self.entry_email_show.bind("<KeyRelease>", lambda e: self.filter_data_live())

    
        self.locate_widgets()


    def filter_data_live(self):
        s_nat = self.entry_national_id_show.get().lower().strip()
        s_first = self.entry_first_name_show.get().lower().strip()
        s_last = self.entry_last_name_show.get().lower().strip()
        s_pass = self.entry_id_passport_show.get().lower().strip()
        s_phone = self.entry_phone_number_show.get().lower().strip()
        s_email = self.entry_email_show.get().lower().strip()

        all_passengers = self.my_database.fetch_all_passengers()

        filtered = []

        for row in all_passengers:
            r_nat = str(row[0] or "").lower()
            r_first = str(row[1] or "").lower()
            r_last = str(row[2] or "").lower()
            r_pass = str(row[3] or "").lower()
            r_phone = str(row[8] or "").lower()
            r_email = str(row[9] or "").lower()

            if (
                s_nat in r_nat and
                s_first in r_first and
                s_last in r_last and
                s_pass in r_pass and
                s_phone in r_phone and
                s_email in r_email
            ):
                filtered.append(list(row))

        self.sheet.set_sheet_data(filtered)

    def update_tree(self):
        passengers = self.my_database.fetch_all_passengers()
        self.sheet.set_sheet_data(passengers)
        widths = [120, 150, 150, 120, 100, 150, 100, 80, 150, 220, 120, 120, 300, 250, 300]

        self.sheet.set_column_widths(widths)

    def locate_widgets(self):
        self.tabview.grid(row=0,column=1,sticky="nsew",padx=2,pady=2)

        self.show_tab.grid_rowconfigure(1, weight=0)
        self.show_tab.grid_rowconfigure(2, weight=0)
        self.show_tab.grid_rowconfigure(3, weight=1)

        self.show_tab.grid_columnconfigure(0, weight=1)

        self.lable_national_cade.grid(row=0,column=0,padx=20,pady=15,sticky='w')
        self.lable_id_passport.grid(row=0,column=2,padx=20,pady=15,sticky='w')
        self.lable_first_name.grid(row=1,column=0,padx=20,pady=15,sticky='w')
        self.lable_last_name.grid(row=1,column=2,padx=20,pady=15,sticky='w')
        self.lable_gender.grid(row=2,column=0,padx=20,pady=15,sticky='w')
        self.lable_fathers_name.grid(row=2,column=2,padx=20,pady=15,sticky='w')
        self.lable_birth_year.grid(row=3,column=0,padx=20,pady=15,sticky='w')
        self.lable_age.grid(row=3,column=2,padx=20,pady=15,sticky='w')
        self.lable_phone_number.grid(row=4,column=0,padx=20,pady=15,sticky='w')
        self.lable_email.grid(row=4,column=2,padx=20,pady=15,sticky='w')
        self.lable_country.grid(row=5,column=0,padx=20,pady=15,sticky='w')
        self.lable_province.grid(row=5,column=2,padx=20,pady=15,sticky='w')
        self.lable_address.grid(row=6,column=0,padx=20,pady=15,sticky='w')
        self.lable_attributes.grid(row=7,column=0,padx=20,pady=15,sticky='w')
        self.lable_special_needs.grid(row=8,column=0,padx=20,pady=15,sticky='w')

        self.entry_national_id.grid(row=0,column=1,padx=40)
        self.entry_id_passport.grid(row=0,column=3,padx=40)
        self.entry_frist_name.grid(row=1,column=1,padx=40)
        self.entry_last_name.grid(row=1,column=3,padx=40)
        self.entry_fathers_name.grid(row=2,column=3,padx=40)
        self.entry_birth_year.grid(row=3,column=1,padx=40)
        self.entry_age.grid(row=3,column=3,padx=40)
        self.entry_phone_number.grid(row=4,column=1,padx=40)
        self.entry_email.grid(row=4,column=3,padx=40)
        self.entry_address.grid(row=6,column=1,padx=40,columnspan=13)

        self.gender_male.grid(row=2,column=1,sticky='w')
        self.gender_female.grid(row=2,column=1)
        self.gender_other.grid(row=2,column=1,sticky='e')

        self.checkbox_vip.grid(row=7,column=1,sticky='w')
        self.checkbox_bookhotel.grid(row=7,column=1)
        self.checkbox_transfer.grid(row=7,column=1,sticky='e')
        self.checkbox_insurance.grid(row=7,column=2)
        self.checkbox_tourguide.grid(row=7,column=3,sticky='w',padx=30)

        self.checkbox_wheelchair.grid(row=8,column=1)
        self.checkbox_childset.grid(row=8,column=1,sticky='e')
        self.checkbox_pet_friendly.grid(row=8,column=2,padx=20)
        self.checkbox_extera_luggage.grid(row=8,column=3,sticky="w",padx=30)

        self.country_combobox.grid(row=5,column=1,padx=40)
        self.province_combobox.grid(row=5,column=3,padx=40)

        self.btn_save.grid(row=9,column=0,pady=40,padx=40,columnspan=3)
        self.btn_clear.grid(row=9,column=2,pady=40,padx=40,columnspan=3)

        self.choise_national_id.grid(row=0,column=0,padx=20,pady=15,sticky='w')
        self.choise_passport_id.grid(row=0,column=3,padx=20,pady=15,sticky='w')
        self.choise_phone_number.grid(row=1,column=0,padx=20,pady=15,sticky='w')
        self.choise_email.grid(row=1,column=3,padx=20,pady=15,sticky='w')

        self.entry_national_id_de.grid(row=0,column=1,padx=40)
        self.entry_passport_id_de.grid(row=0,column=4,padx=40)
        self.entry_phone_number_de.grid(row=1,column=1,padx=40)
        self.entry_email_de.grid(row=1,column=4,padx=40)

        self.btn_search.grid(row=2,column=0,pady=(25,0),padx=100,columnspan=10)

        self.lable_national_cade_de.grid(row=3,column=0,padx=20,sticky='w')
        self.lable_id_passport_de.grid(row=3,column=3,padx=20,pady=10,sticky='w')
        self.lable_first_name_de.grid(row=4,column=0,padx=20,pady=10,sticky='w')
        self.lable_last_name_de.grid(row=4,column=3,padx=20,pady=10,sticky='w')
        self.lable_gender_de.grid(row=5,column=0,padx=20,pady=10,sticky='w')
        self.lable_fathers_name_de.grid(row=5,column=3,padx=20,pady=10,sticky='w')
        self.lable_birth_year_de.grid(row=6,column=0,padx=20,pady=10,sticky='w')
        self.lable_age_de.grid(row=6,column=3,padx=20,pady=10,sticky='w')
        self.lable_phone_number_de.grid(row=7,column=0,padx=20,pady=10,sticky='w')
        self.lable_email_de.grid(row=7,column=3,padx=20,pady=10,sticky='w')
        self.lable_country_de.grid(row=8,column=0,padx=20,pady=10,sticky='w')
        self.lable_province_de.grid(row=8,column=3,padx=20,pady=10,sticky='w')
        self.lable_address_de.grid(row=9,column=0,padx=20,pady=10,sticky='w')
        self.lable_attributes_de.grid(row=10,column=0,padx=20,pady=10,sticky='w')
        self.lable_special_needs_de.grid(row=11,column=0,padx=20,pady=10,sticky='w')

        self.entry_national_id_ed.grid(row=3,column=1,padx=40)
        self.entry_id_passport_ed.grid(row=3,column=4,padx=40)
        self.entry_frist_name_ed.grid(row=4,column=1,padx=40)
        self.entry_last_name_ed.grid(row=4,column=4,padx=40)
        self.entry_fathers_name_ed.grid(row=5,column=4,padx=40)
        self.entry_birth_year_ed.grid(row=6,column=1,padx=40)
        self.entry_age_ed.grid(row=6,column=4,padx=40)
        self.entry_phone_number_ed.grid(row=7,column=1,padx=40)
        self.entry_email_ed.grid(row=7,column=4,padx=40)
        self.entry_address_ed.grid(row=9,column=1,padx=40,columnspan=13)


        self.gen_male_deletedit.grid(row=5,column=1,sticky='w')
        self.gen_female_deletedit.grid(row=5,column=1)
        self.gen_other_deletedit.grid(row=5,column=1,sticky='e')

        self.country_combobox_de.grid(row=8,column=1,padx=40)
        self.province_combobox_de.grid(row=8,column=4,padx=40)

        self.checkbox_vip_de.grid(row=10,column=1,sticky='w',columnspan=2)
        self.checkbox_book_hotel_de.grid(row=10,column=1,columnspan=2)
        self.checkbox_transfer_de.grid(row=10,column=1,sticky='e',columnspan=2)
        self.checkbox_insurance_de.grid(row=10,column=2,columnspan=2)
        self.checkbox_tourguide_de.grid(row=10,column=3,sticky='w',padx=150,columnspan=2)

        self.checkbox_wheelchair_de.grid(row=11,column=1,columnspan=2)
        self.checkbox_childset_de.grid(row=11,column=1,sticky='e',columnspan=2)
        self.checkbox_pet_friendly_de.grid(row=11,column=2,padx=20,columnspan=2)
        self.checkbox_extera_luggage_de.grid(row=11,column=3,sticky="w",padx=150,columnspan=2)

        self.btn_save_de.grid(row=12,column=0,pady=20,padx=100,columnspan=10)
        self.btn_edit_de.grid(row=12,column=0,pady=20,columnspan=2,sticky='w')
        self.btn_delete_de.grid(row=12,column=3,pady=20,padx=20,columnspan=2,sticky='e')

        self.lable_national_id_show.grid(row=0,column=0,padx=20,pady=15,sticky='w')
        self.lable_id_passport_show.grid(row=0,column=2,padx=20,pady=15,sticky='w')
        self.lable_phone_number_show.grid(row=1,column=0,padx=20,pady=15,sticky='w')
        self.lable_email_show.grid(row=1,column=2,padx=20,pady=15,sticky='w')
        self.lable_first_name_show.grid(row=2,column=0,padx=20,pady=15,sticky='w')
        self.lable_last_name_show.grid(row=2,column=2,padx=20,pady=15,sticky='w')

        self.entry_national_id_show.grid(row=0,column=1,padx=40)
        self.entry_id_passport_show.grid(row=0,column=3,padx=40)
        self.entry_phone_number_show.grid(row=1,column=1,padx=40)
        self.entry_email_show.grid(row=1,column=3,padx=40)
        self.entry_first_name_show.grid(row=2,column=1,padx=40)
        self.entry_last_name_show.grid(row=2,column=3,padx=40)

        self.sheet.grid(row=4, column=0, columnspan=5, sticky="new", padx=15, pady=20)
