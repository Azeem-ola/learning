import sys
import random
from enum import Enum


def play_rps():

    class RPS(Enum):
        ROCK = 1
        PAPER = 2
        SCISSORS = 3

    playerchoice = input('\nEnter...\n1 for Rock\n2 for Paper\n3 for Scissors:')

    player = int(playerchoice)

    if player < 1 or player > 3:
        sys.exit('You must enter 1, 2, or 3')  

    computerchoice = random.choice('123')

    computer = int(computerchoice)

    # str(RPS(player)).replace('RPS.', "").title()
    # str(RPS(computer)).replace('RPS.', "").title()


    print("\nYou choose " + playerchoice + ".")
    print("Python choose " + computerchoice + ".\n")

    if player == computer:
            print('Tie game!')
    elif player == 1 and computer == 3:
            print('🎉 You win!')
    elif player == 3 and computer == 2:
            print('🎉 You win!')
    elif player == 2 and computer == 1:
            print('🎉 You win!')
    else:
        print('🐍 Python win!')

    playagain = input("\nPlayagain?\nY for Yes or \nQ to Quit\n\n")

    if playagain.lower() == "y":
        continue
    else:
        print("\n🎉🎉")
        print("thank you for playing!\n")
        playagain = False

play_rps()

sys.exit("Bye! 👋")

