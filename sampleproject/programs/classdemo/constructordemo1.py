class Factorial:
    def __init__(self, num):
        self.fact=1
        for i in range(1,num+1):
            self.fact*=i
        print("The factorial of ",num," is ",self.fact)


o1=Factorial(4)
o1=Factorial(5)
o1=Factorial(6)