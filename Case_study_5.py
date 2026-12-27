# Case Study 3: Employee and Manager Management System
# A company wants to manage employees and managers using inheritance.
# Questions
# Q1. Easy (4 Marks)
# Create an Employee parent class with:
# - Employee ID
# - Employee Name
# - Salary
# - Constructor to initialize attributes.
# - Display method to display employee details.

# Q2. Moderate (3 Marks)
# Create a Manager child class that:
# - Inherits the Employee class.
# - Uses super() to initialize parent attributes.
# - Adds a Department attribute.

# Q3. Moderate (3 Marks)
# Override the display method in the Manager class to display all employee details along with the department.

class Employee:
    def __init__(self,id,name,salary):
        self.emp_id=id
        self.emp_name=name
        self.salary=salary

    def display_details(self):
        print("Employee Id:",self.emp_id)
        print("Employee Name:",self.emp_name)
        print("Salary:",self.salary)

class Manager(Employee):
    def __init__(self, id, name, salary,department):
        super().__init__(id, name, salary)
        self.department=department

    def display_details(self):
        print("Employee Id:",self.emp_id)
        print("Employee Name:",self.emp_name)
        print("Salary:",self.salary)
        print("Department:",self.department)

m=Manager(101,"nisha",10000,"python")
m.display_details()