#Problem 10: Bank Withdrawal Validator
#Task: Validate a withdrawal:

#If amount ≤ 0 → "Invalid amount
#Else if amount > balance → "Insufficient funds"
#Else if amount > 10000 and not verified → "Verification required for large withdrawals"
#Else → "Withdrawal successful" and show new balance

amount=int(input("enter amount : ₹"))
balance=int(input("enter your current balance : ₹"))
new_amount=balance-amount
if(amount<=0):
	print("Invalid Amount")
elif(amount>balance):
	print("Insufficient funds")
elif(amount>10000):
	print("Verification required for large withdrawals")
	verification=input("Please enter verification code : ")
	if(verification=="1234"):
		print("Withdrawal successful and new balance is ₹",new_amount)
	else:
		print("Invalid verification code")
else:
	print("Withdrawal successful and new balance is ₹",new_amount)