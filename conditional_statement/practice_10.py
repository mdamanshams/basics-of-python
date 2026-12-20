#Task: Calculate bill based on units consumed:

#Next 100 units (101–200) → ₹7/unit

#Next 100 units (201–300) → ₹10/unit

#Above 300 → ₹15/unit


units=float(input("Enter the units of electricity : "))
if(units<100):
    b1=units*5
    print("your electricity bill is ",b1)
elif(units<=200):
    b2=100*5+(units-100)*7
    print("your electricity bill is ",b2)
elif(units<=300):
    b3=100*5+100*7+(units-200)*10
    print("your electricity bill is ",b3)
else:
    b4=100*5+100*7+100*10+(units-300)*15
    print("your electricity bill is ",b4)