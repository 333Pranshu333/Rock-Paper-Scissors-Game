import random

def play_round():
    choices = ["rock", "paper", "scissors"]

    user = input("\nEnter Rock, Paper, or Scissors (or 'q' to quit): ")
    user = user.lower()   # makes input lowercase (e.g., "Rock" → "rock")

    if user == 'q':
        return None, None   # ends the game

    if user not in choices:
        print("Invalid choice. Please try again.")
        return "invalid", None

    computer = random.choice(choices)
    print("Computer chose:", computer)

    # check who wins
    if user == computer:
        print("It's a draw!")
        return "draw", computer
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print("You win!")
        return "user", computer
    else:
        print("Computer wins!")
        return "computer", computer

def main():
    print("Welcome to Rock, Paper, Scissors!")
    user_score = 0
    computer_score = 0
    round_no = 1

    while True:
        print("\nRound", round_no)
        result, _ = play_round()

        if result is None:   # user pressed 'q' to quit
            break
        elif result == "user":
            user_score += 1
        elif result == "computer":
            computer_score += 1

        print("Score -> You:", user_score, "| Computer:", computer_score)
        round_no += 1

    print("\nGame Over!")
    print("Final Score -> You:", user_score, "| Computer:", computer_score)

if __name__ == "__main__":
    main()
