class AA:
    def __init__(self):
        print("It is a AA class No-Args Constructor!!")

class BB(AA):
    def __init__(self):
        super().__init__()
        print("It is a BB class No-Args Constructor!!")

class CC(BB):
   def __init__(self):
        super().__init__()
        print("It is a CC class No-Args Constructor!!") 

obj=CC()
