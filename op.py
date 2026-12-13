from abc import ABC,abstractmethod
class Shape(ABC):
    def area(self):
        pass
class Square(Shape):
    def area(self,side):
        self.side=side
        print(f"The area of the square is {side**2}.")
class Rectangle(Shape):
    def area(self,side1,side2):
        self.side1=side1
        self.side2=side2
        area=side1*side2
        print(f"The area of the rectangle is {area}.")
class Triangle(Shape):
    def area(self,base,height):
        self.base=base
        self.height=height
        area=base*height/2
        print(f"The area of the triangle is {area}.")
class Circle(Shape):
    def area(self,radius):
        self.radius=radius
        area=81*3.14159
        print(f"The area of the circle is {area}")
sq=Square()
rec=Rectangle()
tri=Triangle()
cir=Circle()
sq.area(6)
rec.area(6,7)
tri.area(6,7)
cir.area(9)