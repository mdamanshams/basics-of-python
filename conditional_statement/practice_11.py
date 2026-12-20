#Task: A student passes only if:

#Marks in each subject ≥ 35, AND
#Average ≥ 40
#Print result and grade:
#Average ≥ 90 → "Distinction"
#Average ≥ 75 → "First Class"
#Average ≥ 60 → "Second Class"
#Average ≥ 40 → "Pass"
#Otherwise → "Fail"
e=float(input("Enter marks in English: "))
m=float(input("Enter marks in Maths: "))
s=float(input("Enter marks in Science: "))
sst=float(input("Enter marks in Social Science: "))
print("Your marks in English is ", e)
print("Your marks in Maths is ", m)
print("Your marks in Science is ", s)
print("Your marks in Social Science is ", sst)
total=s+e+sst+m
print("Your total score is ", total)
average=total/4             #average=sum of marks/number of subjects
print("Your average score is ", average)
if(average>=40)and (e>=35) and(s>=35) and (m>=35) and (sst>=35):
	if(average>=90):
		print("yay.... you got Distinction")
	elif(average>=75):
		print("wow.... you got First Class")
	elif(average>=60):
		print("you got Second Class")
	else:
		print("you Passed exam")
else:
	print("you Fail in exam")
