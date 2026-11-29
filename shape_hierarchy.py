class Shape:
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        r=float(input("Enter radius:"))
        print("Area=",3.14*r*r)

class Rectangle(Shape):
    def area(self):
        l=float(input("Enter length:"))
        b=float(input("Enter breadth:"))
        print("Area=",l*b)

class Triangle(Shape):
    def area(self):
        b=float(input("Enter base:"))
        h=float(input("Enter height:"))
        print("Area=",0.5*b*h)

Circle().area()
Rectangle().area()
Triangle().area()
