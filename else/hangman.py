import random

word_list = ["Apple", "Mouse", "Ass", "Helicopter", "iPhone", "Macbook", "Tower", "Paraplaner", "Tree", "Sun"]

print("Welcome to the Hangman game. Let's start!")

word_pick = random.choice(word_list).lower()
print(" ".join(["_" for _ in word_pick]))

display = ["_" for _ in word_pick]

lives = 7

while "_" in display and lives > 0:
    chosen_letter = input("Guess a letter: ").lower()
    found = False
    for index, letter in enumerate(word_pick):
        if chosen_letter == letter:
            display[index] = chosen_letter
            found = True

    if found:
        print("Correct! The letter {} is in the word.".format(chosen_letter))
    else:
        lives -= 1
        print("Incorrect! The letter {} is not in the word.".format(chosen_letter))

    print("Remaining lives:", lives)
    print(" ".join(display))
if "_" not in display:
    print("Congratulations! You've guessed the word:", word_pick)
else:
    print("Game over! The correct word was: ", word_pick)

#for index, word in enumerate(word_list, 1): this will print the place of each word in that list!
 #   print(f"index {index}, word {word}") 
