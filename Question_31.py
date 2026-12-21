# Question: Create a NumPy array containing numbers from 1 to 20.

# Perform the following operations:
# 1. Print the array.
# 2. Print the shape of the array.
# 3. Print the dimension of the array.
# 4. Print the data type.
# 5. Calculate the sum and mean of all elements.
# Expected output (format may vary):

# [ 1  2  3 ... 20]
# Shape: (20,)
# Dimension: 1
# Data type: int64
# Sum: 210
# Mean: 10.5

import numpy as np

# Create an array from 1 to 20
arr = np.arange(1, 21)

# Print array
print("Array:", arr)

# Shape
print("Shape:", arr.shape)

# Dimension
print("Dimension:", arr.ndim)

# Data type
print("Data type:", arr.dtype)

# Sum
print("Sum:", np.sum(arr))

# Mean
print("Mean:", np.mean(arr))