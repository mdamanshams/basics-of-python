# Task: Take two numbers and an operator (+, -, *, /) and perform the operation.
a=float(input("enter frist number : "))
b=float(input("enter second number : "))
op=input("enter any operator :")
if(op=='+'):
    print("the sum is : ",a+b)
elif(op=='-'):
    print("the difference : ",a-b)
elif(op=='*'):
   print("the multiplied value : ",a*b) 
elif(op=='/'):
    print("the divided value : ",a/b)
elif(op=='%'):
    print("remender : ",a%b)   
else:
    print("............invalid operator..........")