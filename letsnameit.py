class Rectangle:
    def __init__ (self, width: float, length: float):
        self.width = width
        self.length = length

    def area (self):
        print (f"Area of rectangle: {self.length * self.width}")
    
r = Rectangle (3, 4)
r.area()