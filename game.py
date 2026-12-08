
import random

# Available moves
choices = ["rock", "paper", "scissors"]

# Winning rules dictionary
rules = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

# Short forms
short_forms = {
    "r": "rock",
    "p": "paper",
    "s": "scissors"
}


def get_winner(player, computer):
    if player == computer:
        return "tie"
    elif rules[player] == computer:
        return "player"
    else:
        return "computer"


def get_player_choice():
    while True:
        choice = input("Choose Rock (r), Paper (p), or Scissors (s): ").lower().strip()

        if choice in short_forms:
            return short_forms[choice]

        elif choice in choices:
            return choice

        else:
            print("Invalid choice! Please enter rock, paper, scissors or r, p, s.")


def play_game():
    player_score = 0
    computer_score = 0
    round_number = 0

    print("\n===== ROCK PAPER SCISSORS =====")
    print("Best of 5! First to 3 wins.")

    while player_score < 3 and computer_score < 3:

        round_number += 1

        print(f"\n--- Round {round_number} ---")

        player = get_player_choice()

        # Computer selects a random move
        computer = random.choice(choices)

        print("You chose:", player)
        print("Computer chose:", computer)

        result = get_winner(player, computer)

        if result == "player":
            print("You win this round!")
            player_score += 1

        elif result == "computer":
            print("Computer wins this round!")
            computer_score += 1

        else:
            print("It's a tie! Play again.")
            round_number -= 1

        print("\nCurrent Score:")
        print("Player:", player_score)
        print("Computer:", computer_score)

    print("\n===== GAME OVER =====")

    if player_score == 3:
        print("Congratulations! You won the game!")
    else:
        print("Computer won the game! Better luck next time.")

    print("\nFinal Score:")
    print("Player:", player_score)
    print("Computer:", computer_score)


# Main program with rematch option
while True:
    play_game()

    while True:
        rematch = input("\nDo you want to play again? (y/n): ").lower().strip()

        if rematch in ["y", "yes"]:
            break
        elif rematch in ["n", "no"]:
            print("Thanks for playing!")
            exit()
        else:
            print("Invalid input! Please enter y or n.")
