import argparse
import sys



parser = argparse.ArgumentParser(
    description="pass your name"
)

parser.add_argument(
    "-name", metavar="name",
    required=True, help="The user's name"
)

args = parser.parse_args()

print(f"{args.name}, welcome to the arcade!")


print(f"\n{args.name},Choose the game you'll like to play\n1 = Rock Paper Scissors\n2 = Guessing game\n\nOr 'x' to exit the arcade\n")

your_game = input("")

if your_game in ["1", "2"]:
    your_game = int(your_game)

elif your_game in ["x"]:
    your_game = your_game


while your_game not in [1,2,3]:
    your_game = input(int(f"\n{args.name}, please enter 1 or 2\n\n or 3 to exit the arcade"))
    break

if your_game == 1:
    import learning

elif your_game == 2:
    import challenge

elif your_game == 3:
    sys.exit(f"Bye {args.name}! 👋")

