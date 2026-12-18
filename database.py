import mysql.connector
import messagebox
from datetime import datetime
from openpyxl import Workbook
from tkinter import filedialog
import subprocess
import os

class DB():

    def __init__(self, master=None):
        self.master = master
        self.messagebox = messagebox.CustomMessageBox(master)
        self.__my_connection=mysql.connector.connect(host="localhost",user="root",password="123456")
        self.cursor=self.__my_connection.cursor()
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS Tour_Manager")
        self.cursor.execute("use Tour_Manager")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS passengers_information (National_Id varchar(11) UNIQUE NOT NULL,first_name VARCHAR(20) NOT NULL,last_name VARCHAR(20) NOT NULL,passport_id varchar(20) UNIQUE NOT NULL,Gender varchar(10) NOT NULL,fathes_name varchar(20),birth_year INTEGER,age INTEGER,Phone_number varchar(15) UNIQUE NOT NULL,Email varchar(50) UNIQUE NOT NULL,country varchar(20),province varchar(25),address varchar(80),attributes varchar(150),spacial_needs varchar(150) DEFAULT NULL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS tour_information(Tour_Id INTEGER PRIMARY KEY AUTO_INCREMENT NOT NULL,title varchar(80),departure varchar(90),destination varchar(90),duration_day INTEGER,price BIGINT NOT NULL,capacity INTEGER,min_required INTEGER,start_date DATE NOT NULL,return_date DATE NOT NULL,issue_date varchar(50) NOT NULL,tour_status varchar(50) NOT NULL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS buy_information (national_code VARCHAR(11) NOT NULL,first_name VARCHAR(25),last_name VARCHAR(25),passport_id VARCHAR(10) NOT NULL,email VARCHAR(50) NOT NULL,phone_number VARCHAR(12) NOT NULL,tour_id INT NOT NULL,title VARCHAR(50) NOT NULL,reminder INT,price BIGINT,number INT,total_price BIGINT,paid BIGINT,reminder_price BIGINT,Gender varchar(10),fathes_name varchar(20),birth_year INTEGER,age INTEGER,country varchar(20),province varchar(25),address varchar(80),attributes varchar(150),spacial_needs varchar(150) DEFAULT NULL,departure varchar(90),destination varchar(90),duration_day INTEGER,capacity int,min_required INTEGER,start_date DATE ,return_date DATE,tour_status varchar(50),UNIQUE (National_code, tour_id))")
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users_information (
            username VARCHAR(20) PRIMARY KEY UNIQUE,
            password VARCHAR(255) NOT NULL UNIQUE,
            add_user BOOLEAN NOT NULL,
            delete_user BOOLEAN NOT NULL,
            change_password BOOLEAN NOT NULL,
            active BOOLEAN NOT NULL DEFAULT 1
        )
        """)
        self.cursor.close()
    def save_data(self, n_i, f_n, l_n, p_i, g_d, fath_n, b_y, ag, ph_n, e_m, c_t, p_v, ad_r, at_r, spe_n):
        cursor=self.__my_connection.cursor()
        try:
            sql = "INSERT INTO passengers_information (National_Id, first_name, last_name, passport_id, Gender, fathes_name,birth_year, age, Phone_number, Email, country, province, address, attributes, spacial_needs) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            values = (n_i, f_n, l_n, p_i, g_d, fath_n,b_y, ag, ph_n, e_m, c_t, p_v, ad_r, at_r, spe_n,)
            cursor.execute(sql, values)
            self.__my_connection.commit()
            self.messagebox.show_info('Save','Information Save Successfully')
            return True   

        except mysql.connector.IntegrityError as e:
            err = str(e).lower()
            if "duplicate entry" in err:
                if "national_id" in err:
                    self.messagebox.show_error("Error", "National Id Already Exists")
                elif "phone_number" in err:
                    self.messagebox.show_error("Error", "Phone Number Already Exists")
                elif "email" in err:
                    self.messagebox.show_error("Error", "Email Already Exists")
                elif"passport_id" in err:
                    self.messagebox.show_error("Error", "Passport Id Already Exists")

            return False  
        
    def show_data_n_id(self, id):
        try:    
            cursor=self.__my_connection.cursor()
            cursor.execute('SELECT * FROM passengers_information WHERE National_Id=%s',(id,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')

    def show_data_id_p(self, passid):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE passport_id=%s;",(passid,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')
    def show_data_phone_number(self, phone_number):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE Phone_number=%s;",(phone_number,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')
    def show_data_email(self, email):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE Email=%s;",(email,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')    
    def update_passenger(self, original, national_id, first_name, last_name, passport_id, gender, father_name, birth_year, age, phone_number, email, country, province, address,attributes, spacial_needs):
        cursor=self.__my_connection.cursor()
        try:
            sql = """
            UPDATE passengers_information SET
                National_Id = %s,
                first_name = %s,
                last_name = %s,
                passport_id = %s,
                Gender = %s,
                fathes_name = %s,
                birth_year = %s,
                age = %s,
                Phone_number = %s,
                Email = %s,
                country = %s,
                province = %s,
                address = %s,
                attributes = %s,
                spacial_needs = %s
            WHERE National_Id = %s
            """

            values = (national_id, first_name, last_name, passport_id, gender, father_name,birth_year, age, phone_number, email, country, province, address,attributes, spacial_needs, original,)
            
            cursor.execute(sql, values)
            
            sql_b = """
            UPDATE buy_information SET
                national_code = %s,
                first_name = %s,
                last_name = %s,
                passport_id = %s,
                Gender = %s,
                fathes_name = %s,
                birth_year = %s,
                age = %s,
                phone_number = %s,
                Email = %s,
                country = %s,
                province = %s,
                address = %s,
                attributes = %s,
                spacial_needs = %s
            WHERE national_code = %s
            """
            values_a = (national_id, first_name, last_name, passport_id, gender, father_name,birth_year, age, phone_number, email, country, province, address,attributes, spacial_needs, original,)
            cursor.execute(sql_b, values_a)
            self.__my_connection.commit()

            self.messagebox.show_info("Update", "Information updated successfully")
            return True

        except mysql.connector.IntegrityError as e:
            self.__my_connection.rollback()
            
            err = str(e).lower()
            if "duplicate entry" in err:
                if "national_id" in err:
                    self.messagebox.show_error("Error", "National ID already exists")
                elif "phone_number" in err:
                    self.messagebox.show_error("Error", "Phone number already exists")
                elif "email" in err:
                    self.messagebox.show_error("Error", "Email already exists") 
        except Exception as e:
            self.messagebox.show_error("Error", str(e))
            return False
        
    def delete_passenger(self,id_num):
        self.iddd=id_num
        cursor=self.__my_connection.cursor()
        query = "SELECT * FROM buy_information WHERE nationaL_code = %s"
        cursor.execute(query, (id_num,))
        if cursor.fetchone():
            self.messagebox.show_error('DELETE ERROR','If You Want Delete The Passenger, First You Must Delete Buy Information') 
            return False
        else:
            self.delete_compelete_passenger()
            return True
    
    def delete_compelete_passenger(self):
        try:    
            cursor=self.__my_connection.cursor()
            cursor.execute('DELETE FROM passengers_information WHERE National_Id=%s;',(self.iddd,))
            self.__my_connection.commit()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error:{e}')
    
    def fetch_all_passengers(self):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("""
                SELECT National_Id, first_name, last_name, passport_id,
                       Gender, fathes_name, birth_year, age,
                       Phone_number, Email, country, province, address,
                       attributes, spacial_needs
                FROM passengers_information
            """)
            return cursor.fetchall()
        except Exception as e:
            self.messagebox.show_error("Error", f"Error: {e}")
            return []

    
    def save_data_tour(self, tit, dep, des, dur, pri, capa, min_e, start, finish, issue):
        try:
            cursor=self.__my_connection.cursor()
            sql = """
                INSERT INTO tour_information
                (title, departure, destination, duration_day, price, capacity, min_required, start_date, return_date, issue_date, tour_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (tit, dep, des, dur, pri, capa, min_e, start, finish, issue, 'Pending',)

            cursor.execute(sql, values)
            self.__my_connection.commit()
            self.messagebox.show_info('Save', 'Tour Information Save Successfully')
            return True

        except Exception as e:
            self.messagebox.show_error("Database Error", str(e))
            return False

        
    def get_buy_count(self, tour_id):
        cursor = self.__my_connection.cursor()
        cursor.execute("SELECT SUM(number) FROM buy_information WHERE tour_id = %s", (tour_id,))
        result = cursor.fetchone()
        cursor.close()
        return result[0] if result else 0
    
    def validate_status(self):

        try:
            cursor = self.__my_connection.cursor()
            today = datetime.now().date()

          
            cursor.execute("""
                SELECT Tour_Id, start_date, return_date, min_required 
                FROM tour_information 
                WHERE tour_status IS NULL OR tour_status IN ('Pending', 'In Progress')
            """)
            tours = cursor.fetchall()

            for tour in tours:
                tour_id = tour[0]
                start_date = tour[1]
                return_date = tour[2]
                min_required = tour[3]

                buy_count = self.get_buy_count(tour_id)

                if return_date < today:
                    new_status = 'Completed'
                elif start_date <= today <= return_date:
                    new_status = 'In Progress' if buy_count >= min_required else 'Cancelled'
                elif start_date > today:
                    new_status = 'Pending'


                cursor.execute("UPDATE tour_information SET tour_status = %s WHERE Tour_Id = %s", (new_status, tour_id))
                cursor.execute("UPDATE buy_information SET tour_status = %s WHERE tour_id = %s", (new_status, tour_id))

            self.__my_connection.commit()
            return True
        except Exception as e:
            self.messagebox.show_error("Error", str(e))
            self.__my_connection.rollback()
        return False
    def fetch_tour_status(self):
        try:
            corsur=self.__my_connection.cursor()
            corsur.execute('SELECT duration_day,start_date,return_date FROM tour_information')
            return corsur.fetchall()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')    
    def show_data_id_tour(self, id_tour):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("SELECT * FROM tour_information WHERE Tour_Id=%s",(id_tour,))
            return cursor.fetchall()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')
    
    def edit_tour(self, tit, dep, des, dur, pri, capa, min_e, tour_id, start, finish, status):
        try:
            cursor=self.__my_connection.cursor()
            sql = """
                UPDATE tour_information SET
                title=%s, departure=%s, destination=%s, duration_day=%s, price=%s, capacity=%s, min_required=%s ,start_date=%s ,return_date=%s
                WHERE Tour_Id = %s
            """
            values = (tit, dep, des, dur, pri, capa, min_e, start, finish, tour_id)
            cursor.execute(sql, values)
            
            sql_d = """
                UPDATE buy_information SET
                title=%s, departure=%s, destination=%s, duration_day=%s, price=%s, capacity=%s, min_required=%s ,reminder=%s,start_date=%s ,return_date=%s, tour_status=%s
                WHERE Tour_Id = %s
            """
            values_d = (tit, dep, des, dur, pri, capa, min_e, capa,start, finish, status,tour_id)
            cursor.execute(sql_d, values_d)
            
            self.__my_connection.commit()
            self.messagebox.show_info("Update", "Information updated successfully")
            self.validate_status()
            return True

        except Exception as e:
            self.messagebox.show_error("Error", str(e))
            self.__my_connection.rollback()
            return False
    
    def delete_tour(self,id_tour):
        self.idttt=id_tour
        cursor=self.__my_connection.cursor()
        query = "SELECT * FROM buy_information WHERE tour_id = %s"
        cursor.execute(query, (id_tour,))
        if cursor.fetchall():
            self.messagebox.show_error('DELETE ERROR','If You Want Delete The tour, First You Must Delete Buy Information') 
            return False
        else:
            self.delete_compelete_tour()
            return True
        
    def delete_compelete_tour(self):
        try:
            
            cursor=self.__my_connection.cursor()
            cursor.execute('DELETE FROM tour_information WHERE Tour_Id=%s;',(self.idttt,))
            self.__my_connection.commit()
            self.messagebox.show_info('Delete','Delete The Tour is complete')
        except Exception as e:
            self.messagebox.show_error("Error", str(e))

    def get_next_tour_id(self):
        cursor=self.__my_connection.cursor()
        cursor.execute("SELECT MAX(Tour_Id) FROM tour_information")
        max_id = cursor.fetchone()[0]

        if max_id is None:
            return 1
        return max_id + 1

    def fetch_all_tours(self):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("SELECT * FROM tour_information")
            return cursor.fetchall()
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not fetch data: {e}")
            return []
        


    def get_passport_id_passengers(self, value):
        cursor = None
        try:
            cursor = self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE passport_id=%s;",(value,))
            return cursor.fetchone()
        finally:
            if cursor:
                cursor.close()

    def get_phone_number_passengers(self, value):
        cursor = None
        try:
            cursor = self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE Phone_number=%s;",(value,))
            return cursor.fetchone()
        finally:
            if cursor:
                cursor.close()

    def get_email_passengers(self, value):
        cursor = None
        try:
            cursor = self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information WHERE Email=%s;",(value,))
            return cursor.fetchone()
        finally:
            if cursor:
                cursor.close()

    def get_national_id_passengers(self, value):
        cursor = self.__my_connection.cursor()
        try:
         
            cursor.execute("SELECT * FROM passengers_information WHERE National_Id = %s",(value,))
            return cursor.fetchone()
        finally:
            cursor.close()


    def save_data_buy(self, n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,gen,fathe,birth,age,country,provin,addre,attr,spacial,departure,destina,duration,minrequired,sta,fini,tour_status):
        cursor = None
        try:
            sql = """
                INSERT INTO buy_information
                (national_code,first_name,last_name,passport_id,email ,phone_number,tour_id,title,reminder,price,number,total_price ,paid,reminder_price,Gender,fathes_name,birth_year,age,country,province,address,attributes,spacial_needs,departure,destination,duration_day,capacity,min_required,start_date,return_date,tour_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """
            values = (n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,gen,fathe,birth,age,country,provin,addre,attr,spacial,departure,destina,duration,rmi,minrequired,sta,fini,tour_status)
            cursor = self.__my_connection.cursor()
            cursor.execute(sql, values)

            sql_b="UPDATE buy_information SET reminder=%s,capacity=%s WHERE tour_id=%s"
            value_b=(rmi,rmi,t_i)
            cursor.execute(sql_b,value_b)

            self.__my_connection.commit()
            self.messagebox.show_info('Save', 'Purchase compelete successfully')
            self.validate_status()
            return True
        except mysql.connector.IntegrityError as e:
            err = str(e).lower()
            if "duplicate entry" in err:
                self.messagebox.show_error("Error", "This Passenger Has Already Purchased This Tour")
            return False
        finally:
            if cursor:
                cursor.close()

    def get_email_passengers(self, value):
        cursor = self.__my_connection.cursor()
        try:
           
            cursor.execute(
                "SELECT first_name, last_name, passport_id, Phone_number, Email, National_Id "
                "FROM passengers_information WHERE Email = %s",
                (value,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()

    def get_tour_id_tour(self, value):
        cursor = self.__my_connection.cursor()
        try:
           
            cursor.execute("SELECT * FROM tour_information WHERE Tour_Id = %s", (value,))
            return cursor.fetchone()
        finally:
            cursor.close()



    def show_data_n_id_buy(self, id_val,id):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM buy_information WHERE National_code = %s AND tour_id = %s", (id_val, id,))

      
            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()

    def show_data_id_p_buy(self, passid,id):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM buy_information WHERE passport_id = %s AND tour_id=%s", (passid,id,))
 
            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()

    def show_data_phone_number_buy(self, phone_number,id):
        cursor = self.__my_connection.cursor()
        try:
            
            cursor.execute(
                "SELECT * FROM buy_information WHERE Phone_number = %s AND tour_id = %s", (phone_number, id))

            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()

    def show_data_email_buy(self, email,id):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM buy_information WHERE Email = %s AND tour_id=%s", (email,id,))

            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()


    def get_capacity(self, val, var):
        cursor = self.__my_connection.cursor()
        try:
            sql = 'UPDATE tour_information SET capacity=%s WHERE Tour_id=%s'
            values = (val, var)
            cursor.execute(sql, values)
            
            sql_b = 'UPDATE buy_information SET capacity=%s,reminder=%s WHERE Tour_id=%s'
            values_b = (val,val, var)
            cursor.execute(sql_b, values_b)
            
            self.__my_connection.commit()

            cursor.execute("SELECT * FROM tour_information WHERE tour_Id=%s", (var,))
            result = cursor.fetchone()
            return result
        finally:
            cursor.close()

    def show_data_nation_id(self, id_val): 
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute(
                "SELECT * FROM passengers_information WHERE National_Id = %s",
                (id_val,)
            )
        
            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()

    def get_next_tour_id_de(self, id_val):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM tour_information WHERE Tour_id = %s", (id_val,))
            
            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()

    def price_get(self, id_val):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT price FROM tour_information WHERE Tour_id = %s", (id_val,))

            results = cursor.fetchall()
            if results:
                return results[0]
            else:
                return None
        finally:
            cursor.close()
    def update_buy(self,n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,gen,fathe,birth,age,country,provin,addre,attr,spacial,departure,destina,duration,minrequired,tour_id,national_id,sta,fini,tour_status):
        try:
            cursor=self.__my_connection.cursor()
            sql = """
                UPDATE buy_information SET
                national_code=%s, first_name=%s, last_name=%s, passport_id=%s, email=%s, phone_number=%s, tour_id=%s, title=%s, reminder=%s, price=%s, number=%s, total_price=%s, paid=%s, reminder_price=%s,Gender=%s,fathes_name=%s,birth_year=%s,age=%s,country=%s,province=%s,address=%s,attributes=%s,spacial_needs=%s,departure=%s,destination=%s,duration_day=%s,min_required=%s,start_date=%s,return_date=%s,tour_status=%s
                WHERE tour_Id = %s AND national_code=%s
            """
            values = ( n_id, f_n, l_n, pas_i, em, ph_n, t_i, til, rmi, pr, num, tot, pai, remin_p,gen,fathe,birth,age,country,provin,addre,attr,spacial,departure,destina,duration,minrequired,sta,fini,tour_status,tour_id,national_id)
            cursor.execute(sql, values)
            self.__my_connection.commit()
            self.messagebox.show_info("Update", "Information updated successfully")
            return True

        except Exception as e:
            self.messagebox.show_error("Error", str(e))
            return False
    def update_reminder(self,val,var):
        cursor=self.__my_connection.cursor()
        sql = 'UPDATE tour_information SET capacity=%s WHERE Tour_id=%s'
        values = (val, var)
        cursor.execute(sql, values)
        self.__my_connection.commit()
    def update_reminder_delete(self,val,var):
        cursor=self.__my_connection.cursor()
        sql = 'UPDATE tour_information SET capacity=%s WHERE Tour_id=%s'
        values = (val, var)
        cursor.execute(sql, values)
        self.__my_connection.commit()
        
    def delete_buy(self,id_tour,n_id):
        cursor=self.__my_connection.cursor()
        try:
            cursor.execute("DELETE FROM buy_information WHERE tour_id=%s AND national_code=%s",(id_tour,n_id,))
            self.__my_connection.commit()
            self.messagebox.show_info('Delete','Buy Delete Successfully')
        except Exception as e:
            self.messagebox.show_error("Error", str(e))
    def fetch_all_buys(self):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute("""SELECT * FROM buy_information""")
            return cursor.fetchall()
            
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not fetch data: {e}")
            return []
    
    
    def get_all_pass(self,national):
        cursor=self.__my_connection.cursor()
        try:
            cursor.execute('SELECT * FROM passengers_information WHERE National_Id=%s',(national,))
            return cursor.fetchall()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')

    def get_all_tours(self,t_i):
        cursor=self.__my_connection.cursor()
        try:
            cursor.execute('SELECT * FROM tour_information WHERE tour_id=%s',(t_i,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error('Error',f'Error: {e}')

    def change_reminder_delete(self,rem,tour):
        cursor=self.__my_connection.cursor()
        cursor.execute('UPDATE buy_information SET reminder=%s,capacity=%s WHERE tour_id=%s',(rem,rem,tour))
        self.__my_connection.commit()

    def get_status_buy(self,tour):
        cursor=self.__my_connection.cursor()
        cursor.execute('SELECT tour_status FROM tour_information WHERE Tour_Id=%s',(tour,))
        return cursor.fetchall()          

    def excel_passenger(self):
        try:
            cursor = self.__my_connection.cursor()
            cursor.execute("SELECT * FROM passengers_information")

            data = cursor.fetchall()

            wb = Workbook()
            ws = wb.active

            ws.title = "Passengers"

            ws.append([
                "National ID",
                "First Name",
                "Last Name",
                "Passport ID",
                "Gender",
                "Father Name",
                "Birth Year",
                "Age",
                "Phone Number",
                "Email",
                "Country",
                "Province",
                "Address",
                "Attributes",
                "Special Needs"
            ])

            for i in data:
                ws.append(i)

            save=filedialog.asksaveasfilename(defaultextension='.xlsx',filetypes=[('Excel Files','*.xlsx')])
            if save:
                wb.save(save)

                self.messagebox.show_info("Export","Excel file created successfully.")
        except Exception as e:
            self.messagebox.show_info("Export",F"Error: {e}")
            return
        
    def excel_tour(self):
        cursor = self.__my_connection.cursor()
        cursor.execute("SELECT * FROM tour_information")

        data = cursor.fetchall()

        wb = Workbook()
        ws = wb.active

        ws.title = "Tour"

        ws.append(["Tour ID",
                   "Title",
                   "Departure",
                   "Destination",
                   "Duration Day",
                   "Price",
                   "Capacity",
                   "Min Required",
                   "Start Date",
                   "Return Date",
                   "Issue Day",
                   "Status"
        ])

        for i in data:
            ws.append(i)

        save=filedialog.asksaveasfilename(defaultextension='.xlsx',filetypes=[('Excel Files','*.xlsx')])
        if save:
            wb.save(save)

            self.messagebox.show_info("Export","Excel file created successfully.")
    
    def excel_buy(self):
        cursor = self.__my_connection.cursor()
        cursor.execute("SELECT * FROM buy_information")

        data = cursor.fetchall()

        wb = Workbook()
        ws = wb.active

        ws.title = "buy"

        ws.append(["National ID",
                   "First Name",
                   "Last Name",
                   "Passport ID",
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
                   "Father Name",
                   "Birth Year",
                   "Age",
                   "Country",
                   "Province",
                   "Address",
                   "Attributes",
                   "Special Needs"
                   "Departure",
                   "Destination",
                   "Duration Day",
                   "Capacity",
                   "Min Required",
                   "Start Date",
                   "Return Date",
                   "Tour Status",
        ])

        for i in data:
            ws.append(i)

        save=filedialog.asksaveasfilename(defaultextension='.xlsx',filetypes=[('Excel Files','*.xlsx')])
        if save:
            wb.save(save)

            self.messagebox.show_info("Export","Excel file created successfully.")
    def add_user(self, username, password, add_user, delete_user, change_password):
        cursor = self.__my_connection.cursor()
        try:
            sql = "INSERT INTO users_information (username, password, add_user, delete_user, change_password) VALUES (%s, %s, %s, %s, %s)"
            values = (username, password, add_user, delete_user, change_password)
            cursor.execute(sql, values)
            self.__my_connection.commit()
            self.messagebox.show_info("Add User", "User added successfully.")
            return True
        except mysql.connector.IntegrityError as e:
            err = str(e).lower()
            if "duplicate entry" in err:
                if "username" in err:
                    self.messagebox.show_error("Error", "Username Already Exists")
                elif "password" in err:
                    self.messagebox.show_error("Error", "Password Already Exists")
            return False
        finally:
            cursor.close()

    def get_all_usernames(self):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT username FROM users_information")
            return [row[0] for row in cursor.fetchall()]
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not fetch usernames: {e}")
            return []
        finally:
            cursor.close()

    def change_password(self, username, new_password):
        cursor = self.__my_connection.cursor()
        try:
            sql = "UPDATE users_information SET password = %s WHERE username = %s"
            values = (new_password, username)
            cursor.execute(sql, values)
            self.__my_connection.commit()
            self.messagebox.show_info("Change Password", "Password changed successfully.")
            return True
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not change password: {e}")
            return False
        finally:
            cursor.close()

    def fetch_all_users(self):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM users_information")
            return cursor.fetchall()
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not fetch data: {e}")
            return []
        finally:
            cursor.close()

    def validate_user(self, username, password):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT * FROM users_information WHERE username = %s AND password = %s", (username, password))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error("Error", f"Error: {e}")
            return None
        finally:
            cursor.close()

    def create_admin_user(self):
        cursor = self.__my_connection.cursor()
        try:
            sql = "INSERT INTO users_information (username, password, add_user, delete_user, change_password) VALUES (%s, %s, %s, %s, %s)"
            values = ("admin", "admin123", True, True, True)
            cursor.execute(sql, values)
            self.__my_connection.commit()
        except mysql.connector.IntegrityError:
            pass
        finally:
            cursor.close()

    def delete_user(self, username):
        cursor = self.__my_connection.cursor()
        try:
            sql = "DELETE FROM users_information WHERE username = %s"
            cursor.execute(sql, (username,))
            self.__my_connection.commit()
            self.messagebox.show_info("Delete User", "User deleted successfully.")
            return True
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not delete user: {e}")
            return False
        finally:
            cursor.close()

    def clear(self):
        self.__my_connection.close()

    def reaset(self):
        try:
            cursor=self.__my_connection.cursor()
            cursor.execute('DROP TABLE tour_information')
            cursor.execute('DROP TABLE passengers_information')
            cursor.execute('DROP TABLE buy_information')
            self.messagebox.show_info('Reaset','Reaset Database Successfuly.')
            DB(self.master)
        except Exception as e:
            self.messagebox.show_info('Reaset Error',f'Error: {e}')

    def reset_connection(self):
        try:
            if self.__my_connection:
                self.__my_connection.commit()
                self.__my_connection.close()
        except:
            pass

        self.__my_connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123456",
            database="Tour_Manager"
        )

    def create_bc(self):
        try:
            filepath=filedialog.asksaveasfilename(defaultextension='.sql',filetypes=[('SQL Files','*.sql')])
            if not filepath:
                return
            env=os.environ.copy()
            env['MYSQL_PWD']='123456'
            with open(filepath,mode='w',encoding='utf-8') as file:
                result = subprocess.run(['mysqldump','-u','root','Tour_Manager'],env=env,stdout=file,check=True)
            if result.returncode == 0:
                self.messagebox.show_info('Backup','Backup Create Successfully')
        except Exception as e:
            self.messagebox.show_info('Backup Error',f'Error: {e}')

    def restor_bc(self):
        try:
            answer = self.messagebox.ask_yes_no("Restore Backup","Current Data May Be Overwritten.\nDo You Want To Continue?")
            if not answer:
                return
            filepath = filedialog.askopenfilename(title="Select Backup File",filetypes=[("SQL Files", "*.sql")])
            if not filepath:
                return
            env=os.environ.copy()
            env['MYSQL_PWD']='123456'
            with open(filepath, "rb") as file:
                result = subprocess.run(['mysql','-u', 'root','Tour_Manager'],env=env,stdin=file,check=True)
            if result.returncode == 0:
                self.messagebox.show_info("Restore","Database restored successfully.")
            else:
                return
        except Exception as e:
            self.messagebox.show_error("Error",f'Error: {e}')
    def get_user_permissions(self, username):
        cursor = self.__my_connection.cursor()
        try:
            cursor.execute("SELECT add_user, delete_user, change_password FROM users_information WHERE username = %s", (username,))
            return cursor.fetchone()
        except Exception as e:
            self.messagebox.show_error("Error", f"Could not fetch permissions: {e}")
            return None
        finally:
            cursor.close()