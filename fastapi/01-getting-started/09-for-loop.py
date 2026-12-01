"""
For loop
"""

#For loop

my_list = [1,2,3,4,5]
for x in my_list:
    print(x)

sum = 0
for x in my_list:
    sum +=x
print("Sum is: ", sum)

for i in range(10):
    print(i)


my_list = ["Monday", "Tuesday", "Wednesday", "Friday"]
for day in my_list:
    print(f"Happy {day}!")