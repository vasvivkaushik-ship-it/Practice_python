#function defination
#fucntions with arguments
#def avg(a,b,c=6):                              #a,b,c are parameters
    #average = (a+b+c)/3
 # #  print(average)
    

#avg(2,6,7)                #function call  2,6,7 arew arguements
#avg(4,8,2)

#default argument
#avg(1,2) 
#Recursions
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

print (factorial(3))
