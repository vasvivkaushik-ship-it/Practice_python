name="Harry"
print(name[-4:-1])
print(name[ :4]) # it automatically is 0
print(name[1: ]) # it automatically is 5 string length

#slicing techniques
word = "Vasvi"
print(word[1:5:2])

#functions of string
name= "vasvi"
print(len(name))
print(name.endswith("s"))
print(name.startswith("V"))
print(name.capitalize())
print(name.count("v"))
#escape sequence characters
print("My name is Vasvi\nage is 29")

#practice set
name= input("Enter your name")
print("Good afternoon", name)
#2 
letter= '''dear [Name] 
You are selected,
[date]'''
print(letter.replace("[Name]", "Harry").replace("[date]","23 November"))

#3
word= "My name is   Vasvi"
print(word.find("  "))
print(word.replace("  "," "))