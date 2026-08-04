students = []


def add_student():
    student_id = input("Enter Student ID: ")

    # Check for duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    gender = input("Enter Student Gender (Male/Female): ")
    department = input("Enter Student Department: ")
    section = input("Enter Student Section: ")
    email = input("Enter Student Email: ")
    phone_number = input("Enter Student Phone Number: ")
    address = input("Enter Student Address: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "gender": gender,
        "department": department,
        "section": section,
        "email": email,
        "phone_number": phone_number,
        "address": address,
    }

    students.append(student)
    print("\nStudent details added successfully.\n")


def display_students():
    if not students:
        print("\nNo student details available.\n")
        return

    print("\n========== STUDENT DETAILS ==========\n")

    for student in students:
        print(f"ID          : {student['id']}")
        print(f"Name        : {student['name']}")
        print(f"Age         : {student['age']}")
        print(f"Gender      : {student['gender']}")
        print(f"Department  : {student['department']}")
        print(f"Section     : {student['section']}")
        print(f"Email       : {student['email']}")
        print(f"Phone       : {student['phone_number']}")
        print(f"Address     : {student['address']}")
        print("-" * 40)


def search_student():
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found\n")
            print(student)
            return

    print("Student not found.")


def update_details():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("\nCurrent Details")
            print(student)

            student["name"] = input("Enter New Name: ")
            student["age"] = int(input("Enter New Age: "))
            student["gender"] = input("Enter New Gender: ")
            student["department"] = input("Enter New Department: ")
            student["section"] = input("Enter New Section: ")
            student["email"] = input("Enter New Email: ")
            student["phone_number"] = input("Enter New Phone Number: ")
            student["address"] = input("Enter New Address: ")

            print("\nStudent details updated successfully.\n")
            return

    print("Student not found.")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("\nStudent details deleted successfully.\n")
            return

    print("Student not found.")


def exit_program():
    print("\nExiting the program...")
    print("Thank you!")


while True:

    print("""
========== STUDENT MANAGEMENT SYSTEM ==========

1. Add Student
2. Display Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

===============================================
""")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    match choice:
        case 1:
            add_student()
        case 2:
            display_students()
        case 3:
            search_student()
        case 4:
            update_details()
        case 5:
            delete_student()
        case 6:
            exit_program()
            break
        case _:
            print("Invalid choice. Please try again.\n")