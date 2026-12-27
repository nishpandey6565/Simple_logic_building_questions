import datetime
import threading
import time
import payroll_utils


# Q1: Employee Class
class Employee:

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    # Q3: Getter
    def get_salary(self):
        return self.salary

    # Q3: Setter
    def set_salary(self, salary):
        if salary >= 0:
            self.salary = salary
        else:
            print("Invalid Salary")

    # Q4: Gross Salary
    def gross_salary(self):
        hra = self.salary * 0.20
        da = self.salary * 0.10

        return self.salary + hra + da

    # Q4: Net Salary
    def net_salary(self):
        tax = self.calculate_tax(self.gross_salary())
        return self.gross_salary() - tax

    # Q6: Static Method
    @staticmethod
    def calculate_tax(salary):
        return salary * 0.10

    # Q9: Operator Overloading
    def __add__(self, other):
        return self.salary + other.salary


# Q5: Inheritance
class Manager(Employee):

    def manage(self):
        print("Manager manages the team")


class Developer(Employee):

    def develop(self):
        print("Developer writes code")


# Q7: Datetime
class Payroll:

    def display_date(self):
        date = datetime.datetime.now()
        print("Payroll Date:", date)


# Q10: Threading
def process_payroll():
    print("\nPayroll Processing Started")

    time.sleep(2)

    print("Payroll Processing Completed")


# Q2: Create Employee Objects
emp1 = Manager(101, "Amit", 50000)
emp2 = Developer(102, "Rahul", 40000)


# Display Employee Details
print("----- Employee Details -----")

print("Employee ID:", emp1.emp_id)
print("Name:", emp1.name)
print("Salary:", emp1.get_salary())

print("\nEmployee ID:", emp2.emp_id)
print("Name:", emp2.name)
print("Salary:", emp2.get_salary())


# Q3: Setter
emp1.set_salary(55000)

print("\nUpdated Salary:", emp1.get_salary())


# Q4: Gross and Net Salary
print("\n----- Salary Details -----")

print("Gross Salary:", emp1.gross_salary())
print("Net Salary:", emp1.net_salary())


# Q5: Inheritance
print("\n----- Employee Roles -----")

emp1.manage()
emp2.develop()


# Q6: Static Method
print("\nTax:", Employee.calculate_tax(50000))


# Q7: Datetime
p = Payroll()
p.display_date()


# Q8: Import Payroll Utility Module
print("\n----- Payroll Utility -----")

bonus = payroll_utils.calculate_bonus(emp1.salary)
tax = payroll_utils.calculate_tax(emp1.salary)

print("Bonus:", bonus)
print("Tax:", tax)


# Q9: Operator Overloading
print("\n----- Combined Salary -----")

total = emp1 + emp2

print("Combined Salary:", total)


# Q10: Multithreading
print("\n----- Threading -----")

t1 = threading.Thread(target=process_payroll)

t1.start()

t1.join()

print("Main Program Completed")