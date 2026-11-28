
class Product:
    def __init__(self, prodname):
        self.productname=prodname
        print("Product Name in Super Class :",self.productname)


class Purchase(Product):
    def __init__(self, prodname1, prodname2):
        super().__init__(prodname1)
        self.productname=prodname2
        print("Purchased Product Name in Sub class :",self.productname)


obj=Purchase("Dell Desktop","Lenovo Laptops")
