# 1. Write a function square(num) that returns the square of a number. 
def square(num):
    return num**2
num1 =int(input("Enter a number: "))
res=square(num1)
print("Square of", num1, "is", res)