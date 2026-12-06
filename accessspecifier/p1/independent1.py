from p1.protection import Protection

class Independent:
    def __init__(self):
        obj=Protection()
        #print("__private_p :",obj.__private_p)
        print("_protected_q :",obj._protected_q)
        print("public_c :",obj.public_c)
        print("----------")