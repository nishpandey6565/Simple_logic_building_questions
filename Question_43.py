# Write a Python program to:
# 1. Accept a number from the user.
# 2. Check whether the number is prime or not.
# 3. Display an appropriate message.

num=int(input("Enter a number:"))
if num<=1:
    print("Not a prime number")
else:
    for i in range(2,num+1):
        if num % i == 0:
            print("Not a prime number")
            break
        else:
            print("A prime number")