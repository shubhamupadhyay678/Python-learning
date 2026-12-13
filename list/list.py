fruits = ["apple", "banana", "orange"]
print(fruits)  # ['apple', 'banana', 'orange']

# list is a collection of items in a particular order. It is mutable, meaning you can change its content without changing its identity. Lists are defined by having values between square brackets [ ].
print(type(fruits))  # <class 'list'>

# Accessing elements in a list
print(fruits[0])  # apple
print(fruits[1])  # banana
print(fruits[2])  # orange

# Adding elements to a list
fruits.append("grape")  # adds 'grape' to the end of the

# find length of the list
print(len(fruits))  # 4

# Removing elements from a list
fruits.remove("banana")  # removes 'banana' from the list

# change an element in a list
fruits[1] = "kiwi"  # changes 'orange' to 'kiwi'

# list is easlly chnage but not in string and tuple. List is mutable but string and tuple are immutable.

# slicing a list
print(fruits[1:3])  # ['kiwi', 'grape']
print(fruits[:2])  # ['apple', 'kiwi']
print(fruits[2:])  # ['grape']

# useful list methods
fruits.sort()  # sorts the list in ascending order
print(fruits)  # ['apple', 'kiwi', 'grape'] 

numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
numbers.sort()  # sorts the list in ascending order
print(numbers)  # [1, 1, 2, 3, 4, 5, 5, 6, 9]

# pop() method removes the last item in the list and returns it
last_fruit = fruits.pop()  # removes 'grape' from the list
print(last_fruit)  # grape

# reverse() method reverses the order of the list
fruits.reverse()  # reverses the order of the list
print(fruits)  # ['kiwi', 'apple']

# decending order
numbers.sort(reverse=True)  # sorts the list in descending order
print(numbers)  # [9, 6, 5, 5, 4, 3, 2, 1, 1]

