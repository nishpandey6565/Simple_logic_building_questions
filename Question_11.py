# Employee Management and Payroll System

# Develop a Python program with the following requirements:
# 1. Create an Employee class with a constructor to initialize employee ID, name and salary.
# 2. Create employee objects and display their details.
# 3. Implement getter and setter for salary using @property and @salary.setter.
# 4. Validate salary. It must be a positive number. Raise ValueError for invalid salary.
# 5. Create a method to calculate annual salary.
# 6. Create a Department class that stores multiple employee objects in a list.
# 7. Use the datetime module to store the employee joining date.
# 8. Create a separate bonus.py module containing a function to calculate employee bonuses and import it.
# 9. Create a Manager class inheriting from Employee. Override the bonus calculation method to provide an additional bonus.
# 10. Use multithreading to generate the department payroll report. Use threading.Thread(), time.sleep() and join().
from datetime import datetime
import bonus
import time
import threading

class Employee:
    def __init__(self,id,name,salary):
        self.employee_id=id
        self.employee_name=name
        self.salary=salary
        self.joining_date=datetime.now()
    
    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self,value):
        if isinstance(value, bool) or not isinstance(value, (float,int)) or value <= 0:
            raise ValueError("Salary must be positive")
        self.__salary=value

    def display_details(self):
        print("Employee Id:",self.employee_id)
        print("Employee name:",self.employee_name)
        print("Salary:",self.salary)
        print("Joining date:",self.joining_date)

    def annual_salary(self):
        return 12*self.salary

    def calculate_bonus(self):
        return bonus.calculate_bonus(self.salary)
    
class Manager(Employee):
    def calculate_bonus(self):
        return self.salary*0.3

class Department:
    def __init__(self,dept_name):
        self.department_name=dept_name
        self.employee_list=[]

    def add_employees(self,employee):
        self.employee_list.append(employee)

    def display_department(self):
        for employee in self.employee_list:
            employee.display_details()

def generate_report(department):
    print("\n---Generate the Employee report---")
    time.sleep(2)

    department.display_department()
    print("\n---Report generated successfully---")


    e1=Employee(101,"Rahul",50000)
    m1=Manager(102,"Priya",100000)
try:
    e2=Employee(103,"Sunny",-10000)

except Exception as e:
    print("Error", e)

d1=Department("Python Development")
d1.add_employees(e1)
d1.add_employees(m1)
d1.add_employees(e2)

t1=threading.Thread(target=generate_report,args=(d1,))

t1.start()
t1.join()

