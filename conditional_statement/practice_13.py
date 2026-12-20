#Problem 5: E-Commerce Discount Rules
#Task: Apply discount based on order amount and membership:

#Order Amount	Member	Discount
#≥ 5000	Yes	20%
#≥ 5000	No	10%
#≥ 2000	Yes	10%
#≥ 2000	No	5%
#< 2000	Any	0%
#python"
amount=float(input("enter amount : ₹"))
membership=input("enter your membership status (yes/no) : ")
print("your order value",amount)
if(amount>=5000):
	if(membership=="yes"):
		print("your membership status is activated ")
		print("you are getting 20 percent discount")
		print("your final order amount is : ₹",amount-(amount*20/100))
		saved=(amount-(amount*20/100))-amount
		print("yey you saved : ₹",saved)
	else:
		print("your membership status has not been activated ")
		print("you are getting 10 percent discount")
		print("your final order amount is : ₹",amount-(amount*10/100))
		saved=(amount-(amount*10/100))-amount
		print("yey you saved : ₹",saved)
elif(amount>=2000):
	if(membership=="yes"):
		print("your membership status is activated ")
		print("you are getting 10 percent discount")
		print("your final order amount is : ₹",amount-(amount*10/100))
		saved=(amount-(amount*10/100))-amount
		print("yey you saved : ₹",saved)
	else:
		print("your membership status has not been activated ")
		print("you are getting 5 percent discount")
		print("your final order amount is : ₹",amount-(amount*5/100))
		saved=(amount-(amount*5/100))-amount
		print("yay you saved : ₹",saved)
else:
	print("you are not getting any discount")
	print("your final order amount is : ₹",amount)