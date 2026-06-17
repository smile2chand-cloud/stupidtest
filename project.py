print("Guess the number between 1 to 50. You have 5 chances to guess the correct number.")
int(input("Enter your guess: "))
import random
number = random.randint(1, 50)
chances = 5
while chances > 0:
    guess = int(input("Enter your guess: "))
    if guess == number:
        print("Congratulations! You guessed the correct number.")
        break
    elif guess < number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    chances -= 1