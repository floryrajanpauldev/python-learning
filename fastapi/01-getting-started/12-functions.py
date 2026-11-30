"""
Functions
"""

# print is a function like other prebuilt functions - quit, 

#define a function
def my_function():
    print("Inside my function")

#call the function
my_function()

# single parameter
def print_my_name(name): 
    print(f"Hello {name}")
print_my_name("Eric")

#multiple parameter
def print_my_name2(first_name, last_name):
    print(f"Hello {first_name} {last_name}!")

print_my_name2("Steve", "Jobs")


def print_numbers(higest_number, lowest_number):
    print(higest_number)
    print(lowest_number)

print_numbers(lowest_number=2, higest_number=8)#here the order will not matter as we are passing with parameter name


def multiply_numbers(num1, num2):
    return num1 * num2

solution = multiply_numbers(10, 6) # because this function returns values
print(solution)

#print list
def print_list(list_of_numbers):
    for x in list_of_numbers:
        print(x)

numbers_list = [1,2,3,4,5]
print_list(numbers_list)

#functions calling another functions
def buy_item(cost_of_item):
    return cost_of_item + add_tax_to_item(cost_of_item)

def add_tax_to_item(cost_of_item):
    current_taxt_rate = .03
    return cost_of_item * current_taxt_rate

final_cost = buy_item(50)
print(f"Final Cost is ${final_cost}")


"""
Create a function that takes in 3 parameters (firstname, lastname, age) 
and return a dictionay based on those values
"""

def full_name(firstname, lastname, age):
    name_dict = {
        "firstname" : firstname,
        "lastname": lastname,
        "age": age
    }
    return name_dict

get_name = full_name(firstname="John", lastname="Smith", age="50")
print(get_name)