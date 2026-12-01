# Question: Create a Python program for an ATM withdrawal system.

# Requirements:
# 1. Create a class named BankAccount.
# 2. Initialize account balance using a constructor.
# 3. Create a method withdraw(amount).
# 4. If the withdrawal amount is greater than the balance, raise a ValueError with the message "Insufficient Balance".
# 5. If the withdrawal amount is zero or negative, raise a ValueError with the message "Invalid Withdrawal Amount".
# 6. Handle exceptions using try and except.
# 7. Use finally to display "Transaction Completed".

class BankAccount:
    def __init__(self,account_balance):
        self.account_balance=account_balance

    def withdraw(self,amount):
        try:
            if amount <=0:
                raise ValueError("Invalid Withdrawal Amount")
            elif amount>self.account_balance:
                raise ValueError("Insufficient balance")
            self.account_balance=self.account_balance-amount
            print("Remaining balance:",self.account_balance)
        except ValueError as e:
            print("Error:",e)
        finally:
            print("Transaction completed")

b1=BankAccount(15000)
b1.withdraw(20000)