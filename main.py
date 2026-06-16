import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="student_db"
)

cursor = conn.cursor()

def add_student():
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    age = int(input("Enter Age: "))

    query = """
    INSERT INTO students(name, department, age)
    VALUES (%s, %s, %s)
    """

    values = (name, department, age)

    cursor.execute(query, values)
    conn.commit()

    print("Student Added Successfully!")

def view_students():

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    for student in students:
        print(student)

def update_student():

    student_id = int(input("Enter Student ID: "))
    new_name = input("Enter New Name: ")

    query = """
    UPDATE students
    SET name=%s
    WHERE id=%s
    """

    cursor.execute(query, (new_name, student_id))
    conn.commit()

    print("Student Updated Successfully!")

def delete_student():

    student_id = int(input("Enter Student ID: "))

    query = "DELETE FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))
    conn.commit()

    print("Student Deleted Successfully!")

while True:

    print("\n===== STUDENT DATABASE SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        conn.close()
        break

    else:
        print("Invalid Choice")