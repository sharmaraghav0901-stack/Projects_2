import random


# Stone Paper Scissors Game
def stone_paper_scissors():

    print("Stone Paper Scissors")

    choices = ["stone", "paper", "scissors"]

    user = input("Enter stone, paper, or scissors: ").lower()

    if user not in choices:
        print("Invalid choice.")
        return

    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("Match Draw!")

    elif (
        (user == "stone" and computer == "scissors") or
        (user == "paper" and computer == "stone") or
        (user == "scissors" and computer == "paper")
    ):
        print("You Win!")

    else:
        print("Computer Wins!")
