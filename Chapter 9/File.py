#opening and reading a file
f=open(r"D:\Python\Chapter-9.py\File.txt")
data=f.read()
print(data)
f.close()

#writing a file
st="Vasvi will definately make her parents proud"
f=open("Vasvi", "w")
f.write(st)
f.close()


#filefunctions- readlines
f=open(r"D:\Python\Chapter 9\File.txt")
lines=f.readlines()
print(lines)
f.close()

#Readline function
line= f.readline
while(line !=""):
    print(line)
    line= f.readline()
f.close()

#appending a file
st="Vasvi will definately make her parents proud"
f=open("Vasvi", "a")
f.write(st)
f.close()

#with statement using do not need to close the file.
