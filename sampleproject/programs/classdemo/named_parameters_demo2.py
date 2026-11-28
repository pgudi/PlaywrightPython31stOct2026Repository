class Employee:
    def __init__(self, empno=None, ename=None,job=None,sal=None):
        if(empno==None and ename==None and job==None and sal==None):
            print("It is a No-args constructor") 
            print("----------------------")
        elif(ename==None and job==None and sal==None):
            print("Employee Number :",empno)
            print("----------------------")
        elif(job==None and sal==None):
            print("Employee Number :",empno)
            print("Employee Name :",ename)
            print("----------------------")
        elif(sal==None):
            print("Employee Number :",empno)
            print("Employee Name :",ename)
            print("Employee Job Name :",job)
            print("----------------------")
        else:
            print("Employee Number :",empno)
            print("Employee Name :",ename)
            print("Employee Job name :",job)
            print("Employee Salary :",sal)
            print("----------------------")


obj=Employee()
obj1=Employee(101)
obj2=Employee(102,"Santosh")
obj3=Employee(103,"Srinivasa","Analyst")
obj3=Employee(104,"Sahana","Asst. Professor",35000)