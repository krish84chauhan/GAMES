import random

def roll_dice():
    """Simulate rolling a six-sided die."""
    return random.randint(1, 6)

def dice_simulator():
    """Interactive dice rolling game."""
    print("\nWelcome to the Dice Rolling Simulator!")
    
    while True:
        input("\nPress ENTER to roll the dice...")
        result = roll_dice()
        print(f"\n🎲 You rolled a {result}! 🎲")
        
        roll_again = input("Roll again? (y/n): ").strip().lower()
        if not roll_again.startswith('y'):
            print("\nThanks for playing! Goodbye.\n")
            break

def get_computer_choice():
    """Randomly select computer's move."""
    return random.choice(["rock", "paper", "scissors"])

def get_user_choice():
    """Ask the user for a move and validate it."""
    while True:
        choice = input("Choose rock, paper, or scissors: ").strip().lower()
        if choice in ["rock", "paper", "scissors"]:
            return choice
        print("Invalid choice. Please try again.")

def determine_winner(user, computer):
    """Determine the winner based on the rules."""
    if user == computer:
        return "It’s a tie!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def rock_paper_scissors():
    """Main Rock, Paper, Scissors game."""
    print("\n🪨 Welcome to Rock, Paper, Scissors! ✂️")
    print("---------------------------------------")
    user = get_user_choice()
    computer = get_computer_choice()
    
    print(f"\nYou chose: {user.capitalize()}")
    print(f"Computer chose: {computer.capitalize()}")
    print(f"\n{determine_winner(user, computer)}")
    print("---------------------------------------")

# Main menu loop
while True:
    print("\nChoose your game:")
    print("D - Dice Rolling Simulator")
    print("S - Rock, Paper, Scissors")
    game = input("Enter D or S (or Q to quit): ").strip().upper()

    if game == "D":
        dice_simulator()
    elif game == "S":
        rock_paper_scissors()
    elif game == "Q":
        print("\nGoodbye! 👋")
        break
    else:
        print("Invalid choice. Please enter D, S, or Q.")
