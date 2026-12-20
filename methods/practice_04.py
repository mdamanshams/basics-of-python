import math
class circle:
	def __init__(self):
		self.radius=float(input("enter radius : "))
	def area(self):
		print("area of a circle is ", math.pi*self.radius*self.radius)
	def circumference(self):
		print("circumference of a circle is ",2*math.pi*self.radius)
c1=circle()
c1.area()
c1.circumference()