import  mysql.connector
import config


def init_db():
    
    conn = mysql.connector.connect(
    host = config.DB_HOST,  
    user = config.DB_USER,
    password = config.DB_PASSWORD
    )
    
    cursor = conn.cursor()
    
    cursor.execute("CREATE DATABASE IF NOT EXISTS sms_db")
    cursor.execute("USE sms_db")
    cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    city VARCHAR(50),
    marks FLOAT
    )
    """)
    print("Database and Table Ready!")
    conn.close()


def get_connection():
    conn = mysql.connector.connect(
    host = config.DB_HOST,  
    user = config.DB_USER,
    password = config.DB_PASSWORD,
    database = config.DB_NAME
    )
    return conn

def add_student(roll_no,name,marks,city):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO students (roll_no, name, marks, city) VALUES (%s, %s, %s, %s)"
    cursor.execute(query,(roll_no,name,marks,city))
    conn.commit() 
    print("student added successfully !")
    conn.close()
#add_student(102, "nikhil", 75, "rajkot")

def view_all_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    row = cursor.fetchall()
    conn.close()
    return row
    
def update_marks(roll_no,new_marks):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE students SET marks = %s WHERE roll_no = %s"
    cursor.execute(query,(new_marks,roll_no,))
    conn.commit()
    print("marks update successfully ")
    conn.close()
    
def delete_student(roll_no):
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM students WHERE roll_no = %s"
    cursor.execute(query,(roll_no,))
    conn.commit()
    print("students delete successfully ")
    conn.close()

def search_student_by_roll(roll_no):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM students WHERE roll_no = %s "
    cursor.execute(query,(roll_no,))
    student = cursor.fetchone()
    conn.close()
    return student
# print("All Students:", view_all_students())
# update_marks(101, 95.0)
# print("After Update:", view_all_students())