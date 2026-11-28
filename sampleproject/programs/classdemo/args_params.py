class Employee:
    def __init__(self,*args):
        if(len(args)==0):
            print("It is No-args Constructor!!!")
            print("----------")
        elif(len(args)==1):
            print("Employee Number ",args[0])
            print("----------")
        elif(len(args)==2):
            print("Employee Number ",args[0])
            print("Employee Name ",args[1])
            print("----------")
        elif(len(args)==3):
            print("Employee Number ",args[0])
            print("Employee Name ",args[1])
            print("Employee Job Name ",args[2])
            print("----------")
        else:
            print("Employee Number ",args[0])
            print("Employee Name ",args[1])
            print("Employee Job Name ",args[2])
            print("Employee Salary ",args[3])
            print("----------")



obj=Employee()
obj1=Employee(101)
obj2=Employee(102,"Santosh")
obj3=Employee(103,"Srinivasa","Analyst")
obj3=Employee(104,"Sahana","Asst. Professor",35000)