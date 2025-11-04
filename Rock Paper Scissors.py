list = ["rock", "paper", "scissors"]
Turn = input("rock paper scissors - Enter your turn: ").lower()
import random

if Turn in list:
    if Turn == "rock":
        if random.choice(list) == "rock":
            print("Computer chose rock. It's a tie!")
        elif random.choice(list) == "paper":
            print("Computer chose paper. You lose!")
        else :
            print("Computer chose scissors. You win!")
    elif Turn == "paper":
        if random.choice(list) == "rock":
            print("Computer chose rock. You win!")
        elif random.choice(list) == "paper":
            print("Computer chose paper. It's a tie!")
        else:
            print("Computer chose scissors. You lose!")
    else :
        if random.choice(list) == "rock":
            print("Computer chose rock. You lose!")
        elif random.choice(list) == "paper":
            print("Computer chose paper. You win!")
        else:
            print("Computer chose scissors. It's a tie!")
else:
    print("Invalid move")
    print("Please choose from rock, paper, or scissors.")
    Turn = input("rock paper scissors - Enter your turn: ").lower()
