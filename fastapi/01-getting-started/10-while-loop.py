"""
While loop
# continue statement - will skip the rest of the loop but start where it should be next
# break will stop the loop
"""

i=0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)
    if(i==4):
        break
else:
    print("while is now larger than or equal to 5")


print("--------------   Assignment -------------------")
"""
Given: my_list = ["Monday", "Tuesday", "Wednesday", "Thrusday", "Friday"]
Create a while loop that prints all the elements of the my_list variable 3 times
when printing the lement, use a for loop to print the elements
How ever, if the element of the for loop is equal to Monday continue without printing
"""
    

my_list = ["Monday", "Tuesday", "Wednesday", "Thrusday", "Friday"]

i = 1

while i<=3:
    for day in my_list:
        if day == "Monday":
            print("--------")
            continue
        print(day , i)
    i += 1
else:
    print("We have printed everything 3 times")