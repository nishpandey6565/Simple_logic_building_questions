# Problem: Given an array, replace every negative number with zero without using a loop.
# Input:
# arr = np.array([10, -5, 20, -8, 30, -2])
# Expected output:
# [10  0 20  0 30  0]

import numpy as np
arr = np.array([10, -5, 20, -8, 30, -2])
arr[arr < 0] = 0
print(arr)