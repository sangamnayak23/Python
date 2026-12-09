# Rock Paper Scissors Scoreboard using python programming language 

import random

choices = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0

player = input("Choose rock, paper, or scissors: ").lower()
computer = random.choice(choices)

print("Computer chose:", computer)

if player not in choices:
    print("Invalid choice!")
elif player == computer:
    print("It's a tie!")
elif (
    (player == "rock" and computer == "scissors")
    or (player == "paper" and computer == "rock")
    or (player == "scissors" and computer == "paper")
):
    player_score += 1
    print("You win!")
else:
    computer_score += 1
    print("Computer wins!")

print("Your score:", player_score)
print("Computer score:", computer_score)