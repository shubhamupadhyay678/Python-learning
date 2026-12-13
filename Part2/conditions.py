# constions 
# 1. Conditional Statements kya hote hain?
# Hindi: Conditional statements ka use tab karte hain jab hume kisi condition ke basis par decision lena hota hai.

# Real-life example:
# - Agar age 18 ya usse zyada hai → Eligible.
# - Agar age 18 se kam hai → Not Eligible.

age = 25 
if age > 56:
    print("its correct age")

else:
    print("wrong age")

# real life example 

username = "admin"
password = "12345"

if username == "admin" and password == "12345":
    print("Login Successful")
else:
    print("Invalid Credentials")


# If-Elif-Else Statement 
age = 25
if age < 18:
    print("You are not eligible to vote.")
elif age >= 18 and age < 65:
    print("You are eligible to vote.")
else:
    print("You are eligible to vote and also eligible for senior citizen benefits.")

# Real-life example: Employee performance rating, loan eligibility, product discounts etc.

# 5. Nested If Statement 
balance = 1000
if balance > 0:
    print("You have a positive balance.")
    if balance >= 500:
        print("You have enough balance to make a purchase.")
    else:
        print("You do not have enough balance to make a purchase.")


# elif ladder
marks = 40
if marks > 30:
    print("Grade: A")
 elif marks >= 80:
    print("Grade: B")
    

