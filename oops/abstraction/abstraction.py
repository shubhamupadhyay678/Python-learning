class vehical:
    def __init__(self):
        self.engine = False

    def start_engine(self):
        self.engine = True

    print("engine start")

car1 = vehical()
car1.start_engine()


from abc import ABC, abstractmethod

class parent(ABC):
    def __init__(self, name):
        self.name = name 

    @abstractmethod
    def hello(self):
        pass

class child(parent):
    def hello(self):
        print("hello", self.name)

class secondchild(parent):
    def hello(self):
        print("hello", self.name)

c = child("shubham")
c.hello()

b = secondchild("shiva")
b.hello()

