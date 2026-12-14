# function - a block of code that performs a specific task and can be called multiple times throughout the program.

def greet(name):
    print(f"Hello, {name}!")

greet("Alice")  # Hello, Alice!
greet("Bob")    # Hello, Bob!

# Functions can take parameters (inputs) and return values (outputs).
def add(a, b):
    print(f"addng {a + b}")

add(7, 8)

def multiply(a = 1, b= 3):
    return a * b

multiply()