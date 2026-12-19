# Write a Python program to find the second-largest number without using sort().
numbers = [10, 25, 5, 40, 30]

largest = second = float('-inf')

for num in numbers:
    if num > largest:
        second = largest
        largest = num

    elif num > second and num != largest:
        second = num

print("Second largest:", second)