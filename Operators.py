# Operator Type	Operators
# Arithmetic	+ - * / // % **
# Comparison	== != > < >= <=
# Logical	and or not
# Assignment	= += -= *=
# Membership	in, not in
# Identity	is, is not

a = 10
b = 3

print(a + b)   # 13
print(a / b)   # 3.333...
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 1000


# 6. Logical Operators
# Python mein 3 major logical operators hain:
# Python	Meaning
# and	Dono conditions True honi chahiye
# or	Koi ek condition True honi chahiye
# not	Condition ko reverse karta hai

# =========================  and =========================
age = 25
has_id = True

if age >= 18 and has_id:
    print("Entry Allowed")


# ===================== Or =========================
age = 16

if age >= 18 or has_id:
    print("Entry Allowed")

# ======================== Not =========================
is_raining = False
if not is_raining:
    print("You can go outside.")

# Ternary Operator
# Ek line mein if-else likhne ke liye Python mein conditional expression use hota hai.
age = 25
status = "Adult" if age >= 18 else "Not Adult"
print(status)


