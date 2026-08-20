from student import Student
from file_handler import FileHandler


class StudentManager:
    def __init__(self):
        self.file_handler = FileHandler()
        self.students = self.file_handler.load_data()

    def add_student(self):
        try:
            student_id = input("Enter Student ID: ")

            for student in self.students:
                if student["student_id"] == student_id:
                    print("Error: Student ID already exists.")
                    return

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            course = input("Enter Course: ")
            email = input("Enter Email: ")
            marks = float(input("Enter Marks: "))

            student = Student(
                student_id,
                name,
                age,
                course,
                email,
                marks
            )

            self.students.append(student.to_dict())
            self.file_handler.save_data(self.students)

            print("Student added successfully!")

        except ValueError:
            print("Error: Age must be a number and marks must be numeric.")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n===== Student Records =====")

        for student in self.students:
            print("----------------------------")
            print(f"ID: {student['student_id']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}")
            print(f"Email: {student['email']}")
            print(f"Marks: {student['marks']}")

    def search_student(self):
        search = input("Enter Student ID or Name: ").lower()

        found = False

        for student in self.students:
            if (
                search == student["student_id"].lower()
                or search == student["name"].lower()
            ):
                print("\nStudent Found:")
                print(f"ID: {student['student_id']}")
                print(f"Name: {student['name']}")
                print(f"Age: {student['age']}")
                print(f"Course: {student['course']}")
                print(f"Email: {student['email']}")
                print(f"Marks: {student['marks']}")
                found = True

        if not found:
            print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for student in self.students:
            if student["student_id"] == student_id:

                print("Leave blank if you don't want to change a field.")

                name = input(f"Name [{student['name']}]: ")
                age = input(f"Age [{student['age']}]: ")
                course = input(f"Course [{student['course']}]: ")
                email = input(f"Email [{student['email']}]: ")
                marks = input(f"Marks [{student['marks']}]: ")

                if name:
                    student["name"] = name

                if age:
                    student["age"] = int(age)

                if course:
                    student["course"] = course

                if email:
                    student["email"] = email

                if marks:
                    student["marks"] = float(marks)

                self.file_handler.save_data(self.students)

                print("Student updated successfully!")
                return

        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student["student_id"] == student_id:
                self.students.remove(student)
                self.file_handler.save_data(self.students)

                print("Student deleted successfully!")
                return

        print("Student not found.")