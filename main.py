from database import create_table
from operations import *

def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student Marks")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")

create_table()

while True:
    menu()

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            name = input("Name: ")
            age = int(input("Age: "))
            dept = input("Department: ")
            marks = int(input("Marks: "))
            attendance = int(input("Attendance: "))
            add_student(name, age, dept, marks, attendance)

        elif choice == 2:
            view_students()

        elif choice == 3:
            student_id = int(input("Enter ID: "))
            marks = int(input("New Marks: "))
            update_student(student_id, marks)

        elif choice == 4:
            student_id = int(input("Enter ID: "))
            delete_student(student_id)

        elif choice == 5:
            name = input("Enter name to search: ")
            search_student(name)

        elif choice == 6:
            print("Exiting...")
            break

        else:
            print("❌ Invalid choice")

    except Exception as e:
        print("Error:", e)
