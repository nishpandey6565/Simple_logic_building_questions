# Create a class named BankAccount with the following requirements:
# 1. Create a constructor accepting account_number and balance.
# 2. Create a method deposit(amount) that adds the given amount to the balance.
# 3. Create a method display_balance() that displays the current balance.
# 4. Create an object with account number 12345 and balance 5000. Deposit ₹2000 and display the updated balance.
# Write the complete Python program.

class BankAccount:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print(f"{amount} deposited in the bank")

    def display_balance(self):
        print(f"Current balance is {self.balance}")

acc=BankAccount(12345,5000)
acc.display_balance()
acc.deposit(2000)
acc.display_balance()
