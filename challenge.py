# guess my number game-- this is a challenge from dave gray

import sys
import random
import argparse


parser = argparse.ArgumentParser(
    description = "Personalize game"
    )

parser.add_argument(
    "-name", metavar="name",
    required=True, help="The name of user"
)

args = parser.parse_args()


def guessing_game():
    print("")
    print("Welcome\n")

    playagain = True
    game_count = 0
    my_win = 0
    computer_count = 0

    while playagain == True:

        print(f"{args.name} guess the number I am thinking from 1, 2, or 3\n")
        your_input = input("")
        while your_input in "123":
            game_count += 1
            break
        computer_input = random.choice("123")

        while your_input not in "123":
            your_input = input("1,2, or 3\n")
            continue

        computer_choice = int(computer_input)
        your_choice = int(your_input)

        if computer_choice == your_choice:
            print(f"you choose {your_choice},\nI was thinking about {computer_choice}\n")
            print(f"\n{args.name} wins 🎉")
            print(f"\nGame count:{game_count}")
            my_win += 1
            print(f"{args.name} win count:{my_win}\n")
            print(f"Python win count:{computer_count}\n")
            win_percent = my_win / game_count
            win_percent *= 100
            print(f"\n{args.name} Win percentage: {win_percent}%")

        elif computer_choice != your_choice:
            print(f"{args.name} choose {your_choice},\nI was thinking about {computer_choice}")
            print("\nPython wins 🐍")
            print(f"\nGame count:{game_count}")
            computer_count += 1
            print(f"\n{args.name} win count:{my_win}\n")
            print(f"Python win count:{computer_count}")
            win_percent = my_win / game_count
            win_percent *= 100
            print(f"\nWin percentage: {win_percent}%")

        again = input("\nPlay again\n\nY for Yes\nN for No\n")
        another_one = again.lower()
        
        while another_one not in "y n":
            again = input("Play again\nY for Yes\nN for No\n")
            another_one = again.lower()
            continue

        if  another_one == "y":
            continue
        
        elif another_one == "n":
            print(f"{args.name} Bye 👋")
        break
        import arcade
guessing_game()
