s= {2,3,4,5,9,45}
print(type(s))
s=set()
print(type(s)) #for empty sets use round brackets not curly brackets
#set methods
a= {2,6,87,34}
a.add(56)
print(a)
print(len(a))
a.remove(2)
print(a)
#Union and intersection
s1= {2,78,45,98,23}
s2= {4,76,98,23,67,26}
print(s1.union(s2))
print(s1.intersection(s2))