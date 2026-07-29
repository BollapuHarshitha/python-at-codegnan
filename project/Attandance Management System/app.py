students = {}
faculty = {}
# Admin credentials
admin_username = input("Set Admin Username: ")
admin_password = input("Set Admin Password: ")
#Admin Functions
def admin_login(username, password):
    return username == admin_username and password == admin_password
def add_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    if sid not in students:
        students[sid] = {"name": name, "attendance": []}
        print("Student Added Successfully")
    else:
        print("Student Already Exists")
def remove_student():
    sid = int(input("Enter Student ID: "))
    if sid in students:
        del students[sid]
        print("Student Removed Successfully")
    else:
        print("Student Not Found")
def view_students():
    if not students:
        print("No Students Available")
    else:
        print("\nStudent List")
        for sid, data in students.items():
            print(sid, "-", data["name"])
#Faculty Functions
def add_faculty():
    fid = int(input("Enter Faculty ID: "))
    name = input("Enter Faculty Name: ")
    password = input("Enter Faculty Password: ")
    faculty[fid] = {"name": name, "password": password}
    print("Faculty Added Successfully")
def faculty_login(fid, password):
    return fid in faculty and faculty[fid]["password"] == password
def mark_attendance():
    sid = int(input("Enter Student ID: "))
    if sid in students:
        status = input("Enter Attendance (P/A): ").upper()
        if status in ["P", "A"]:
            students[sid]["attendance"].append(status)
            print("Attendance Marked")
        else:
            print("Invalid Attendance")
    else:
        print("Student Not Found")
def view_attendance():
    sid = int(input("Enter Student ID: "))
    if sid in students:
        print("Student Name:", students[sid]["name"])
        print("Attendance:", students[sid]["attendance"])
    else:
        print("Student Not Found")
#Student Functions
def student_login(sid):
    return sid in students
def attendance_percentage(sid):
    total = len(students[sid]["attendance"])
    if total == 0:
        print("No Attendance Records")
    else:
        present = students[sid]["attendance"].count("P")
        percentage = (present / total) * 100
        print("Attendance Percentage:", percentage)
while True:
    print("\nAttendance Management System")
    print("1. Admin")
    print("2. Faculty")
    print("3. Student")
    print("4. Exit")
    choice = input("Enter Your Choice: ")
#Admin
    if choice == "1":
        username = input("Enter Username: ")
        password = input("Enter Password: ")
        if admin_login(username, password):
            while True:
                print("\nAdmin Menu")
                print("1. Add Student")
                print("2. Remove Student")
                print("3. View Students")
                print("4. Add Faculty")
                print("5. Logout")

                ch = input("Enter Choice: ")
                if ch == "1":
                    add_student()
                elif ch == "2":
                    remove_student()
                elif ch == "3":
                    view_students()
                elif ch == "4":
                    add_faculty()
                elif ch == "5":
                    break
                else:
                    print("Invalid Choice")
        else:
            print("Invalid Admin Login")
#Faculty
    elif choice == "2":
        fid = int(input("Enter Faculty ID: "))
        password = input("Enter Password: ")
        if faculty_login(fid, password):
            while True:
                print("\nFaculty Menu")
                print("1. Mark Attendance")
                print("2. View Attendance")
                print("3. Logout")

                ch = input("Enter Choice: ")
                if ch == "1":
                    mark_attendance()
                elif ch == "2":
                    view_attendance()
                elif ch == "3":
                    break
                else:
                    print("Invalid Choice")
        else:
            print("Invalid Faculty Login")
#Student
    elif choice == "3":
        sid = int(input("Enter Student ID: "))
        if student_login(sid):
            while True:
                print("\nStudent Menu")
                print("1. View Attendance")
                print("2. Attendance Percentage")
                print("3. Logout")

                ch = input("Enter Choice: ")
                if ch == "1":
                    view_attendance()
                elif ch == "2":
                    attendance_percentage(sid)
                elif ch == "3":
                    break
                else:
                    print("Invalid Choice")
        else:
            print("Invalid Student ID")

    elif choice == "4":
        print("Thank You")
        break

    else:
        print("Invalid Choice")