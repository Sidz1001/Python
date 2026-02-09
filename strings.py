first_name = "Jane"
last_name = "Doe"

#+-concatenation
full_name = first_name + " " + last_name
print(full_name)

my_course = "full stack development"
#string methods 
print(my_course.upper())
print(my_course.lower())
print(my_course.capitalize())
print(my_course.title())
print(my_course.center(50))
print(my_course.replace("full stack", "python"))

#substring/slicing
my_fav = "python"
print(my_fav) 
print(my_fav[0:3])
print(my_fav[2:])
print(my_fav[:4]) 
print(my_fav[::2]) #step count of 2
text = "fullstack"

#len()
word = "we gon be eating good noodles everyday"
print(len(word))
#full
print(text[0:4])
#stack
print(text[4:9])
#fullstack
print(text[0:9])
#fstring

name = "Sidz"
fav_hobbie = "gaming"
print(f"My name is {name} and I like {fav_hobbie}")

#escape characters \n newline
print("hello \n this goes to new line")

#\t-tab
print("name: \t course:")

#\
print("She said \"hi\"")

print("\"Don't just play on your phone, program it. -Barack Obama\"")

print("She said \"i love python programming\"")