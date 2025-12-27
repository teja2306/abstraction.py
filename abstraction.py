import math
from abc import ABC,abstractmethod
class Shapes(ABC):
    def find_area(self):
        pass
    def display_area(self):
        pass
class Circle(Shapes):
    def __init__(self):
        self.radius=3
        self.area=0
    def find_area(self):
        self.area=math.pi*self.radius*self.radius
    def display_area(self):
        return self.area
class Triangle(Shapes):
    def __init__(self):
        self.base=5
        self.height=10
        self.area=0
    def find_area(self):
        self.area=(0.5)*self.base*self.height
    def display_area(self):
        return self.area
class Rectangle(Shapes):
    def __init__(self):
        self.length=5
        self.breadth=6
        self.area=0
    def find_area(self):
        self.area=self.length*self.breadth
    def display_area(self):
        return self.area
def helper(ref):
     ref.find_area()
     print(ref.display_area())
c=Circle()
t=Triangle()
r=Rectangle()
helper(c)
helper(t)
helper(r)

