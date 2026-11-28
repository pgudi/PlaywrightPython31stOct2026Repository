
class Employee:
    def __init__(self, empno=None, ename=None,job=None,sal=None):
        self.empno=empno
        self.ename=ename
        self.job=job
        self.sal=sal

        print("Employee Number :",self.empno)
        print("Employee Name :",self.ename)
        print("Employee Job name :",self.job)
        print("Employee Salary :",self.sal)
        print("----------------------")


obj=Employee()
obj1=Employee(101)
obj2=Employee(102,"Santosh")
obj3=Employee(103,"Srinivasa","Analyst")
obj3=Employee(104,"Sahana","Asst. Professor",35000)