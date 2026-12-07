class Student:
    def __init__(self, name, marks):
        self.name = name
        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks")
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs Improvement"

    def display_result(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("--------------------")


students = []

print("Welcome to Student Result System!")
print("Let's check student results.\n")

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent",i+1)
    
    name = input("Enter student name: ")

    while True:
        try:
            marks = int(input("Enter marks: "))
            student = Student(name, marks)
            students.append(student)
            break

        except ValueError:
            print("Invalid marks! Enter marks between 0 and 100.")

print("\nSTUDENT RESULTS")
print("====================")

for student in students:
    student.display_result()

print("\nThank you for using Student Result System!")
print("Have a great day!")