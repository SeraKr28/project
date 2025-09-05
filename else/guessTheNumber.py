import random
number = random.randint(1, 100)
attempts = 0

print("Let's play a guessing game!\nTry to guess the number I'm thinking of in the range from 1 to 100. You have 10 guesses:")

while attempts < 10:
    try:
        first_try = int(input("Enter your guess: "))
    except ValueError:
        print("Invalid Input. Please enter a whole number.")
        continue
    attempts += 1
    attempts_left = 10 - attempts

    if attempts == 10:
        print("You lost! Sorry.")
        break

    if first_try == number:
        print(f"You guessed right in {attempts} attempts!\n YOU WIN!")
        break
    elif first_try < number:
        print(f"Too low! You got {attempts_left} attempts left! Try again. ")
    elif first_try > number:
        print(f"Too high! You got {attempts_left} attempts left! Try again. ")


