# Question: Create a class named Employee with the following requirements:
# 1. Create a private attribute __salary.
# 2. Initialize name and salary using a constructor.
# 3. Create a getter method get_salary() to return salary.
# 4. Create a setter method set_salary() to update salary.
# 5. Salary must not be updated if the new salary is less than or equal to zero.

class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.__salary=salary

    def get_salary(self)-> int:
        return self.__salary

    def set_salary(self,new_salary) -> None:
        if new_salary > 0:
            self.__salary=new_salary
        else:
            print("Invalid salary")

emp=Employee("Rahul",10000)
print("Current salary:", emp.get_salary())
emp.set_salary(20000)
print("Update salary:", emp.get_salary())