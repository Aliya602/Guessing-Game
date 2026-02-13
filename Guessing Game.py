# Guessing Game
# importing the random module to generate a random number between 1 and 100 for the guessing game. The game will continue until the player decides to stop playing. The player will have a limited number of attempts to guess the correct number, and after each guess, they will receive feedback on whether their guess is too high, too low, or correct. Additionally, the game will provide feedback on whether the player's guess is getting warmer (closer to the correct number) or colder (farther from the correct number) compared to their previous guess.
import random
from colorama import init, Fore, Style

init()  # Initialize colorama

random_number = random.randint(1,100)
# playing variable is used to control the main game loop. It is set to True at the beginning, allowing the game to start. The loop will continue to run as long as playing remains True, and it will be set to False when the player decides to stop playing or when an invalid input is received.
playing = True


print( '==' * 20)
print (Fore.GREEN + "Welcome to the Guessing Game!" + Style.RESET_ALL)
print('==' * 20)

# the game asks the player to enter their name and confirms it before starting the game. If the player indicates that their name is incorrect, they are prompted to enter the correct name, and the game greets them again with the updated name.
name = input("Please enter your name: ")
print (f"Hello, {name}! Let's start the game.")

# uses a while loop to confirm the player's name. The loop continues until the player confirms that their name is correct by entering "yes". If the player enters "no", they are prompted to enter their correct name, and the game greets them again with the updated name. If the player enters an invalid input (neither "yes" nor "no"), they are prompted to enter a valid response.
while True:
    print("Is your name correct? (yes/no)")
    name_confirm = input().lower()
    if name_confirm == "yes":
        break
    elif name_confirm == "no":
        name = input("Please enter your correct name: ")
    
        print(Fore.GREEN + f"Hello, {name}! Let's start the game." + Style.RESET_ALL)
        
    else:
        print(Fore.RED + "Invalid input. Please enter 'yes' or 'no'." + Style.RESET_ALL)

# start of the main game loop, which continues to run as long as the playing variable is True. Inside this loop, the game logic for guessing the number is implemented, and after each round, the player is asked if they want to play again. Depending on the player's response, the loop will either continue or terminate.
print (" \nI'm thinking of a number between 1 to 100. Can you guess it?")

#  The inner while loop continues until the player either guesses the correct number or runs out of attempts. Inside this loop, the player is prompted to enter their guess, and feedback is provided on whether the guess is too high, too low, or correct. The player also receives feedback on whether their guess is getting warmer or colder compared to their previous guess. If the player runs out of attempts without guessing the correct number, a game over message is displayed along with the correct number.
while playing:
    guess_num = 0
    attempt = 6
    previous_distance = None
    low = 1
    high = 100
    while guess_num != random_number and attempt > 0:
        guess_num = int(input("Enter your guess: "))
        current_distance = abs(random_number - guess_num)
        # The code checks if the player's guess is too low, too high, or correct. If the guess is too low, a message is printed indicating that the number is higher than the player's guess, and the number of attempts is decremented by 1. If the guess is too high, a message is printed indicating that the number is lower than the player's guess, and the number of attempts is also decremented by 1. After each guess, the remaining attempts are displayed to the player.
        if guess_num < random_number:
            print (Fore.LIGHTWHITE_EX + f"Your guess is too low. The number I am thinking of is higher than {guess_num}." + Style.RESET_ALL)
            attempt -= 1
            low = guess_num + 1
            print(Fore.CYAN + f"The number is between {low} and {high}." + Style.RESET_ALL)
        elif guess_num > random_number:
            print (Fore.LIGHTMAGENTA_EX + f"Your guess is too high. The number I am thinking of is lower than {guess_num}." + Style.RESET_ALL)
            # The games decrements the number of attempts by 1 after each guess, regardless of whether the guess is too low, too high, or correct. This is done to keep track of how many attempts the player has left before the game ends. After decrementing the attempts, the game also provides feedback on how many attempts remain for the player to make their next guess.
            attempt -=1
            high = guess_num - 1
            print(Fore.CYAN + f"The number is between {low} and {high}." + Style.RESET_ALL)
        print(f"Attempts remaining: {attempt}")
        #The code calculates the distance between the player's guess and the random number using the absolute value of their difference. This distance is stored in the current_distance variable. The game then compares the current distance with the previous distance (if it exists) to provide feedback on whether the player's guess is getting warmer (closer to the correct number) or colder (farther from the correct number) compared to their previous guess. If there is a previous distance, the game checks if the current distance is less than the previous distance to determine if the player is getting warmer or colder, and it prints an appropriate message accordingly.
        if previous_distance is not None:
            if current_distance < previous_distance:
                print(Fore.YELLOW + f"You're getting warmer {name}! Your guess is closer to the number than your previous guess." + Style.RESET_ALL)
            else:
                print(Fore.BLUE + f"You're getting colder {name}! Your guess is farther from the number than your previous guess." + Style.RESET_ALL)
        
        #After providing feedback on whether the player's guess is warmer or colder, the game updates the previous_distance variable to the current_distance for the next iteration of the loop. This allows the game to compare the player's next guess with their previous guess in subsequent iterations and provide feedback accordingly.
        previous_distance = current_distance

        # The code checks if the player has run out of attempts (attempt == 0) and if so, it prints a game over message that includes the player's name and reveals the correct number that the player was trying to guess. If the player's guess is correct (guess_num == random_number), it prints a congratulatory message that includes the player's name and confirms that they guessed the number correctly. After either of these conditions is met, the inner while loop will break, allowing the game to proceed to ask the player if they want to play again.
        if attempt == 0:
            print(Fore.RED + f" Game Over {name}! You've used all your attempts. The number I was thinking of was {random_number}." + Style.RESET_ALL)
        if guess_num == random_number:
            print (Fore.GREEN + f"Congratulations {name}! You guessed the number {random_number} correctly!" + Style.RESET_ALL)
            break
        
    # The game prompts the player to decide whether they want to play again after each round of guessing. The player's response is stored in the playing variable. If the player responds with "yes", the game resets the random number and continues to play. If the player responds with "no", the game sets playing to False, which will exit the main game loop and end the game. If the player enters an invalid input (neither "yes" nor "no"), a message is printed indicating that the input is invalid, and the game will also exit by setting playing to False.
    playing = input(Fore.CYAN + f"Do you want to play again {name}? (yes/no):" + Style.RESET_ALL)
    if playing.lower()== 'yes':
        playing = True
        random_number = random.randint(1,100)
    elif playing.lower() == 'no':
        playing = False
        print(Fore.CYAN + f"Thanks for playing! Goodbye {name}!" + Style.RESET_ALL)
    else:
        print(Fore.RED + "Invalid input. Exiting the game." + Style.RESET_ALL)
        playing = False
        
