#function with return keyword

#function that adds two numbers and returns the result
def addTwoNumbers(num1, num2):
    sum = num1 + num2
    return sum
#calling the function and storing the result in a variable
result = addTwoNumbers(10, 5)
print("The sum of the two numbers is", result)

#function with multiplication
def multiplyTwoNumbers(a, b):
    product = a * b
    return product
result = multiplyTwoNumbers(4, 6)
print("The product of the two numbers is", result)

#a function that determines even or odd number
def evenOrOdd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
number = 7
result = evenOrOdd(number)
print(f"The number {number} is {result}")

#a functions that prints student name and course
def studentInfo(name, course):
    return f"Student Name: {name}, Course: {course}"
info = studentInfo("Alice", "Python")
print(info)

#a function that finds maximum of two numbers
def maxOfTwoNumbers(num1, num2):
    if num1 > num2:
        return num1
    elif num2 > num1:
        return num2
    else:
        return "Both numbers are equal"
result = maxOfTwoNumbers(10, 20)
print("The maximum of the two numbers is", result)