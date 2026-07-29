class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def details(self):
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Gender     : {self.gender}")


class Student(Person):
    student_count = 1000

    def __init__(self, name, age, gender, branch, course, marks):
        super().__init__(name, age, gender)

        Student.student_count += 1
        self.student_id = Student.student_count
        self.branch = branch
        self.course = course
        self.marks = marks

    def percentage(self):
        return sum(self.marks) / len(self.marks)

    def details(self):
        super().details()
        print(f"Student ID : {self.student_id}")
        print(f"Branch     : {self.branch}")
        print(f"Course     : {self.course}")
        print(f"Percentage : {self.percentage():.2f}%")
        print("-" * 40)


class Employee(Person):
    employee_count = 500

    def __init__(self, name, age, gender, department,
                 salary_per_day, role, email, subjects=None):

        super().__init__(name, age, gender)

        Employee.employee_count += 1
        self.emp_id = Employee.employee_count
        self.department = department
        self.salary_per_day = salary_per_day
        self.role = role
        self.email = email
        self.subjects = subjects if subjects else []

    def calculate_salary(self, working_days):
        return self.salary_per_day * working_days

    def add_subject(self, subject):
        self.subjects.append(subject)

    def details(self):
        super().details()
        print(f"Employee ID : {self.emp_id}")
        print(f"Department  : {self.department}")
        print(f"Role        : {self.role}")
        print(f"Email       : {self.email}")
        print(f"Subjects    : {', '.join(self.subjects)}")
        print("-" * 40)


class University:
    def __init__(self, name):
        self.name = name
        self.students = {}
        self.employees = {}

    # ---------------- Student Methods ----------------

    def add_new_student(self, name, age, gender, branch, course, marks):
        student = Student(name, age, gender, branch, course, marks)
        self.students[student.student_id] = student
        print("Student Added Successfully.")
        print("Student ID:", student.student_id)

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            print("Student Removed Successfully.")
        else:
            print("Student Not Found.")

    def display_students(self):
        if not self.students:
            print("No Students Found.")
        else:
            for student in self.students.values():
                student.details()

    def total_students(self, course=None, branch=None, gender=None):
        result = list(self.students.values())

        if course:
            result = [i for i in result if i.course.lower() == course.lower()]

        if branch:
            result = [i for i in result if i.branch.lower() == branch.lower()]

        if gender:
            result = [i for i in result if i.gender.lower() == gender.lower()]

        print("Total Students:", len(result))

    # ---------------- Employee Methods ----------------

    def add_new_employee(self, name, age, gender, department,
                         salary_per_day, role, email, subjects):

        employee = Employee(name, age, gender, department,
                            salary_per_day, role, email, subjects)

        self.employees[employee.emp_id] = employee

        print("Employee Added Successfully.")
        print("Employee ID:", employee.emp_id)

    def remove_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            print("Employee Removed Successfully.")
        else:
            print("Employee Not Found.")

    def display_employees(self):
        if not self.employees:
            print("No Employees Found.")
        else:
            for employee in self.employees.values():
                employee.details()

    def total_employees(self, department=None, gender=None, subject=None):
        result = list(self.employees.values())

        if department:
            result = [i for i in result if i.department.lower() == department.lower()]

        if gender:
            result = [i for i in result if i.gender.lower() == gender.lower()]

        if subject:
            result = [i for i in result if subject in i.subjects]

        print("Total Employees:", len(result))


# ---------------- Main Program ----------------

university = University("VJIT")

while True:

    print("\n========== UNIVERSITY MANAGEMENT ==========")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Display Students")
    print("4. Total Students")
    print("5. Add Employee")
    print("6. Remove Employee")
    print("7. Display Employees")
    print("8. Total Employees")
    print("9. Calculate Employee Salary")
    print("10. Add Subject to Employee")
    print("11. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:

        name = input("Name: ")
        age = int(input("Age: "))
        gender = input("Gender: ")
        branch = input("Branch: ")
        course = input("Course: ")

        marks = list(map(int, input("Enter Marks (space separated): ").split()))

        university.add_new_student(name, age, gender, branch, course, marks)

    elif choice == 2:

        sid = int(input("Enter Student ID: "))
        university.remove_student(sid)

    elif choice == 3:

        university.display_students()

    elif choice == 4:

        course = input("Course (Enter for All): ")
        branch = input("Branch (Enter for All): ")
        gender = input("Gender (Enter for All): ")

        university.total_students(
            course if course else None,
            branch if branch else None,
            gender if gender else None
        )

    elif choice == 5:

        name = input("Name: ")
        age = int(input("Age: "))
        gender = input("Gender: ")
        department = input("Department: ")
        salary = float(input("Salary Per Day: "))
        role = input("Role: ")
        email = input("Email: ")

        subjects = input("Subjects (comma separated): ").split(",")

        university.add_new_employee(name, age, gender,
                                    department, salary,
                                    role, email, subjects)

    elif choice == 6:

        eid = int(input("Enter Employee ID: "))
        university.remove_employee(eid)

    elif choice == 7:

        university.display_employees()

    elif choice == 8:

        dept = input("Department (Enter for All): ")
        gender = input("Gender (Enter for All): ")
        subject = input("Subject (Enter for All): ")

        university.total_employees(
            dept if dept else None,
            gender if gender else None,
            subject if subject else None
        )

    elif choice == 9:

        eid = int(input("Employee ID: "))

        if eid in university.employees:
            days = int(input("Working Days: "))
            salary = university.employees[eid].calculate_salary(days)
            print("Total Salary:", salary)
        else:
            print("Employee Not Found.")

    elif choice == 10:

        eid = int(input("Employee ID: "))

        if eid in university.employees:
            subject = input("Enter New Subject: ")
            university.employees[eid].add_subject(subject)
            print("Subject Added Successfully.")
        else:
            print("Employee Not Found.")

    elif choice == 11:

        print("Thank You!")
        break

    else:
        print("Invalid Choice.")