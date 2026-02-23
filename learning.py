# import sys
# import random
# from enum import Enum

# class RPS(Enum):
#      Rock = 1
#      Paper = 2
#      Scissors = 3

# # I want to try my own rps



# playagain = True

# while playagain:

#         print("welcome")

#         playerinput = input("\nEnter .......\n1 for Rock\n2 for Paper\n3 for Scissors\n")

#         if playerinput in ("1", "2", "3"):
#             playerchoice = int(playerinput)

#         else:
#             sys.exit("Follow the instructions")


#         #if playerchoice < 1 or playerchoice > 3:
#             #sys.exit("You should follow the instruction given above")

#         computerinput = random.choice("123")
#         computerchoice = int(computerinput)

#         print("You choose " + str(RPS(playerchoice)).replace("RPS.", "") + "\nPython choose " + str(RPS(computerchoice)).replace("RPS.", "") + ".\n")


#         if playerchoice == computerchoice:
#             print("😲 Tie game")

#         elif playerchoice == 1 and computerchoice == 3:
#             print("🎉 You win!🎉")

#         elif playerchoice == 2 and computerchoice == 1:
#             print("🎉You win! 🎉")

#         elif playerchoice == 3 and computerchoice == 2:
#             print("🎉 You win! 🎉")

#         else:
#             print("Python wins! 🐍")

#         print("\nWould you like to playagain?\n")
#         play = input("\nY for yes \nQ as quit\n")
#         if play.lower() == "y":
#             playagain = True
#         else:
#             print("\nHope you enjoyed it?")
#             print(f"\nThanks for your time 👋")
#             import arcade
#             playagain = False

import random

print("Generate your password!")
generate = input("Should i generate password for you?:")
generated = generate.lower()

while generated not in ["yes", "no"]:
    generate = input("Should i generate password for you?:")
    generated = generate.lower()

if generated == "no":
    print("Generate your password!")
    print("password must not be less than 7 characters!")
    password = input("Password:")
    while len(password) < 7:
        print("password must not be less than 7 characters!")
        password = input("Password:")
    print(f"You have successfully set your password \"{password}\"")

elif generated == "yes":
    number_one = random.choice("qwertyuiopasdfghjklzxcvbnm")
    number_two = random.choice("1234567890")
    number_three = random.choice("@#$&*_")
    number_four = random.choice("qwertyuiopasdfghjklzxcvbnm")
    number_five = random.choice("1234567890")
    number_six = random.choice("qwertyuiopasdfghjklzxcvbnm")
    number_seven = random.choice("1234567890")
    print(f"You have successfully generated \"{number_one}{number_two}{number_three}{number_four}{number_five}{number_six}{number_seven}\" as your password!")