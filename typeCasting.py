# Ek data type ko doosre data type mein convert karna type casting kehlata hai.

age = "27"

age = int(age)

print(age)
print(type(age))

# Note: Har conversion valid nahi hota. For example, int("hello") error dega.

name = "shubham"
name = int(name) # ye error dega, kyunki "shubham" ko int mein convert nahi kiya ja sakta.

print(name)