class iteratorGen:
    def __init__(self, max):
        self.max = max
        self.current = 1
    def __iter__(self):
        return self
    def __next__(self): #ek ek value retun karta h
        pass

    for i in iteratorGen(5):
        print(i)