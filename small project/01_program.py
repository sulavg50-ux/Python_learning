import random

# computer chooses randomly between -1 (Water), 0 (Gun), 1 (Snake)
computer = random.choice([-1, 0, 1])

user = input("Enter s for snake, w for water, g for gun: ")

userDict = {"s": 1, "w": -1, "g": 0}

if user not in userDict:
    print("invalid input")
else:
    usernum = userDict[user]
    print(f"You chose {user} and computer chose {computer}")

    if (computer == -1 and usernum == 1):
        print("you win")
    elif (computer == -1 and usernum == 0):
        print("you lose")
    elif (computer == -1 and usernum == -1):
        print("tie")

    elif (computer == 0 and usernum == 1):
        print("you lose")
    elif (computer == 0 and usernum == 0):
        print("tie")
    elif (computer == 0 and usernum == -1):
        print("you win")

    elif (computer == 1 and usernum == 1):
        print("tie")
    elif (computer == 1 and usernum == 0):
        print("you win")
    elif (computer == 1 and usernum == -1):
        print("you lose")
