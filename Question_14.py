# Problem: Given a 2D array, calculate the sum of each row and each column.
# Input:
# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])
# Expected output:
# Row sums:    [ 60 150 240]
# Column sums: [120 150 180]

import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

row_sum = np.sum(arr, axis=1)
column_sum = np.sum(arr, axis=0)

print("Row sums:", row_sum)
print("Column sums:", column_sum)