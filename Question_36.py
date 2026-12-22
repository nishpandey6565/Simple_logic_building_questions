# Create two threads:
# - First thread calculates squares of numbers 1 to 5.
# - Second thread calculates cubes of numbers 1 to 5.

import threading

def square():
    for i in range(1, 6):
        print("Square:", i ** 2)

def cube():
    for i in range(1, 6):
        print("Cube:", i ** 3)

t1 = threading.Thread(target=square)
t2 = threading.Thread(target=cube)

t1.start()
t2.start()

t1.join()
t2.join()