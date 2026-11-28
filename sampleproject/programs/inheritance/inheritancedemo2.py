class Maths1:
    def addition(self, x,y):
        result=(x + y)
        print("Addition Result :",result)

class Maths2(Maths1):
    def substraction(self, a, b):
        result=(a - b)
        print("Substrction Result :",result)

class Maths3(Maths2):
    def division(self, x,y):
        result=(x % y)
        print("Division Result :",result)
        
obj=Maths3()
obj.division(25,5)
obj.substraction(59,29)
obj.addition(50,40)