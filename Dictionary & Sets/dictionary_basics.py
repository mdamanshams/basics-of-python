student2 = {
    "name" :"aman",
    "city" : "madhubani",
    "age" : 23,
    "rollNumber" : 12
}

student1 = {
    "name": "Saumya Singh",
    "age": 25,
    "city": "Sultanpur"
}

print(student2)
print(student1)
print(type(student2))
print(type(student1))
print(student2['city'])
student1["rollNumber"]="123" #adding new value in the dictionary and same syntax for update (here just overriding with new or updated value).
student1["age"]=27
print(student1)