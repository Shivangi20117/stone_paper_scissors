import random

def get_computer_choice():
    choices = ["stone", "paper", "scissors"]
    return random.choice(choices)


def check_winner(user, computer):
    if user == computer:
        return "Draw"

    elif user == "stone" and computer == "scissors":
        return "You Win"

    elif user == "paper" and computer == "stone":
        return "You Win"

    elif user == "scissors" and computer == "paper":
        return "You Win"

    else:
        return "Computer Wins"