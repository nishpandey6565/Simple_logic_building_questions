# create a student class with constructor 
# create object and display details

# implementation getter and setter for marks
# calculate grade using methods
# create departments container class to store multiple students

# handle invalid marks using Exception Handling 
# Use datatime module to store admission date

# Create grade py.module and import 
# Implement student meeritstudent inheritance and overridde grade calculation method
# create thread for report generation using sleep() and join()
from datetime import datetime
import threading
import time
import grade

class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
        self.addmission_date=datetime.now()

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,value):
        if isinstance(value, bool) or not isinstance(value, (int,float)) or not 0 <= value <= 100:
            raise ValueError ("Marks must be between 0 and 100")

        self.__marks =value

    def calculate_grade(self):
        return grade.calculate_grade(self.marks)

    def display(self):
        print(f"Student Name:{self.name}")
        print(f"Roll no.:{self.roll_no}")
        print(f"Marks: {self.marks}")
        print(f"Grade:{self.calculate_grade()}")
        print(f"Addmission date: {self.addmission_date}")

class Department:
    def __init__(self,dept_name):
        self.department_name=dept_name
        self.students_list=[]

    def add_students(self,student):
        self.students_list.append(student)

    def display_students(self):
        print("\nDepartment:", self.department_name)

        for student in self.students_list:
            student.display()
            print("--------------------------------")

class MeritStudent(Student):
    def calculate_grade(self):
        if self.marks>=85:
            return "A+ (merit)"
        else:
            return super().calculate_grade()

def generate_report(department):
    print("\nGenerating Student Report")
    time.sleep(2)
    department.display_students()

    print("\nGenrated report successfully")

# Main Program
try:
    s1 = Student("Rahul", 101, 78)
    s2 = MeritStudent("Priya", 102, 95)

    # Invalid marks testing
    s3 = Student("Amit", 103, 150)

except ValueError as e:
    print("Error:", e)


# Create Department
d1 = Department("Computer Science")

d1.add_students(s1)
d1.add_students(s2)

# Create Thread
t1 = threading.Thread(
    target=generate_report,
    args=(d1,)
)

t1.start()
t1.join()

print("\nMain Program Completed")
