import random

def start_game():
    print("Welcome to the number guessing game!")
    # generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    win = False
    while not win:
        # get input from the player
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You found it in {attempts} tries.")
                win = True
        except ValueError:
            print("Please enter a valid number!")

# run the game
start_game()