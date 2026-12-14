num = [1,2,3,4,5]
square = []

for n in num:
    square.append(n**2)
    print(square)


# list comprehension
square1 = [n**2 for n in num if n % 2 == 0]
print(square1)

# real world example 
chars = [char for char in "suh"]
print(chars)