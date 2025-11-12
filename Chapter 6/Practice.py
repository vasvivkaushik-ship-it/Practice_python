#ques1 
#a1= int(input("Enter number 1 : "))
#a2= int(input("Enter number 2 : "))
#a3= int(input("Enter number 3 : "))
#a4= int(input("Enter number 4 : "))

#if(a1>a2 and a1>a3 and a1>a4):
#    print("The greatest number is a1 : ",a1)
#elif(a2>a3 and a2>a4 and a2>a1):
#    print("The greatest number is a2 : ",a2)
#elif(a3>a4 and a3>a2 and a3>a1):
#    print("The greatest number is a3 : ",a3)
#elif(a4>a3 and a4>a3 and a4>a1):
#    print("The greatest number is a4 : ",a4)

#ques 2
#marks2= int(input("Enter Marks of French: "))
#marks3= int(input("Enter Marks of English: "))
#marks1= int(input("Enter Marks of Maths: "))
#total_percentage= (100*(marks1+marks2+marks3))/300
#if(total_percentage>40 and marks1>33 and marks2>33 and marks3>33):
#    print("You are passed", total_percentage)
#else:
#    print("You are fail, try again next time")

#ques3 
#p1= "Make a lot of money"
#p2= "buy now"
#p3= "subscribe this"
#p4= "click this"
#message= input("Enter comment")
#if((p1 in message)or(p2 in message)or (p3 in message)or (p4 in message)):
#    print("This is a spam")
#else:
#    print("This is not a spam")

#ques 4
#l= ["Harry", "Vasvi", "Gunjan","Eti"]
#name= input("Enter your name: ")
#if(name in l):
#    print("Your name is in the list")
#else:
#    print("Your name is not in the list")

#ques 6
g= int(input("Enter your grade: "))
if(g>=90 and g<=100):
    print("Your grade is EX")
elif(g>=80 and g<=90):
    print("Your grade is A")
elif(g>=90 and g<=100):
    print("Your grade is EX")
elif(g>=80 and g<=90):
    print("Your grade is A")
elif(g>=70 and g<=80):
    print("Your grade is B")
elif(g>=60 and g<=70):
    print("Your grade is C")
elif(g>=50 and g<=60):
    print("Your grade is EX")
elif(g<40):
    print("Your grade is F")