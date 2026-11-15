# Write a Python program that takes a user’s name as input and prints:
# 1. The first character 
# 2. The last character 
# 3. The total length of the name 
name="jaiPrakash"
print(len(name))
print(name[9])
print("aman" + " shams")

# Write a program that takes your favorite food name as input and prints: 

#● The middle 3 characters 
 
#● The last 2 characters 

food="biryani"
print(food[2:5])
print(food[-2:])
# Write a program that: 
# ● Takes a sentence as input 
# ● Converts it to lowercase 
# ● Replaces all spaces " " with underscores "_" 
# ● Prints the new string

obj=input("enter any object : ")
print(obj.lower())
print(obj.replace(" " , "_"))
print("new string : ", obj )

# formatted string we have to write "f" for formatted string
name="aman"
age=23
print(f"my name is {name}")
print(f"and my age is {age}")

# Emoji Converter - Basic Version (No if, no loop) 

msg=input("your massage : ")
msg=msg.replace(",","😒")
msg=msg.replace(":" , "😘")
msg = msg.replace("8", "😃")
msg = msg.replace(";", "😉")
print(msg)
