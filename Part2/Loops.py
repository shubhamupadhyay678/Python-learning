# Loops
# Loop ka use ek hi code ko repeatedly execute karne ke liye hota hai.

# Python mein primarily do loops hain:
# 1. For Loop
# 2. While Loop

# 9.1 For Loop
# Jab hume kisi sequence ke elements par iterate karna hota hai tab for loop use karte hain.

name = ['ajay', 'rahul', 'savita', 'neha']
for n in name:
    print(n)

# in js use for of for array and for in for object

# Range() Function
# range() numbers ki sequence generate karta hai.

for i in range(5):
    print(i)

# range(start, stop, step)

for i in range(1, 11, 2):
    print(i)

# 9.2 While Loop
# Jab tak condition true rahegi tab tak loop execute hoga.

count = 1

while count <= 5:
    print(count)
    count += 1

# Real-life example: Login attempts.

attempt = 1

while attempt <= 3:

    print("Login Attempt:", attempt)

    attempt += 1


# nested loops 

# Real-life usage:
# - Matrix operations
# - Tables
# - Pattern printing
# - 2D arrays

# 9.5 Continue Statement
# Current iteration skip karke next iteration par jaane ke liye continue use hota hai.

for i in range(1, 6):

    if i == 3:
        continue

    print(i)

# 9.6 Pass Statement
# pass ek empty statement hai. Jab abhi code implement nahi karna ho lekin block syntactically complete rakhna ho tab use hota hai.

for i in range(5):

    if i == 3:
        pass

    print(i)

# 10. Important Interview Differences
# Break vs Continue vs Pass

# Statement	Purpose

# break	- Loop terminate karta hai
# continue - Current iteration skip karta hai
# pass	- Koi operation nahi karta


# For Loop vs While Loop

# For Loop	                            While Loop
# Sequence iteration ke liye            useful	Condition-based repetition
# Range, list, tuple etc.	            Condition True hone tak
# Iteration count often known	        Iteration count unknown ho sakta hai