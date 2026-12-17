# Find duplicate elements without using loops
# Input:
# arr = np.array([10, 20, 30, 20, 40, 10, 50, 30])
# Expected output:
# [10 20 30]
import numpy as np
arr = np.array([10, 20, 30, 20, 40, 10, 50, 30])
unique, counts = np.unique(arr, return_counts=True)
duplicates = unique[counts > 1]
print(duplicates)