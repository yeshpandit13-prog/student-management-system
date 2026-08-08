

import mysql.connector

print("================================")
print("   STUDENT MANAGEMENT SYSTEM")
print("================================")

conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="YOUR_EXISTING_PASSWORD"
    database="lab_management"
)

print("MySQL database connected successfully!")

cursor = conn.cursor()


# 1. ADD STUDENT
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")
    email = input("Enter email: ")
    phone = input("Enter phone: ")

    query = """
    INSERT INTO STUDENT (NAME, AGE, COURSE, EMAIL, PHONE)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, age, course, email, phone)

    cursor.execute(query, values)
    conn.commit()

    print("Student added successfully!")


# 2. VIEW ALL STUDENTS
def view_students():
    print("\n--- All Students ---")

    cursor.execute("SELECT * FROM STUDENT")
    students = cursor.fetchall()

    if students:
        for student in students:
            print(student)
    else:
        print("No students found.")


# 3. SEARCH STUDENT
def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ")

    query = "SELECT * FROM STUDENT WHERE STUDENT_ID = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    if student:
        print("Student Found:")
        print(student)
    else:
        print("Student ID not found.")


# 4. UPDATE STUDENT
def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ")

    name = input("Enter new name: ")
    age = input("Enter new age: ")
    course = input("Enter new course: ")
    email = input("Enter new email: ")
    phone = input("Enter new phone: ")

    query = """
    UPDATE STUDENT
    SET NAME=%s,
        AGE=%s,
        COURSE=%s,
        EMAIL=%s,
        PHONE=%s
    WHERE STUDENT_ID=%s
    """

    values = (name, age, course, email, phone, student_id)

    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student ID not found.")

# 5. DELETE STUDENT
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ")

    query = "DELETE FROM STUDENT WHERE STUDENT_ID=%s"

    cursor.execute(query, (student_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student ID not found.")

# 6. MAIN MENU

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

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
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")


cursor.close()
conn.close()