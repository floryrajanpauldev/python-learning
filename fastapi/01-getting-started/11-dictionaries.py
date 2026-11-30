"""
Dictionaries
"""
user_dictionary = {
    "username": "codingwithjohn",
    "name": "Eric",
    "age": 32
}

print(user_dictionary) # print all values from dictionary

print(user_dictionary.get("username")) # print single value from dictionary

# add new value to dictionary
user_dictionary["married"] = True
print(user_dictionary)

#loop through the dict
for x in user_dictionary:
    print(x)

#loop through the dict and print key and value
for x, y in user_dictionary.items():
    print(x, y)

""" copy dict - this will delete name from user_dictionary as well to fix this we use .copy()
user_dictionary2 = user_dictionary
user_dictionary2.pop("name")
print(user_dictionary) """

user_dictionary2 = user_dictionary.copy()
user_dictionary2.pop("name")
print("User dict original:", user_dictionary)
print("User dict 2:", user_dictionary2)


#len of the dict
print(len(user_dictionary)) #4

# pop the age
user_dictionary.pop("age")
print(user_dictionary)

#clear dict
user_dictionary.clear()
print(user_dictionary)

#delete the entire dict
del user_dictionary
print(user_dictionary) # we get error while printing because we have deleted user_dictionary
