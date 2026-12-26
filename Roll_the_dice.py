import random

random_number = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue

    if guess > random_number:
        print("Too high! Try again.")
    elif guess < random_number:
        print("Too low! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
        break
    