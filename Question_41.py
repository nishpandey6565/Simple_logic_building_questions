# Write a Python program using list comprehension to:
# 1. Accept 10 numbers from the user.
# 2. Store all numbers in a list.
# 3. Create a new list containing only even numbers.
# 4. Display the original list and the even numbers list.

numbers=[]
even_numbers=[]

for i in range(10):
    num=int(input("Enter a number:"))
    numbers.append(num)

for i in numbers:
    if i%2==0:
        even_numbers.append(i)

print("Input:",numbers)
print("Even Numbers:",even_numbers)
