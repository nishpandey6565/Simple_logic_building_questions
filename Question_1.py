# Question: Create a class named Employee with the following attributes:
# - emp_id
# - name
# - salary
# Requirements:
# 1. Create a constructor to initialize all three attributes.
# 2. Create two employee objects with different values.
# 3. Print their details.

class Employee:
    def __init__(self,emp_id, name, salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary

emp=Employee(101,'Rahul',10000)
emp=Employee(101,'Rahul',10000) 

print("Employee 1")
print(emp.emp_id)
print(emp.salary)
print(emp.name)        

print("Employee 2")
print(emp.emp_id)
print(emp.salary)
print(emp.name)     