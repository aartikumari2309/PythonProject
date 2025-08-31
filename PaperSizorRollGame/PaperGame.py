import random

print("Welcome to Rock-Paper-Scissors!")
print("Rules: Rock beats Scissors, Scissors beat Paper, Paper beats Rock.\n")

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
round_num = 1

while True:
    print(f"\nRound {round_num}")
    print("Choose: rock, paper, or scissors")
    user_choice = input("Your choice: ").lower()

    if user_choice not in choices:
        print("Invalid choice! Please choose again.")
        continue

    computer_choice = random.choice(choices)
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}")

    play_again = input("Play another round? (y/n): ").strip().lower()
    if play_again != 'y':
        print("\nFinal Score:")
        print(f"You: {user_score} | Computer: {computer_score}")
        if user_score > computer_score:
            print("Congratulations, you win the game!")
        elif user_score < computer_score:
            print("Computer wins the game!")
        else:
            print("It's a tie overall!")
        print("Thank you for playing!")
        break
    round_num += 1