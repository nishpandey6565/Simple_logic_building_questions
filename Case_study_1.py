# Case Study 1: Student Result Management System (10 Marks)
# Easy to Moderate
#  10 Marks
# A college wants to develop a Student Result Management System using Python.
# Q1. Easy (4 Marks)
# 1. Create a Student class with Student ID, Name and Marks.
# 2. Create a constructor to initialize these attributes.
# 3. Create an object and display student details.
# Q2. Moderate (4 Marks)
# 1. Create a getter and setter method for Marks.
# 2. Create a method to calculate Grade based on marks:
#    - 90 and above: A
#    - 75–89: B
#    - 60–74: C
#    - Below 60: Fail
# Q3. Difficult (2 Marks)
# 1. Create a static method to check whether the student has passed (marks >= 40).
# 2. Handle invalid marks using exception handling.

class Student:

    # Constructor
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks

    # Method to calculate grade
    def calculate_grade(self):
        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 75:
            return "B"
        elif self.__marks >= 60:
            return "C"
        else:
            return "Fail"

    # Static method
    @staticmethod
    def check_pass(marks):
        return marks >= 40


# Main program
try:
    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    # Validate marks
    if marks < 0 or marks > 100:
        raise ValueError("Invalid marks! Enter marks between 0 and 100.")

    # Create object
    s1 = Student(student_id, name, marks)

    # Display student details
    print("\n--- Student Details ---")
    print("Student ID:", s1.student_id)
    print("Name:", s1.name)
    print("Marks:", s1.get_marks())

    # Calculate grade
    print("Grade:", s1.calculate_grade())

    # Check pass or fail
    if Student.check_pass(s1.get_marks()):
        print("Result: Pass")
    else:
        print("Result: Fail")

except ValueError as e:
    print("Error:", e)
