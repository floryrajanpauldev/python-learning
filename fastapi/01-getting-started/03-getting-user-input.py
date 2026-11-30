"""
Getting user input
"""

first_name = input("Enter your first name:").capitalize()
print(first_name)

days = input("How many days before your birthday? ")
print(f"{first_name}, has {days} days before birthday")

#Ask user for thier bithday and display in weeks

new_days = int(input("How manu days until your birtday? "))
print(type(new_days)) # is a string, so we need to convert the string to int using int()
print(round(new_days/7, 2), "weeks")