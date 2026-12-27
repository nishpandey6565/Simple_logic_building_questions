# Case Study: Student Result Management System

# Create a Python program that:
# 1. Accepts student name, roll number and marks.
# 2. Stores marks in a list.
# 3. Calculates the total and average marks.
# 4. Displays Pass if average is greater than or equal to 40; otherwise displays Fail.

class Student:

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = []

    def calculate(self):

        for i in range(5):
            m = int(input("Enter marks: "))
            self.marks.append(m)

        total = sum(self.marks)
        average = total / len(self.marks)

        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)
        print("Total:", total)
        print("Average:", average)

        if average >= 40:
            print("Pass")
        else:
            print("Fail")


s1 = Student("Rahul", 101)
s1.calculate()


        