class Users:
    def __init__(self):
        self.__username=None
        self.__emalid=None

    def set_username(self,username):
        self.__username=username

    def set_emailid(self, emailid):
        self.__emalid=emailid

    def get_username(self):
        return self.__username

    def get_emailid(self):
        return self.__emalid

obj=Users()
obj.set_username("Santosh")
obj.set_emailid("santosh@sg.com")
print(obj.get_username())
print(obj.get_emailid())
