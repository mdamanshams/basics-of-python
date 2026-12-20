# You are given a list of programming languages:
# ["Python", "Java", "C++", "Python", "Java", "C"]
# Convert it into a set and print how many unique languages Divya knows.
programingLang = ["Python", "Java", "C++", "Python", "Java", "C"]
print(type(programingLang))


# according to question we have to convert list into set , so we convert that list into set
programinglanguage=set(programingLang) # set() is Python's built-in constructor for creating set objects from any iterable, returning a new set of unique elements without modifying the original
print(type(programinglanguage))
print(programinglanguage)
# so for printing how many languages divya knows we will use len() function
print("divya knows",len(programinglanguage),"languages")