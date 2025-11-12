#orint counting 1-6
for i in range (1,6):
    print (i)

#while loops
l= ["harry", 2, "Vasvi", 6,8, "Rohini"]
i=0
while(i<len(l)):
    print(l[i])
    i+=1

#for loops
l= [1,4,6,8]
for i in l:
    print(i)

s= "Vasvi"
for i in s:
    print(i)
#for loop with else
l= ["Vasvi", "Harry", "Montu"]
for item in l:
    print(item)
else:   
    print("Done") # this prints when loop exhausts

#break point
for i in range(100):
    if(i==34):
        break
    print(i)
#continue point
for i in range(50):
    if(i==7):
        continue
    print(i)