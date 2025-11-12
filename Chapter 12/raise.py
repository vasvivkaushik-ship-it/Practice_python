a= int(input("Enter a number: "))
b= int(input("enter a number: "))

if(b==0):
    raise ZeroDivisionError ("Enter valid number")
else:
    print(f"The answer is : {a/b}")
