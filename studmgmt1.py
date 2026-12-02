class Student:
    def __init__(self, roll_no, name, age, course):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("----------------------")


class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = Student(roll, name, age, course)
        self.students.append(student)

        print("Student Added Successfully!")

    def view_students(self):
        if len(self.students) == 0:
            print("No Students Found!")
        else:
            for student in self.students:
                student.display()

    def search_student(self):
        roll = input("Enter Roll Number: ")

        for student in self.students:
            if student.roll_no == roll:
                print("Student Found!")
                student.display()
                return

        print("Student Not Found!")

    def delete_student(self):
        roll = input("Enter Roll Number: ")

        for student in self.students:
            if student.roll_no == roll:
                self.students.remove(student)
                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")


# Main Program
sms = StudentManagement()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        sms.add_student()
    elif choice == "2":
        sms.view_students()
    elif choice == "3":
        sms.search_student()
    elif choice == "4":
        sms.delete_student()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")