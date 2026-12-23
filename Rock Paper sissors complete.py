import random

choices = ["rock", "paper", "scissors"]

# x = computer choice
# y = human choice


def play_game():
    return random.choice(choices)


play_game()

play_game = play_game()


while True:
    y = input("Enter your choice (rock, paper, scissors): ").lower()

    if y not in choices:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        print("Try again.")
    else:
        break

print("Computer choice:", play_game)
print("Your choice:", y)

# winning conditons

if y == (play_game):
    print("It's a tie!")
    print("🤝")
elif y == "rock" and play_game == "scissors":
    print("You win! Rock beats scissors.")
    print("✅")
elif y == "paper" and play_game == "rock":
    print("You win! Paper beats rock.")
    print("✅")
elif y == "scissors" and play_game == "paper":
    print("You win! Scissors beats paper.")
    print("✅")

# losing conditions

elif y == "rock" and play_game == "paper":
    print("You lose! Paper beats rock.")
    print("❌")
elif y == "paper" and play_game == "scissors":
    print("You lose! Scissors beats paper.")
    print("❌")
elif y == "scissors" and play_game == "rock":
    print("You lose! Rock beats scissors.")
    print("❌")
