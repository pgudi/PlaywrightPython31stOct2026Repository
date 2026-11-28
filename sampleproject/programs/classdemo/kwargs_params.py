class Employee:
    def __init__(self, **kwargs):
        if(kwargs.get("empno")==None and kwargs.get("ename")==None and kwargs.get("job")==None and kwargs.get("sal")==None):
            print("It is a No-Args Constructor!!!")
            print("-------")
        elif(kwargs.get("ename")==None and kwargs.get("job")==None and kwargs.get("sal")==None):
            print("Employee Number :",kwargs.get("empno"))
            print("-------")
        elif( kwargs.get("job")==None and kwargs.get("sal")==None):
            print("Employee Number :",kwargs.get("empno"))
            print("Employee Name :",kwargs.get("ename"))
            print("-------")
        elif(kwargs.get("sal")==None):
            print("Employee Number :",kwargs.get("empno"))
            print("Employee Name :",kwargs.get("ename"))
            print("Employee Job Name :",kwargs.get("job"))
            print("-------")
        else:
            print("Employee Number :",kwargs.get("empno"))
            print("Employee Name :",kwargs.get("ename"))
            print("Employee Job Name :",kwargs.get("job"))
            print("Employee Job Salary :",kwargs.get("sal"))
            print("-------")


obj=Employee()
obj1=Employee(empno=101)
obj2=Employee(empno=102,ename="Santosh")
obj3=Employee(empno=103,ename="Srinivasa",job="Analyst")
obj3=Employee(empno=104,ename="Sahana",job="Asst. Professor",sal=35000)