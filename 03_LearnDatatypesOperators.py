# name = "Kaira Mohanty"
# print (name)

# these below are all mutable ...Even though the Id are constant the 
# values are changing  
name = "Mishty"
print (f"id: {id(name)}")  
name = "Mishty"
print (f"id: {id(name)}") 
name = "Mishty"
print (f"id: {id(name)}") 
print (f"id : {type(name)}")

fruits = ["apple", "banana", "cherry"]
print(f"id: {id(fruits)}")    # id: 140234000001

fruits.append("date")          # Modifies the SAME object!
print(f"id: {id(fruits)}")  
print (fruits)  # id: 140234000001 ← SAME address!

fruits[0] = "avocado"          # Modifies in-place!
print(f"id: {id(fruits)}") 
print (f"id: {type(fruits)}")   # id: 140234000001 ← STILL same!

print (dir(name))
 
print(5 > 3)