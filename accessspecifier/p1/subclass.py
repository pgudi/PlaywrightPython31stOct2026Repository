from p1.protection import Protection

class Subclass(Protection):
    def __init__(self):
        super().__init__()
        #print("__private_p :",self.__private_p)
        print("_protected_q :",self._protected_q)
        print("public_c :",self.public_c)
        print("----------")