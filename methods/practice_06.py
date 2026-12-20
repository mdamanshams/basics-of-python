class keyboard:
    def __init__(self):
        self.brand="digitek"
    def typing(self,a,b):
        c=a+b
        return c
k1=keyboard()
print(k1.brand)
res=k1.typing(10,20)
print(res)