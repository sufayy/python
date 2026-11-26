from abc import ABC, abstractmethod
class polygon(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(polygon):
    def area(self):
        l = float(input("Enter rectangle length:"))
        b = float(input("Enter rectangle breadth:"))
        print("Rectangle Area :",l*b)
class Triangle(polygon):
     def area(self):
         b = float(input("Enter Triangle base:"))
         h = float(input("Enter Triangle height:"))
         print("Triangle Area :",0.5*b*h)
r = Rectangle()
r.area()
t = Triangle()
t.area()

