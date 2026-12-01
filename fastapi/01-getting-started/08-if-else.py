"""
Flow control : if else elif
"""

x = 2  # Change to 1 and check.
if x > 1:
    print("x is greater than 1")
elif x == 1:
    print("x is equal to 1")
else:
    print("x is less than 1")

print("outside of if statement")


print("-------------------------------------")

hour = 13
if hour < 12:
    print("Good morning!!")
elif hour < 20:
    print("Good Afternoon")
else:
    print("Good Night")


print("----------------     Assignment       ---------------------")
"""
Create a variable grade holding an integer between 0-100
code if, elif, else statemenss to pring the letter grade of the number grade varaible
Grades:
A = 90-100
B = 80-89
C = 70-79
D = 60-69
F = 0-59
"""

grade = 70

if grade >= 90:
    print('A grade')
elif grade >= 80:
    print('B grade')
elif grade >= 70:
    print('C grade')
elif grade >= 60:
    print('D grade')
else:
    print('F grade')
