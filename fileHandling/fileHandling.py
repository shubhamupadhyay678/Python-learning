# text and binary file handeling 
# handel means - read, write , open, 
# read - nput output operations
# 
# modes - r = read and t= text, w= write 
#  

# f = open("text.txt", "r")
# data = f.read() # sepecific corrector ypu can also read 
# print(data)

# # close is impoertant 
# f.close()

# ek sath readline and read nahi kar sakte 

# modes - read is default 
# append modes - write from last line 
# x - 
# + - read and write mode both 
# a = write kar sakte h 
# w+ 

f1 = open("text.txt", "r+")
f1.write("fgfg")
print(f1)
f1.close()

with open("ab", "") as f1:
    data = f1.read()
    print(data)

# with auto close the file 
