# Question: Create a class named BankAccount with:
# 1. A constructor that initializes account_number and balance.
# 2. A method deposit(amount) that adds money to the balance.
# 3. A method display_balance() that displays the current balance.
# 4. Create an object, deposit ₹2,000, and display the updated balance.

class  BankAccount:
    def __init__(self, account_number, balance):
        self.account_number=account_number
        self.balance=balance

    def deposit(self,amount):
        self.balance += amount
        print(f"Amount {amount} deposited to your account ")

    def display_balance(self):
        print(f"Your Current balance is: {self.balance}")

b1=BankAccount(5353,0)
b1.display_balance()
b1.deposit(2000)
b1.display_balance()
