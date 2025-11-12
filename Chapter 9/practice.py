#1
#f=open(r"D:\Python\Chapter 9\File.txt")
#data=f.read()
#if("Twinkle" in data):
#    print("Yes")
#else:
#    print("NO")
#
#f.close()

#2
#import random
#def game():
 #   print("You are playing a game")
 #   score=random.randint(2,80)
 #   f=open(r"D:\Python\Chapter 9\Hiscore.txt")
 #   Hiscore=f.read()
 #   if(Hiscore!=""):
 #       Hiscore=int(str(Hiscore))
 #   else:
 #       Hiscore=0
#
  #  print(f"Your score is :{score}")
  #  if(score>Hiscore):
 #       f=open("D:\Python\Chapter 9\Hiscore.txt","w")
 #       f.write(str(score))
    
#game()

#4
#f=open(r"D:\Python\Chapter 9\Donkey.txt")
#data=f.read()
#f.close()
#datanew=data.replace("Donkey","####")
#f=open("D:\Python\Chapter 9\Donkey.txt","w")
#f.write(datanew)
#f.close()

#5
#use for word in words for more number of words to be censored.

#6
#f=open(r"D:\Python\Chapter 9\log.txt")
#data=f.read()
#if("vasvi" in data):
#  print("Yes, python is there")
#else:
#  print("Oops")
#f.close()

#7
#f#=open(r"D:\Python\Chapter 9\log.txt")
#lines=f.readlines()
#lineno=1
#for line in lines:
#  if("python" in line):
#    print(f"Yes, python is there, {lineno}")
#else:
#  print("Oops")
#f.close()

#8
#f=open(r"D:\Python\Chapter 9\Donkey.txt")
#data=f.read()
#f.close()
#f=open(r"D:\Python\Chapter 9\Donkey1.txt","w")
#copy=f.write(data)
#f.close()

#9
#f=open(r"D:\Python\Chapter 9\Donkey1.txt")
#data=f.read()
#f.close()
#f=open(r"D:\Python\Chapter 9\Donkey.txt")
#data1=f.read()
#f.close
#if(data==data1):
#  print("Yes")
#else:
#  print("No")

#10
f=open(r"D:\Python\Chapter 9\Donkey1.txt","w")
copy=f.write("")
f.close()

#11







