import random

words = ["apple", "book", "python", "mouse"]

word = random.choice(words)

guessed = ""
chance = 6

print("================================")
print("🎮 Welcome to Hangman Game 🎮")
print("Guess the word one letter at a time!")
print("You have", chance, "chances.")
print("================================")

while chance > 0:

    show = ""

    for letter in word:
        if letter in guessed:
            show = show + letter
        else:
            show = show + "_"

    print("\nWord:", show)
    print("Guessed Letters:", ", ".join(guessed))

    if show == word:
        print("\n🎉 Congratulations! You Won!")
        print("🥳 Thanks for Playing!")
        break

    guess = input("Enter a letter: ").lower()

    guessed = guessed + guess

    if guess not in word:
        chance = chance - 1
        print("❌ Wrong Guess!")
        print("Chances Left:", chance)

if chance == 0:
    print("\n😢 Game Over!")
    print("Correct Word:", word)
    print("🙏 Thanks for Playing!")
