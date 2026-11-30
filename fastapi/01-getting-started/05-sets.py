"""
Sets are similar to lists but are unordered and cannot contain duplicates
Sets use curly brackets
"""

my_set = {1,2,3,4,5,1,2}
print(my_set) # no duplicates will be printed
print(len(my_set)) # len also considers only unique values

for x in my_set:
    print(f"Sets : {x}")

#because set is unordered in the memory, we cannot fetch value using index
#print(my_set[0]) # TypeError: 'set' object is not subscriptable - error on running this

# To remove from the set we need to use discard() and pass the value that needs to be removed
my_set.discard(3)
print(my_set)

# use clear() - to remove all elements in the set
my_set.clear()
print(my_set)

# we can add values to a set using add()
my_set.add(6)
print(my_set)

# use update to add more values to the set
my_set.update([7,8])
print(my_set)