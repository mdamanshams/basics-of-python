#Task:

#If username = "admin" and password = "admin123" → "Welcome Admin — Full access"
#If username = "user" and password = "user123" → "Welcome User — Limited access"
#If username is correct but password wrong → "Wrong password"
#Otherwise → "User not found"
user=input("enter user name : ")
password=input("enter password : ")
if(user=="admin") and (password=="admin123"):
	print("Welcome Admin — Full access")
elif(user=="user") and (password=="user123"):
	print("Welcome User — Limited access")
elif(user=="admin" or user=="user") and (password!="admin123" or password!="user123"):
	print( "Wrong password")
else:
	print("User not found")