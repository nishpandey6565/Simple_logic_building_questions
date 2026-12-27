# A company wants to create an Employee Salary Management System.
# Q1. (4 Marks)
# Create an Employee class with:
# 1. Employee ID, Name and Salary.
# 2. Constructor to initialize attributes.
# 3. Getter and Setter methods for salary.
# 4. Display employee details.

# Q2. (3 Marks)
# Create methods to calculate:
# - HRA = 20% of basic salary.
# - DA = 10% of basic salary.
# - Gross Salary = Basic + HRA + DA.

# Q3. (3 Marks)
# Create a static method to calculate a 10% employee bonus.

class Employee:
    def __init__(self,id,name,salary):
        self.emp_id=id
        self.emp_name=name
        self.salary=salary

    def get_salary(self):
        return self.salary

    def set_salary(self,salary):
        if salary>0:
            self.salary=salary
        else:
            print("Invalid salary")

    def display_details(self):
        print("Employee id:",self.emp_id)
        print("Employee name:",self.emp_name)
        print("Salary:",self.salary)

    def calculate(self):
        hra=self.salary*0.2
        da=self.salary*0.1
        gross_salary=self.salary+hra+da

        print("HRA:",hra)
        print("DA:",da)
        print("GROSS salary:",gross_salary)
        print("Bonus:",Employee.bonus(gross_salary))

    @staticmethod
    def bonus(salary):
        return salary*0.1


emp=Employee(101,"Rohan",50000)
emp.set_salary(55000)
emp.display_details()
emp.calculate()

