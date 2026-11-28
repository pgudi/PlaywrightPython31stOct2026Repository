class Maths:
    @staticmethod
    def addition(x,y):
        result=(x + y)
        print("Addition Result :",result)

    @staticmethod
    def multiplication(a, b):
        result=(a * b)
        print("Multiplication Result :",result)

obj=Maths()
obj.addition(30,40)
obj.multiplication(14,10)
print("---------")
Maths.addition(50,30)
Maths.multiplication(17,10)