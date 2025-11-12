import random
def game(choices):
    print("Welcome to snake, water and gun game")
    User_choice= input("Enter your choice(Snake, Water, Gun): ")
    if User_choice not in choices:
        print("Invalid answer")
        return
    return User_choice
#Computer choice
choices= ["Water", "Snake", "Gun"]
User_choice = game(choices) 
if User_choice is None:
    exit()
computer= random.choice(choices)
print(f" You chose:{User_choice}")

print(f"Computer chose: {computer}")

#Game rules
if(computer== User_choice):
    print("It's a draw")
elif(computer=="Snake" and User_choice=="Water"):
    print("You loose")
elif(computer=="Water" and User_choice=="Gun"):
    print("You loose")
elif(computer=="Gun" and User_choice=="Water"):
    print("You win")
elif(computer=="Water" and User_choice=="Snake"):
    print("You win")
elif(computer=="Gun" and User_choice=="Snake"):
    print("You loose")
elif(computer=="Snake" and User_choice=="Gun"):
    print("You win")
else:
    print("Something went wrong")
