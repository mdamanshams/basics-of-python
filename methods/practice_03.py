class counter:
	def __init__(self):
		self.count=0
	def increment(self):
		self.count +=1
	def reset(self):
		self.count =0
c1=counter()
c1.increment()
c1.increment()
print(c1.count)
c1.reset()
print(c1.count)

	