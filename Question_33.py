# Question: Create two threads. One prints numbers from 1 to 5, and another prints numbers from 6 to 10.
import threading

def print_first():
    for i in range(1, 6):
        print("Thread 1:", i)

def print_second():
    for i in range(6, 11):
        print("Thread 2:", i)

t1 = threading.Thread(target=print_first)
t2 = threading.Thread(target=print_second)

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread completed")