# Create a thread that accepts a number as an argument and prints its multiplication table.

import threading

def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

t1 = threading.Thread(target=table, args=(5,))

t1.start()
t1.join()