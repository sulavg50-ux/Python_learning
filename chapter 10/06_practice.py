class Calculator:
    def __init__(self, n):
        self.n = n

    def sqroot(self):
        print("The square root is", self.n ** 0.5)

    def cuberoot(self):
        print("The cube root is", self.n ** (1/3))


name = Calculator(24)
name.sqroot()
name.cuberoot()
