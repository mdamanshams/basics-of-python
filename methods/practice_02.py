class rectangle:
    def __init__(self):
        self.length=float(input("enter length: "))
        self.breadth=float(input("enter breadth: "))
    def area(self):
        print("area of rectangle" ,self.length*self.breadth)
r1=rectangle()
print(r1.length)
print(r1.breadth)
r1.area()