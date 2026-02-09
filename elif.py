#elif-to test for multiple conditions
"""
if..elige..else
if condition1:
    block of code to be executed if condition1 is true
elif condition2:
    block of code to be executed if condition2 is true
else:
    block of code to be executed if both condition1 and condition2 are false
"""

#A program that asks user for marks and prints the grade
#80-100 A
#60-79 B
#40-59 C
#0-39 F

marks = int(input("Enter your marks broski: "))
if marks >= 80 and marks <= 100:
    print("You got an A. Bro reads books😂😂😂")
elif marks >= 60 and marks < 80:
    print("You got a B. Dork")
elif marks >= 40 and marks < 60:
    print("You got a C. This nigga average😂😂😂😂😂😂")
elif marks >= 0 and marks < 40:
    print("You got an F😂. Read brookski, read")
else:
    print("Invalid marks entered")

#a program that asks user for age and prints if they are a minor, adult or senior citizen
#18-25 = young adult
#26-40 = adult
#41-60 = mature adult
#61> =elderly
#<18 = bebe

age = int(input("Enter your age: "))
if age >= 18 and age <= 25:
    print("You are a young adult")
elif age >= 26 and age <= 40:
    print("You are an adult")
elif age >= 41 and age <= 60:
    print("You are a mature adult")
elif age >= 61:
    print("You are an elderly person")
elif age < 18:
    print("You are a bebe")
else:
    print("Invalid age entered")

#a program that asks user for number and checks if it's positive, negative or zero
number = float(input("Enter a number: "))
if number > 0:
    print("The number is positive")
elif number < 0:
    print("The number is negative")
elif number == 0:
    print("The number is zero")
else:
    print("Invalid input entered")