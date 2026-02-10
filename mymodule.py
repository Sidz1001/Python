#a function that adds two numbers
def twonums(a,b):
    return a+b
num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
result = twonums(num1,num2)
print("The sum of the two numbers is:", result)

def displayInfo(name, country):
    return (f"my name is: {name}, and am from: {country}")
