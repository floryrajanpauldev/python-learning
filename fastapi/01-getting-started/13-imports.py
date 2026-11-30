"""
Modules get used all the time throughout programming. 
It helps with creating more files with unique purposes to help with clean maintainable code.
"""

import importlib

calc_homework = importlib.import_module("13_calc_homework")

homework_assignment_grades = {
    'homework_1': 85,
    'homework_2': 100,
    'homework_3': 81

}

calc_homework.calculate_homework(homework_assignment_grades)

#importing random method
import random
types_of_drinks = ["Soda", "Coffee", "Water", "Tea"]
print(random.choice(types_of_drinks))

#prints random number between 1 and 10
print(random.randint(1, 10)) 

# importing math
import math
square_root = math.sqrt(64)
print(square_root)