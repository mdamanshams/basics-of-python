#Task: Given three sides, determine if they form a triangle. If yes, classify as Equilateral, Isosceles, or #Scalene.

#Rule: A triangle is valid if sum of any two sides > third side.
s1=float(input("enter frist side of the triangle :"))
s2=float(input("enter second side of the triangle :"))
s3=float(input("enter third side of the triangle :"))
if(s1==s2) and (s2==s3) and(s1==s3):
    print("this is a Equilateral traingle")
elif(s1==s2) and (s2<s3) and (s1<s3):
    print("this is a Isosceles traingle")
else:
    print("this is a Scalene traingle")
