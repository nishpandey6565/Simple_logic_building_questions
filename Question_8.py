# Create two classes: Employee and Department.

# Requirements:
# 1. Employee class should have a constructor accepting name and salary.
# 2. Create a display() method to display employee details.
# 3. Department class should accept department_name.
# 4. Create an empty list to store Employee objects.
# 5. Create add_employee() to add employee objects to the list.
# 6. Create display_employees() to display all employees by calling their display() method.

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print("Employee name: ",self.name)
        print("Salary: ",self.salary)

class Department:
    def __init__(self,dept_name):
        self.dept_name=dept_name
        self.employee_list=[]

    def add_employee(self,employee):
        self.employee_list.append(employee)

    def display_employees(self):
        print("Department:",self.dept_name)
        for employee in self.employee_list:
            employee.display()

e1=Employee("Rahul",10000)
e2=Employee("Priya",20000)

d1=Department("IT")
d1.add_employee(e1)
d1.add_employee(e2)

d1.display_employees()