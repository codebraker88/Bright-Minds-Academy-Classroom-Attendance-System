students = {}
attendance = {}
student_id_counter = 1
# --------------------------------------------
# Add a new student
# --------------------------------------------
def add_student():
    global student_id_counter
    name = input("Enter the student name: ")
    class_group = input("Enter the class group: ")

    students[student_id_counter] = {
        "name": name,
        "class": class_group
    }

    print(f"\n The Student added successfully with given ID: {student_id_counter}\n")
    student_id_counter += 1
# --------------------------------------------
# Record attendance
# --------------------------------------------
def record_attendance():
    date = input("Enter date (YYYY-MM-DD): ")
    if date not in attendance:
        attendance[date] = {}
    print("\n--- Students List ---")
    for sid, info in students.items():
        print(f"{sid}: {info['name']} ({info['class']})")
    print("\nMark attendance: P = Present, A = Absent")
    for sid, info in students.items():
        status = input(f"{info['name']} (P/A): ").strip().upper()

        if status == "P":
            attendance[date][sid] = "Present"
        else:
            attendance[date][sid] = "Absent"

    print("\nAttendance recorded successfully!\n")
# --------------------------------------------
# View attendance records
# --------------------------------------------
def view_attendance():
    if not attendance:
        print("\nNo attendance records found.\n")
        return

    print("\n------ Attendance Records ------")
    for date, records in attendance.items():
        print(f"\nDate: {date}")
        for sid, status in records.items():
            print(f"  {students[sid]['name']}: {status}")
    print()


# --------------------------------------------
# Search attendance by student name
# --------------------------------------------
def search_attendance():
    name = input("Enter the student name to search: ").lower()

    # Find student by name
    found_student = None
    for sid, info in students.items():
        if info["name"].lower() == name:
            found_student = sid
            break

    if not found_student:
        print("\nStudent not found.\n")
        return

    print(f"\nAttendance record for {students[found_student]['name']}:")

    for date, records in attendance.items():
        if found_student in records:
            print(f"  {date}: {records[found_student]}")
    print()
# --------------------------------------------
# Main menu system
# --------------------------------------------
def main():
    while True:
        print("====================================")
        print("   Bright Minds Attendance System")
        print("***********************************")
        print("1. Add New Student")
        print("2. Record Attendance")
        print("3. View All Attendance")
        print("4. Search Attendance by Student Name")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            record_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            search_attendance()
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")



main()
