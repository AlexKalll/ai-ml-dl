import numpy as np

choices = ["rock", "paper", "scissors"]

def get_winner(player, ai):
    if player == ai:
        return "It's tie!"
    elif (player == 'rock' and ai == 'scissors') or (player == 'paper' and ai == 'rock') or (player == 'scissors' and ai == 'paper'):
        return "Congrats, You win!"
    else:
        return "Oops, You lose!"

player = input("Enter your choice (rock, paper or scissors): ")

if player not in choices:
    print("Invalid choice, please try again.")

ai = np.random.choice(choices)

result = get_winner(player, ai)

print(result)