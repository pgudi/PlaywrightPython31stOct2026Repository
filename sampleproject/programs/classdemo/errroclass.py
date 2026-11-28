

class Library:
    def __init__(self):
        print("No-Args constructor")

    def __init__(self, name,age):
        print("Student Name :",name)
        print("Student Age :",age)

obj1=Library()
obj2=Library("Santosh",22)