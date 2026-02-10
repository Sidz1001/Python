#function - perfoms a specific task
#def functionname:
    #block of code
#creating a function
def greet():
    print("Hello, welcome to Python programming!")
#calling a function
greet()
greet()

#function with parameters
def greetings(first_name):
    print("Hello, good morning", first_name)
greetings("joan")
greetings("john")

#function with multiple parameters
def chrome(name, age):
    print(f"Your name is {name} and you are {age} years old")
chrome("Alice", 25)
chrome("Bob", 30)

#function that claculates the area of a rectangle
def areOfRectangle(length, width):
    area = length * width
    print("The area of the rectangle is", area)
areOfRectangle(5, 3)

#area of a circle
def areaOfCircle(r):
    area = 3.14 * r * r
    print("The area of the circle is", area)
areaOfCircle(20)