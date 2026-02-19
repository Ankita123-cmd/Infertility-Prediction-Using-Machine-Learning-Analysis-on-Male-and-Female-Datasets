import mysql.connector
from mysql.connector import Error
import os
from datetime import datetime

class Database:
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'localhost')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', 'Password@123')
        self.database = os.getenv('DB_NAME', 'pcos_app')
        self.port = os.getenv('DB_PORT', '3306')
    
    def get_connection(self):
        """Create and return database connection"""
        try:
            connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                port=self.port,
                connection_timeout=10
            )
            return connection
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None
    
    def init_db(self):
        """Initialize database and create tables"""
        try:
            conn = self.get_connection()
            if conn is None:
                print("❌ Cannot connect to MySQL server. Please check if MySQL is running.")
                return False
                
            cursor = conn.cursor()
            
            # Create database if it doesn't exist
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            cursor.execute(f"USE {self.database}")
            
            # Create users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(80) UNIQUE NOT NULL,
                    email VARCHAR(120) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    full_name VARCHAR(100),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT TRUE
                )
            ''')
            
            # Create patient_data table for female PCOS data
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS patient_data_female (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    sl_no INT,
                    patient_file_no VARCHAR(50),
                    pcos_yn ENUM('Y', 'N'),
                    age_yrs DECIMAL(4,1),
                    weight_kg DECIMAL(5,2),
                    height_cm DECIMAL(5,2),
                    bmi DECIMAL(4,2),
                    blood_group VARCHAR(5),
                    pulse_rate_bpm INT,
                    rr_breaths_min INT,
                    hb_gdl DECIMAL(4,1),
                    cycle_ri ENUM('R', 'I'),
                    cycle_length_days INT,
                    marriage_status_yrs DECIMAL(4,1),
                    pregnant_yn ENUM('Y', 'N'),
                    no_abortions INT,
                    beta_hcg_i DECIMAL(8,2),
                    beta_hcg_ii DECIMAL(8,2),
                    fsh_miu_ml DECIMAL(8,2),
                    lh_miu_ml DECIMAL(8,2),
                    fsh_lh_ratio DECIMAL(8,2),
                    hip_inch DECIMAL(5,2),
                    waist_inch DECIMAL(5,2),
                    waist_hip_ratio DECIMAL(4,2),
                    tsh_miu_l DECIMAL(8,2),
                    amh_ng_ml DECIMAL(8,2),
                    prl_ng_ml DECIMAL(8,2),
                    vit_d3_ng_ml DECIMAL(8,2),
                    prg_ng_ml DECIMAL(8,2),
                    rbs_mg_dl DECIMAL(8,2),
                    weight_gain_yn ENUM('Y', 'N'),
                    hair_growth_yn ENUM('Y', 'N'),
                    skin_darkening_yn ENUM('Y', 'N'),
                    hair_loss_yn ENUM('Y', 'N'),
                    pimples_yn ENUM('Y', 'N'),
                    fast_food_yn ENUM('Y', 'N'),
                    reg_exercise_yn ENUM('Y', 'N'),
                    bp_systolic_mmhg INT,
                    bp_diastolic_mmhg INT,
                    follicle_no_l INT,
                    follicle_no_r INT,
                    avg_f_size_l_mm DECIMAL(5,2),
                    avg_f_size_r_mm DECIMAL(5,2),
                    endometrium_mm DECIMAL(5,2),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            ''')
            
            # Create patient_data table for male fertility data
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS patient_data_male (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    sl_no INT,
                    patient_file_no VARCHAR(50),
                    season ENUM('spring', 'summer', 'fall', 'winter'),
                    childish_diseases ENUM('yes', 'no'),
                    accident_trauma ENUM('yes', 'no'),
                    surgical_intervention ENUM('yes', 'no'),
                    high_fevers_last_year ENUM('yes', 'no'),
                    alcohol_consumption ENUM('several_times_day', 'every_day', 'several_times_week', 'once_a_week', 'hardly_ever_or_never'),
                    smoking_habit ENUM('never', 'occasional', 'daily'),
                    sitting_hours DECIMAL(4,2),
                    diagnosis ENUM('Normal', 'Altered'),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            ''')
            
            conn.commit()
            cursor.close()
            conn.close()
            print("✅ Database initialized successfully!")
            return True
            
        except Error as e:
            print(f"❌ Error initializing database: {e}")
            return False
    
    def create_user(self, username, email, password, full_name):
        """Create a new user"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password_hash, full_name) VALUES (%s, %s, %s, %s)",
                (username, email, password, full_name)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error creating user: {e}")
            return False
    
    def get_user_by_username(self, username):
        """Get user by username"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s AND is_active = TRUE", (username,))
            user = cursor.fetchone()
            cursor.close()
            conn.close()
            return user
        except Error as e:
            print(f"Error getting user: {e}")
            return None
    
    def get_user_by_email(self, email):
        """Get user by email"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE email = %s AND is_active = TRUE", (email,))
            user = cursor.fetchone()
            cursor.close()
            conn.close()
            return user
        except Error as e:
            print(f"Error getting user by email: {e}")
            return None
    
    def save_patient_data_female(self, user_id, data):
        """Save female patient data to database"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            cursor = conn.cursor()
            
            query = """
            INSERT INTO patient_data_female (
                user_id, sl_no, patient_file_no, pcos_yn, age_yrs, weight_kg, height_cm, bmi, 
                blood_group, pulse_rate_bpm, rr_breaths_min, hb_gdl, cycle_ri, cycle_length_days, 
                marriage_status_yrs, pregnant_yn, no_abortions, beta_hcg_i, beta_hcg_ii, 
                fsh_miu_ml, lh_miu_ml, fsh_lh_ratio, hip_inch, waist_inch, waist_hip_ratio, 
                tsh_miu_l, amh_ng_ml, prl_ng_ml, vit_d3_ng_ml, prg_ng_ml, rbs_mg_dl, 
                weight_gain_yn, hair_growth_yn, skin_darkening_yn, hair_loss_yn, pimples_yn, 
                fast_food_yn, reg_exercise_yn, bp_systolic_mmhg, bp_diastolic_mmhg, 
                follicle_no_l, follicle_no_r, avg_f_size_l_mm, avg_f_size_r_mm, endometrium_mm
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                     %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 
                     %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            values = (
                user_id, data.get('sl_no'), data.get('patient_file_no'), data.get('pcos_yn'),
                data.get('age'), data.get('weight'), data.get('height'), data.get('bmi'),
                data.get('blood_group'), data.get('pulse_rate'), data.get('rr'), data.get('hb'),
                data.get('cycle_ri'), data.get('cycle_length'), data.get('marriage_status'),
                data.get('pregnant_yn'), data.get('abortions'), data.get('beta_hcg_i'),
                data.get('beta_hcg_ii'), data.get('fsh'), data.get('lh'), data.get('fsh_lh_ratio'),
                data.get('hip'), data.get('waist'), data.get('waist_hip_ratio'), data.get('tsh'),
                data.get('amh'), data.get('prl'), data.get('vit_d3'), data.get('prg'), data.get('rbs'),
                data.get('weight_gain'), data.get('hair_growth'), data.get('skin_darkening'),
                data.get('hair_loss'), data.get('pimples'), data.get('fast_food'), data.get('exercise'),
                data.get('bp_systolic'), data.get('bp_diastolic'), data.get('follicle_left'),
                data.get('follicle_right'), data.get('avg_f_size_left'), data.get('avg_f_size_right'),
                data.get('endometrium')
            )
            
            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error saving female patient data: {e}")
            return False
    
    def save_patient_data_male(self, user_id, data):
        """Save male patient data to database"""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            cursor = conn.cursor()
            
            query = """
            INSERT INTO patient_data_male (
                user_id, sl_no, patient_file_no, season, childish_diseases, accident_trauma,
                surgical_intervention, high_fevers_last_year, alcohol_consumption, smoking_habit,
                sitting_hours, diagnosis
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            values = (
                user_id, data.get('sl_no'), data.get('patient_file_no'), data.get('season'),
                data.get('childish_diseases'), data.get('accident_trauma'), data.get('surgical_intervention'),
                data.get('high_fevers'), data.get('alcohol_consumption'), data.get('smoking_habit'),
                data.get('sitting_hours'), data.get('diagnosis')
            )
            
            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Error as e:
            print(f"Error saving male patient data: {e}")
            return False