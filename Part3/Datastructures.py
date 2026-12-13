# Python – Part 3: Data Structures
# Beginner to Intermediate
#  Practical Coding


# Python mein Data Structures ka use data ko store, organize aur efficiently manage karne ke liye hota hai.

# Python ke 4 most important built-in data structures hain:
# 1. List
# 2. Tuple
# 3. Set
# 4. Dictionary

# javaScript se compare karein:

# Python	            JavaScript equivalent
# List	                Array
# Tuple	                No direct built-in equivalent
# Set	                Set
# Dictionary	        Object / Map


# 1. List in Python
# What is List?

# List ek ordered, mutable collection hai jisme hum multiple values store kar sakte hain.

# Hindi mein: List ek container hai jisme multiple data ek saath store kar sakte hain aur baad mein unhe modify bhi kar sakte hain.
# List create karna

# List Create 
fruits = ["Apple", "Banana", "Mango"]

print(fruits)

# List ki important properties
# - Ordered: Elements ka order maintain hota hai.
# - Mutable: Elements modify kar sakte hain.
# - Allows duplicates: Same value multiple times rakh sakte hain.
# - Multiple data types: Different types ek list mein rakh sakte hain.

# List mutable hoti hai, isliye elements update kar sakte hain

# 1.3 Adding Elements in List
# Python mein elements add karne ke 3 important methods hain.

# append() - End mein ek element add karta hai.
fruits = ["Apple", "Banana"]
fruits.append("Mango")
print(fruits)

# insert() - Specific index par element add karne ke liye insert() method use hota hai.
vegetables = ["Carrot", "Potato"]
vegetables.insert(1, "Tomato")
print(vegetables)

# extend() - Ek iterable ke multiple elements add karta hai.
more_fruits = ["Grapes", "Strawberry"]
fruits.extend(more_fruits)
print(fruits)


# Important difference:
# Method	Work
# append()	Adds one object
# insert()	Adds object at specified index
# extend()	Adds elements from iterable


# 1.4 Removing Elements from List
# Python mein elements remove karne ke methods:
# remove() - Value ke basis par element remove karta hai.

numbers = [10, 20, 30, 40]
numbers.remove(20)
print(numbers)

# pop()
# Index ke basis par element remove karta hai aur removed element return karta hai.
numbers1 = [10, 20, 30, 40]
removed = numbers1.pop()
print(removed)
print(numbers)

# del
# Index ya slice ke basis par delete karta hai.

numbers = [10, 20, 30, 40]
del numbers[1]
print(numbers)

# clear()
# Entire list empty karta hai.

numbers = [10, 20, 30]
numbers.clear()
print(numbers)


# 1.5 List Slicing
# Slicing ka use list ke specific portion ko extract karne ke liye hota hai.
# Syntax:

# list[start:end:step]

numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])

# 1.6 Important List Methods
# Method	Purpose
# append()	Add element
# extend()	Add multiple elements
# insert()	Insert at index
# remove()	Remove by value
# pop()	    Remove and return element
# clear()	Empty list
# index()	Find element index
# count()	Count occurrences
# sort()	Sort list
# reverse()	Reverse list
# copy()	Create shallow copy














# 2. Tuple in Python
# What is Tuple?
# Tuple ek ordered aur immutable collection hai.

# Immutable ka matlab: Tuple create hone ke baad uske elements ko directly modify, add ya remove nahi kar sakte.
# Creating Tuple

numbers = (10, 20, 30, 40)
print(numbers)

# Properties:
# - Ordered
# - Immutable
# - Allows duplicates
# - Multiple data types supported