#list-a collection of items stored in a single variable
#list are ordered, changeable, and allow duplicate values.

students = ["John", "Mary", "Lewis", "Anna"]
print(students)
print(type(students))

mynum = [1, 2, 3, 4, 5]
print(mynum)
print(type(mynum))

#list constructor
mycourses = list(("HTML", "CSS", "PYTHON"))
print(mycourses)
print(type(mycourses))

#accessing list items
print(students[1]) #indexing starts at 0
print(mycourses[2])
print(mycourses[-1]) #negative indexing starts at -1 from the end of the list

#list methods len(), insert(), remove()
#len
print(len(students))
print(len(mycourses))

#adding items to a list using insert() method
students.insert(2, "David") #inserts "David" at index 2
print(students)

#removes()-removes an item
mycourses.remove("HTML") #removes "HTML" from the list
print(mycourses)

#insert()-adds item at given index
mycourses.insert(1, "JavaScript") #inserts "JavaScript" at index 1
print(mycourses)

#pop(),sort()
mycourses.pop(-1)
print(mycourses)

mycourses.sort() #sorts the list in ascending order
print(mycourses)

#loop
for a in students:
    print(a)
for x in mycourses:
    print(x)

#tuples-stare multiple items in one variable, ordered, unchangeable, and allow duplicate values
cities = ("Nairobi", "Mombasa", "Kisumu", "Nakuru")
print(cities)
print(type(cities))

#access the itmes using index
print(cities[0])

#len()
print(len(cities))

#loop
for city in cities:
    print(city)