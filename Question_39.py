# Create a shared bank account with an initial balance of ₹1000. 
# Create two threads that withdraw ₹700 and ₹500 respectively. Use a Lock to prevent incorrect balance updates.

import threading

balance = 1000
lock = threading.Lock()

def withdraw(amount):
    global balance

    with lock:
        if balance >= amount:
            balance -= amount
            print(amount, "withdrawn successfully")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance")

t1 = threading.Thread(target=withdraw, args=(700,))
t2 = threading.Thread(target=withdraw, args=(500,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance:", balance)