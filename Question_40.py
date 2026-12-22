# Simulate downloading three files using three threads. Each download takes two seconds. Display the total execution time.

import threading
import time

def download(filename):
    print("Downloading:", filename)
    time.sleep(2)
    print(filename, "downloaded successfully")

start = time.time()

files = ["file1.pdf", "file2.jpg", "file3.mp4"]

threads = []

for file in files:
    t = threading.Thread(target=download, args=(file,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()

print("Total time:", round(end - start, 2), "seconds")