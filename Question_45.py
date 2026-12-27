# Topic: Functions and Factorial
# Write a Python program to:
# 1. Create a function named factorial().
# 2. Accept a number from the user.
# 3. Calculate factorial using a while loop.
# 4. Return and display the result.

def factorial():
    user_input=int(input("Enter a number:"))
    fact=1
    for i in range(1,user_input+1):
        fact*=i

    print(fact)

factorial()