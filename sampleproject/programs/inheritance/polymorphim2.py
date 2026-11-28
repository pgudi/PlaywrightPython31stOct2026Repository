class GeometricFigure:
    def area(self):
        print("It is a Area of a Specific Goemtric Figure!!!")

class Square(GeometricFigure):
    def area(self):
        side=5
        print("Area of a Sqaure is ",(side * side))

class Rectangle(GeometricFigure):
    def area(self):
        length=12
        breadth=20
        print("Area of a Rectangle is ",(length * breadth))

class Circle(GeometricFigure):
    def area(self):
        pi=3.14
        r=4.5
        print("Area of Cicrcle :",(pi * r * r))

figure=GeometricFigure()
figure.area()

figure=Square()
figure.area()

figure=Rectangle()
figure.area()

figure=Circle()
figure.area()