
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT
)
""")
conn.commit()



def add_student():
    print("\n--- Add Student ---")

    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()

    if not name or not department:
        print("Name and Department cannot be empty!")
        return

    try:
        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?)",
            (roll_no, name, department)
        )

        conn.commit()
        print("Student Added Successfully!")

    except sqlite3.IntegrityError:
        print("This Roll Number already exists!")



def view_students():
    print("\n--- View Students ---")

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        for student in records:
            print("Roll Number:", student[0])
            print("Name:", student[1])
            print("Department:", student[2])
            print("------------------")
    else:
        print("No Students Found")
def search_student():
    print("\n--- Search Student ---")
    roll_no = int(input("Enter Roll Number: "))

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Found!")
        print("Roll Number:", student[0])
        print("Name:", student[1])
        print("Department:", student[2])
    else:
        print("Student Not Found!")

def update_student():
    print("\n--- Update Student ---")

    roll_no = int(input("Enter Roll Number: "))

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student:
        print("Current Name:", student[1])
        print("Current Department:", student[2])

        new_name = input("Enter New Name: ")
        new_department = input("Enter New Department: ")

        cursor.execute(
            "UPDATE students SET name = ?, department = ? WHERE roll_no = ?",
            (new_name, new_department, roll_no)
        )

        conn.commit()

        print("Student Updated Successfully!")

    else:
        print("Student Not Found!")


def delete_student():
    print("\n--- Delete Student ---")

    roll_no = int(input("Enter Roll Number: "))

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student:
        print("Student Name:", student[1])

        confirm = input("Do you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE roll_no = ?",
                (roll_no,)
            )

            conn.commit()
            print("Student Deleted Successfully!")

        else:
            print("Deletion Cancelled!")

    else:
        print("Student Not Found!")





def main():
    while True:
        print("\nSTUDENT MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6.Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()
        
        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


try:
    main()
finally:
    conn.close()
