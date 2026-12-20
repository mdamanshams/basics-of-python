# Task: Check if a year is a leap year.

# A year is a leap year if divisible by 4, but not by 100 unless also divisible by 400.
y=int(input("enter year : "))
if( y%4==0 ) and (y%100!=0) or(y%400==0):
    print("Year is leap........")
else:
    print("<<<<<<<<<<year is not a leap year>>>>>>>>>>")