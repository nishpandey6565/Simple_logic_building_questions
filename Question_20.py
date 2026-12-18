# Question: Create an Employee class with the following features:
# 1. Store employee ID, name and salary.
# 2. Calculate annual salary.
# 3. Increase salary by a given percentage.
# 4. Display employee information.

class Employee:

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def increase_salary(self, percentage):
        self.salary += self.salary * percentage / 100

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Monthly Salary:", self.salary)
        print("Annual Salary:", self.annual_salary())


emp = Employee(101, "Rahul", 30000)

emp.increase_salary(10)

emp.display()