name = 'shubham'
print(name)  # shubham

st1 = 'i love python'
st2 = "i love python"
st3 = '''i love python'''
st4 = """i love \npython"""
print(st1)  # i love python
print(st2)  # i love python
print(st3)  # i love python
print(st4)  # i love python


# string length 
print(len(st1))  # 13
print(len(st2))  # 13
print(len(st3))  # 13
print(len(st4))  # 13

# string indexing
print(st1[0])  # i
print(st2[3])  # i
print(st3[5])  # i
print(st4[7])  # i


# string slicing
print(st1[0:4])  # i lo
print(st2[3:7])  # love
print(st3[5:11])  # python
print(st4[7:13])  # python

# string methods
print(st1.upper())  # I LOVE PYTHON
print(st1.lower())  # i love python


# string concatenation
st5 = st1 + ' ' + st2
print(st5)  # i love python i love python

# string formatting
name = 'shubham'
age = 25
print(f"Hello, my name is {name} and I am {age} years old.")

# find and replace
st6 = 'I love python'
print(st6.find('python'))  # 7
print(st6.replace('python', 'Java'))  # I love Java
