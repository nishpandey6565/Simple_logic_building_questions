# Create a 3×3 NumPy array:
# [[10, 20, 30],
#  [40, 50, 60],
#  [70, 80, 90]]
# Perform these operations:
# 1. Print the first row.
# 2. Print the last column.
# 3. Print the element at row 2, column 2.
# 4. Calculate the sum of each row.
# 5. Calculate the sum of each column.

import numpy as np

# Create 3x3 array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# 1. First row
print("First row:", arr[0])

# 2. Last column
print("Last column:", arr[:, -1])

# 3. Element at row 2, column 2
print("Element:", arr[1, 1])

# 4. Sum of each row
print("Row sum:", np.sum(arr, axis=1))

# 5. Sum of each column
print("Column sum:", np.sum(arr, axis=0))