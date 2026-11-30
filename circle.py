class circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * (self.radius ** 2)

    def radius(self):
        return self.radius
print("Area of the circle = ", circle(5).area())