import random

# --- SETUP ---
secret_number = random.randint(1, 100)
chances = 5 # Let's give a few more chances for a 1-100 range
print("I've picked a number between 1 and 100. You have 5 chances to guess it.")
# We don't print the secret_number in the real game!

# --- MAIN GAME LOOP ---
while chances > 0:
    # Use a try-except block to prevent crashes from bad input
    try:
        user_input = int(input(f"Guess the number ({chances} chances left): "))
    except ValueError:
        print("That's not a valid number! Please enter a number.")
        continue # 'continue' skips the rest of this loop iteration and starts the next

    # --- LOGIC ---
    # 1. Check for a win
    if user_input == secret_number:
        print(f"You Win! The number was {secret_number}.")
        break # 'break' immediately exits the loop

    # 2. If it's not a win, give a hint and decrease chances
    elif user_input < secret_number:
        print("Too low! Guess higher.")
    else: # This covers user_input > secret_number
        print("Too high! Guess lower.")
    
    chances -= 1

# This code runs only after the loop ends (either by 'break' or chances running out)
if chances == 0:
    print(f"\nGame Over! You ran out of chances. The secret number was {secret_number}.")

    