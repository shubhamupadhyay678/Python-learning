# tuple - immutable and ordered collection of items. Tuples are defined by having values between parentheses ( ). 
# Tuples are immutable, meaning you cannot change its content without changing its identity.

fruits = ("apple", "banana", "orange")  
# latitude and longitude of a location
location = (40.7128, -74.0060)

# round brackets are optional when defining a tuple, but they are recommended for clarity.
fruits = "apple", "banana", "orange"  # This is also a valid tuple definition

# Accessing elements in a tuple
print(fruits[0])  # apple

# slicing a tuple
print(fruits[1:3])  # ('banana', 'orange')

# tuples methods 
# count() method returns the number of times a specified value appears in the tuple
print(fruits.count("banana"))  # 1

# 