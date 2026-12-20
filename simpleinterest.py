p = float(input("Enter principle amount: "))
i = float(input("enter interest rate :"))
t = float(input("Enter time in years : "))
si = (p * t * i) / 100
total = p + si
r = si + p
print("Simple Interest:", si)
print("End Balance:", total)
print("Rate of interest : ", r)