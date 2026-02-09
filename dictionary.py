#dictionary stores data in key value pairs
student = {"name":"John",
           "age": 25,
           "course":"Python"}
print(student)
print(type(student))

#len(dictionary)
print(len(student))

#accessing items in a dictionary
print(student["name"])
print(student["age"])
print(student["course"])

#looping through a dictionary
for key in student:
    print(key, ":", student[key])

#change values in a dictionary
student["city"] = "Nairobi"
print(student["city"])

#printing all keys in a dictionary
print(student.keys())

#items in a dictionary
print(student.items())

#loop through the keys
for key in student.keys():
    print(key)

#loop through the values
for value in student.values():
    print(value)

#loop through all key and values
for x,y in student.items():
    print(x, ":", y)