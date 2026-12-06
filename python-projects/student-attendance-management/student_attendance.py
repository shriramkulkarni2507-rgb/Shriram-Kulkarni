# Student Attendance Management System
# Beginner-friendly console project

attendance_records = {}


def add_student():
    roll_number = input("Enter roll number: ").strip()
    name = input("Enter student name: ").strip()

    if not roll_number or not name:
        print("Roll number and name cannot be empty.")
        return

    if roll_number in attendance_records:
        print("A student with this roll number already exists.")
        return

    attendance_records[roll_number] = {
        "name": name,
        "present": 0,
        "absent": 0
    }
    print("Student added successfully.")


def mark_attendance():
    if not attendance_records:
        print("Please add students first.")
        return

    roll_number = input("Enter roll number: ").strip()

    if roll_number not in attendance_records:
        print("Student not found.")
        return

    status = input("Enter P for Present or A for Absent: ").strip().upper()

    if status == "P":
        attendance_records[roll_number]["present"] += 1
        print("Attendance marked Present.")
    elif status == "A":
        attendance_records[roll_number]["absent"] += 1
        print("Attendance marked Absent.")
    else:
        print("Invalid choice. Enter P or A.")


def view_attendance():
    if not attendance_records:
        print("No student records available.")
        return

    print("\n--- Attendance Report ---")
    print("Roll No. | Name | Present | Absent | Attendance %")

    for roll_number, details in attendance_records.items():
        total_days = details["present"] + details["absent"]

        if total_days == 0:
            percentage = 0
        else:
            percentage = (details["present"] / total_days) * 100

        print(
            roll_number, "|",
            details["name"], "|",
            details["present"], "|",
            details["absent"], "|",
            f"{percentage:.1f}%"
        )


def search_student():
    roll_number = input("Enter roll number to search: ").strip()

    if roll_number in attendance_records:
        details = attendance_records[roll_number]
        print("Name:", details["name"])
        print("Present:", details["present"])
        print("Absent:", details["absent"])
    else:
        print("Student not found.")


def main():
    while True:
        print("\n===== Student Attendance Management =====")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance Report")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            search_student()
        elif choice == "5":
            print("Thank you for using the Attendance System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
