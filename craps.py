import random

def roll_dice():
    """Rolls two dice and returns their sum."""
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    dice_sum = die1 + die2
    print(f"Player rolled {die1} + {die2} = {dice_sum}")
    return dice_sum

def play_game():
    print("--- Welcome to the Casino: Craps ---")
    
    # First Roll
    first_roll = roll_dice()
    
    # Check for immediate win or loss
    if first_roll in (7, 11):
        print("You rolled a Natural! You Win!")
    elif first_roll in (2, 3, 12):
        print(f"Sum is {first_roll}. Craps! Casino Wins.")
    else:
        # Establish the "Goal" (The Point)
        goal = first_roll
        print(f"Your goal number is now: {goal}")
        
        game_over = False
        while not game_over:
            input("Press Enter to roll again...")
            current_roll = roll_dice()
            
            if current_roll == goal:
                print(f"You rolled your goal ({goal})! You Win!")
                game_over = True
            elif current_roll == 7:
                print("You rolled a 7 before your goal. Casino Wins.")
                game_over = True
            else:
                print("No winner yet. Roll again!")

# Run the program
if __name__ == "__main__":
    play_game()
