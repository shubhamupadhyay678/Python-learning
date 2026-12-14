# lambda - anaminus function - without any name write a big function 

add = lambda x,y: x+y
print(add(10,20))

# normal function 
def add1(a, b):
    return a+b
print(add1(4,6))

# map - more in use lambda 
nums = [12,34,5,6,8]
squre_data = list(map(lambda x: x**2, nums)) # return function and iteration
print(squre_data)


# filter - shorting , searching 

nums1 = [1,2,4,6,7,8,9]
evens = list(filter(lambda x: x % 2 == 0, nums1))
print(evens)

# reduce - more use in python - repllty and single value me wrap karta h 

# from kaha se kaha import kar rhe ho 
nums3 = [1,2,4,5,6,7]
product1 = reduce

# loop 
nums2 = [1,2,3,5,6]
product = 1
for num in nums2:
    product = product * 2
    print(product)



