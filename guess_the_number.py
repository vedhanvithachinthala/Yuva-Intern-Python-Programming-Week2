
import random

secret_number = 35
attempts = 0

print("Welcome to the Guess the Number Game!")
print("Guess a number between 1 and 100.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Congratulations! You guessed correctly.")
        print("Number of attempts:", attempts)
        break
