class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The sqaure of is {self.n*self.n}")
    def cube(self):
        print(f"The cube of is {self.n*self.n*self.n}")
    def square_root(self):
        print(f"The sqaure root of is {self.n**0.5}")

a = Calculator(4)
a.square()
a.cube()
a.square_root()