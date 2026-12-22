# Create two threads. One prints "Hello" five times and another prints "Python" five times. Add a delay of one second between prints.
import threading
import time

def hello():
    for i in range(5):
        print("Hello")
        time.sleep(1)

def python():
    for i in range(5):
        print("Python")
        time.sleep(1)

t1 = threading.Thread(target=hello)
t2 = threading.Thread(target=python)

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution completed")