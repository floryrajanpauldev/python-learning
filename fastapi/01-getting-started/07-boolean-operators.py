"""
Boolean is a data type which returns only True or False (notice it's capitalized)

Operators - there are 6 comparision operators that return the value of Boolean
"""

like_coffee = False
like_juice = True

print(like_coffee, like_juice)

favorite_food = "Pizza"
favorite_number = 32
print(type(like_juice))
print(type(like_coffee))
print(type(favorite_food))
print(type(favorite_number))

print("**************   Comparision operators  ******************")
print("Double equal to:", 1 == 2)
print("Not equal to:", 1 != 2)
print("Greater than:", 1>2)
print("Less than:", 1<2)
print("Greater than equal to:", 1>=2)
print("Less than equal to:", 1<=2)

#Logical operators
print("**************   Logical operators  ******************")
print(1 > 3 and 5 < 7) #here output is false so will return false, both need to be true
print(1 > 3 or 5 < 7) #here output is true, either one can be false
print(not(1==1)) # not is giving reverse of value 1==1 (if true, not will return false)
