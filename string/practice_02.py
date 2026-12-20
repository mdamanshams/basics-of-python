str='aman'
#it is used to meke alphabate upper
print(str.upper()) 
str2='AMAN'
#it is used to meke alphabate lower
print(str2.lower())
str3='aman shams'
#it is used when we want our stings frist letter to print in capital letter
print(str3.title())
#it is used to find the index of the string
print(str3.find("s"))
#to replace string
print(str3.replace("aman","faizan"))
#to count string we use count()
print(str3.count("a"))
name="aman"
place="bihar"
#for formatting string we use variable in {variable_name} and f inside the print statement.
print(f"my name is {name} and i am from {place}")