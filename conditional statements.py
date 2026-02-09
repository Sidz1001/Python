#conditional statements
"""
if statement --specifies a block of code to be executed if a condition is true
if condition:
    #block of code to be executed if the condition is true
"""
m = 20
if m < 20:
    print(f"{m} is less than 20")

#if...else 
user_age = int(input("Enter your age"))
if user_age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

#a program that asks user to enter a number and checks if the number is even or odd
num = int(input("Enter a number"))
if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")