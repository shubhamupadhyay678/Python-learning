# dictionary - mutable and unordered collection of key-value pairs. Dictionaries are defined by having values between curly braces { }.
student = {"name": "Alice", "age": 20, "grade": "A"}

# key value pair and mutable and does not able duplicate key. 
# If you try to add a duplicate key, the value will be updated.

# Accessing values in a dictionary
print(student["name"])  # Alice
print(student["age"])   # 20
print(student["grade"]) # A

# Adding or modifying key-value pairs in a dictionary
student["email"] = "alice@example.com"  # adds a new key-value pair
student["age"] = 21  # modifies the value of an existing key

# Removing key-value pairs from a dictionary
del student["grade"]  # removes the "grade" key and its value

# Checking if a key exists in a dictionary
if "name" in student:
    print("Name is in the dictionary")

# Iterating over keys and values in a dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary methods
print(student.get("name"))  # Alice (returns None if key doesn't exist)
print(student.keys())       # dict_keys(['name', 'age', 'email'])
print(student.values())     # dict_values(['Alice', 21, 'alice@example.com'])
print(student.items())      # dict_items([('name', 'Alice'), ('age', 21), ('email', 'alice@example.com')])

# get() method returns the value for the specified key if the key is in the dictionary, otherwise it returns None (or a default value if provided).

print(student.get("grade", "Not Found"))  # Not Found (since "grade" key was removed)
# update() method updates the dictionary with the key-value pairs from another dictionary or an iterable of key-value pairs.
student.update({"grade": "B", "age": 22})  # updates the dictionary


