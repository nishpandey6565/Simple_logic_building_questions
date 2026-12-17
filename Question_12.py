# Question 1: Find the second-largest unique element
# Problem: Given a NumPy array, find the second-largest distinct number without sorting the original array.

# Input:
# arr = np.array([10, 20, 40, 30, 40, 50, 20])

import numpy as np
arr = np.array([10, 20, 40, 30, 40, 50, 20])
unique_arr = np.unique(arr)
sorted_arr = np.sort(unique_arr)
second_largest = sorted_arr[-2]
print(second_largest)