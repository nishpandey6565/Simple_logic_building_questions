# Create a class named Employee with the following requirements:
# 1. Initialize name and salary using a constructor.
# 2. Make salary a private attribute.
# 3. Create a getter method to access salary.
# 4. Create a setter method to update salary, but accept only positive values.
# 5. If the salary is negative or zero, display "Invalid Salary".

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

    def get_salary(self) -> int:
        return self.__salary

    def set_salary(self,new_salary):
        if new_salary <= 0:
            print("Invalid salary")
        else:
            self.__salary=new_salary
            print(f"{self.__salary} is updated salary")

emp=Employee("Rahul",15000)
print(f"{emp.get_salary()}")
emp.set_salary(-10)
emp.set_salary(20000)