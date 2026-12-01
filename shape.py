import math

class shape:
    def calculate_area(self):
        pass    
    def calculate_perimeter(self):
        pass    

class circle(shape):

    def __init__(self,r):
        self.r=r

    def calculate_area(self):
        return math.pi * self.r * self.r

    def calculate_perimeter(self):
        return 2 * math.pi * self.r

r=4
c1 = circle(r)
c_area = round(c1.calculate_area(),2)
c_perimeter = round(c1.calculate_perimeter(),2)
print("Circle Area:", c_area)
print("Circle Perimeter:", c_perimeter)