class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def display_info(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print("-" * 20)


class ClassList:
    def __init__(self):
        self.students = []

    # Add a new student
    def add_student(self, student):
        self.students.append(student)
        print(f"{student.name} added successfully.\n")

    # Display all students
    def display_students(self):
        if len(self.students) == 0:
            print("No students in the class list.")
        else:
            print("\nCLASS LIST")
            print("=" * 20)

            for student in self.students:
                student.display_info()


# Create class list object
my_class = ClassList()

# Automated menu
while True:
    print("\n1. Add Student")
    print("2. View Class List")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        course = input("Enter Course: ")

        # Create student object
        new_student = Student(student_id, name, course)

        # Add student to class list
        my_class.add_student(new_student)

    elif choice == "2":
        my_class.display_students()

    elif choice == "3":
        print("Program ended.")
        break

    else:
        print("Invalid choice. Try again.")
