
class Customer:
    def __init__(self, custid, custname,email):
        print("Customer Id :",custid)
        print("Customer Name :",custname)
        print("Customer EMail :",email)
        print("--------------")


obj=Customer(1001,"Dell Laptops", "support@dell.com")
obj2=Customer(1002,"HP Desktops", "support@hp.com")