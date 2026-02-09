#for loop-used to iterate through a sequence (list, tuple, string) or other iterable objects
#lop through a list
fruits = ["oranges", "pears", "mangoes", "bananas"]

for fruit in fruits:
    print(fruit)
#loop through a string
for x in "hello":
    print(x)

#loop through a range
for z in range(5):
    print(z)
for a in range(3,7):
    print(a)

#break-yterminates a loop
hobbies = ["coding", "cooking", "dancing", "singing"]
for hobby in hobbies:
    if hobby == "dancing":
        break
    print(hobby)