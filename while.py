"""
while loop-executes a block of code as long as a specified condition is true

while condition:
    block of code
"""
num = 1
while num <= 5:
    print("The number is", num)
    num+=1 #incrementing the number by 1

x = 10
while x <= 20:
    print(x)
    if x == 15:
        break #terminates the loop when x is equal to 15
    x+=1
x = 1
while x <= 6:
    print("Hello World")
    if x ==  5:
        break
    x+=1