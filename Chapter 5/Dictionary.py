A= {
     "Key" : "Value",
    "Age": 29,
    "Name": "Vasvi"
    }
print(A["Name"])
#Methods of Dictionary
print(A.items())
print(A.values())
A.update({"Age" : 30})
print(A)
print(A.get("Harry")) #prints none if value doesn't exist  


#practice questions
#ques1 
#words={
#    "Madad": "help",
#    "Dhanyavaad" : "Thanks"
#}
#word= input("Enter the word you want: ")
#print(words[word])
#ques2 
#s= set()
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#s.add(int(n))
#n= input("Enter Number: ")
#Hindis.add(int(n))
#Hindin= input("Enter Number: ")
#Hindis.add(int(n))
#Hindiprint(s)
#3
s= {}
name= input("Enter your favourite language: ")
lang= input("Enter name: ")
s.update({name:lang})
name= input("Enter your favourite language: ")
lang= input("Enter language: ")
s.update({name:lang})
name= input("Enter your favourite language: ")
lang= input("Enter language: ")
s.update({name:lang})
name= input("Enter your favourite language: ")
lang= input("Enter language: ")
s.update({name:lang})
print(s)