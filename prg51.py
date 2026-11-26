class Rectangle:
    def __init__(self,l,b):
        self.l = l
        self.b = b
    def area(self):
        return self.l*self.b
    def perimeter(self):
        return 2* (self.l + self.b)
l1 = int(input("Enter length 1:"))
b1 = int(input("Enter breadth 1:"))
l2 = int(input("Enter length 2:"))
b2 = int(input("Enter breadth 2:"))
r1 = Rectangle(l1, b1)
r2 = Rectangle(l2, b2)
print("Area 1:",r1.area())
print("Perimeter 1:",r1.perimeter())
print("Area 2:",r2.area())
print("Perimeter 2:",r2.perimeter())
if r1.area() > r2.area():
   print("Rectangle 1 is larger")
elif r1.area() < r2.area():
    print("Rectangle 2 is larger")
else:
    print("Both are equal")
