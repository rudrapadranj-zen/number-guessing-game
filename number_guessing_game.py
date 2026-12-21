# Number Guessing Game
# The computer picks a number from 1 to 10. You keep guessing until you get it.

import random

secret = random.randint(1, 10)
tries = 0

print("I'm thinking of a number from 1 to 10.")

while True:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("You got it in", tries, "tries!")
        break
