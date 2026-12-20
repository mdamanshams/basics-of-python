#Task: Calculate BMI and print the category.

#BMI < 18.5 → Underweight
#18.5–24.9 → Normal
#25–29.9 → Overweight
#30+ → Obese 

weight=float(input("enter weight : "))
height=float(input("enter height : "))
bmi=weight/(height*height)
print("your BMI score is ",bmi)
if(bmi<18.5):
    print("you are underweight")
elif(bmi<=24.9):
    print("healthy")
elif(bmi<=29.9):
    print("you are overweight")
else:
    print("you are obese. You need to workout daily")