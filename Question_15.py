# Problem: Find all elements greater than the average of the array.
# Input:
# arr = np.array([10, 20, 30, 40, 50, 60])
# Expected output:
# Average: 35.0
# Numbers greater than average: [40 50 60]

import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60])
avg = np.mean(arr)
result = arr[arr > avg]
print("Average:", avg)
print("Numbers greater than average:", result)