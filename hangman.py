
import random 


words = ["python", "apple", "computer", "laptop","coding"]
word = random.choice(words)

guessed = []
chances = 6

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += " "

        else:
            display += "_"

    print(display)

    if"_"not in display:
        print("you win!")
        break

    guess = input("enter a letter:").lower()

    if guess in word:
        guessed.append(guess)
    else:
        chances -= 1
        print("Wrong Guess! Chances Left", chances)

        if chances == 0:
            print("You Lost! Word was", word)
