class Maths1:
    def addition(self, x,y):
        result=(x + y)
        print("Addition Result :",result)

class Maths2:
    def substraction(self, a, b):
        result=(a - b)
        print("Substrction Result :",result)

class Maths3(Maths1,Maths2):
    def division(self, x,y):
        result=(x % y)
        print("Division Result :",result)

obj=Maths3()
obj.division(120,80)
obj.substraction(140,90)
obj.addition(120,50)