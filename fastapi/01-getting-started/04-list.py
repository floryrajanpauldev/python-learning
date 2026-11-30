"""
Lists are a collection of data 
"""

my_list = [80, 96, 84, 100, 3] #numbers
print(my_list)

people_list = ["Eric", "John", "Smith"] #strings
print(people_list)

# index is a location in the list and it always starts with 0
print(my_list[0], my_list[1])
print(people_list[0], people_list[-1]) # -1 gives last item in the list

#len()
print(len(people_list))

#slicing - present specific elements of the list
print(people_list[0:2]) #starts as 0th index and ends at 2nd index, but does not include 2, stops before 2
print(my_list[2:4])

#add items to the list using value
my_list.append(200)
print(my_list)

people_list.append("Johnny")
print(people_list)

# add item to the list at the given index and using value
my_list.insert(2, 350)

# remove item from a list using value
my_list.remove(80)
print(my_list)

# remove item from a list using index
my_list.pop(1) #removes item at 1st index - 350 will get removed
print(my_list)

#sort numberic values from least to greatest
my_list.sort()
print(my_list)

"""
Create a list of 5 animals called zoo
delete the animal at the 3rd index
append a new animal at the end of the list
delete the animal at the begining of the list
print all the animals
print only the first 3 animals
"""

zoo = ["Tiger", "Lion", "Panda", "Bear", "Elephant"]
zoo.pop(3)
zoo.append("Giraffe")
zoo.pop(0)
print(zoo)
for x in zoo:
    print(x)
print(zoo[0:3])