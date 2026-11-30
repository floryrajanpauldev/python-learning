"""
Based on the dictionary, 

vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

 Create a for loop to print all keys and values. 
 Create a new variable vehicle2, which is a copy of my vehicle. 
 Add a new key, number of tires, to the vehicle2 variable. That is equal to 4. 
 Delete the mileage key and value from vehicle2. 
 Print just the keys from vehicle.
"""

vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

# Create a for loop to print all keys and values. 
for key, value in vehicle.items():
    print(key,value)

#Create a new variable vehicle2, which is a copy of my vehicle.
vehicle2 = vehicle.copy()

#Add a new key, number of tires, to the vehicle2 variable. That is equal to 4. 
vehicle2['number_of_tires'] = 4
#vehicle2.pop("mileage")
del vehicle2["mileage"]
print("Vehicle1:", vehicle)

for key in vehicle2:
    print(key)
