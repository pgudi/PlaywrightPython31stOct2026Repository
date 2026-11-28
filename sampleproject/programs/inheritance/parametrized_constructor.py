
class Employee:
    def __init__(self, empid,ename,job,sal):
        self.empid=empid
        self.ename=ename
        self.job=job
        self.sal=sal

    def showEmployeeDetails(self):
        print("Employee Id :",self.empid)
        print("Employee Name :",self.ename)
        print("Employee Job :",self.job)
        print("Employee Salary :",self.sal)


class Department(Employee):
    def __init__(self, empid, ename, job, sal, deptno,dname,loc):
        super().__init__(empid, ename, job, sal)
        self.deptno=deptno
        self.dname=dname
        self.loc=loc

    def displayDepartmentDetails(self):
        print("Department Number:",self.deptno)
        print("Department Name:",self.dname)
        print("Department Location:",self.loc)

obj=Department(1001,"Santosh","Analyst",35000,20,"Research","California")
obj.displayDepartmentDetails()
obj.showEmployeeDetails()