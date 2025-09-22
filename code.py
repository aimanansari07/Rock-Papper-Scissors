import random

print("Welcome to Rock, Paper, Scissors!")

print("Created by Aiman Ansari")

while True:
    # Get user's choice
    user_choice = input("Enter your choice (rock, paper, scissors) or 'quit' to exit: ").lower()

    # Check if the user wants to quit
    if user_choice == 'quit':
        break

    # Validate user's input
    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice. Please try again.")
        continue

    # Get computer's choice
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}\n")

    # Determine the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("🎉 You win!")
    else:
        print("😭 You lose!")
    
    print("-" * 20) # Separator for the next round

print("\nThanks for playing!")