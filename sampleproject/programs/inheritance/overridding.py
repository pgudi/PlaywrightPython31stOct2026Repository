
class CapitalCity:
    def show_city_name(self, cityname):
        print("The Capital City Name in Super class is "+cityname)

class MetropolitanCity(CapitalCity):
    def __init__(self, ccity):
        super().show_city_name(ccity)

    def show_city_name(self, cityname):
        print("The Metropolitan City Name in Sub class is "+cityname)

obj=MetropolitanCity("Bangalore")
obj.show_city_name("California")
