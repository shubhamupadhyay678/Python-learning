
# methods overloading 

class calulator:
    def add(self, *args): # ek methods multiple working 
        return sum(args)

obj = calulator()
print(obj.add(3,5,6))
print(obj.add(3,5,6, 49))

# keword variable length argusmnets 

class person:
    def user(self, **kwargs):
        for key, value in kwargs.items():
            print(key, ":", value)

p = person()
p.user( name = 'shubham', city = 'mumbai', age = 45)


# conditions -- circle area managemnet 
class Shape:
    def area(self, *args):
        if len(args) == 1:
            radius = args[0]
            return 3.14 * radius * radius
        elif len(args) == 2:
            length, width = args
            return length * width
        else:
            return "invalid args "

s = Shape
print(s.area(5))
print(s.area(5,10))

# second example 
class student:
    def display(self, name, age = None):
        if age is None:
            print("name", name)
        else:
            print("name", name)
            print("age", age)

obj = student()
print(obj.display("shubham"))
print(obj.display("shubham", 39))



# type checking 
# single dispatch fun tools 
from functools import singledispatch

@singledispatch
def dispay1(value):
    print("unknown types")

@dispay1.register
def _(value: int):
    print("integer:", value)

dispay1(101)