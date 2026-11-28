class Maths1:
    def addition(self, x,y):
        result=(x + y)
        print("Addition Result :",result)

class Maths2(Maths1):
    def substraction(self, a, b):
        result=(a - b)
        print("Substrction Result :",result)

class Maths3(Maths1):
    def division(self, x,y):
        result=(x / y)
        print("Division Result :",result)

# object for Maths3
obj1=Maths3()
obj1.division(45,5)
obj1.addition(120,50)

# object for Maths2
obj2=Maths2()
obj2.substraction(55,15)
obj2.addition(55,155)
