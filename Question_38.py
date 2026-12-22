# Create a thread that sleeps for three seconds. Check whether it is alive before and after execution.

import threading
import time

def task():
    print("Thread started")
    time.sleep(3)
    print("Thread finished")

t1 = threading.Thread(target=task)

t1.start()

print("Is thread alive?", t1.is_alive())

t1.join()

print("Is thread alive?", t1.is_alive())