import random

# List of words
word_bank = ['rizz', 'ohio', 'sigma', 'tiktok', 'skibidi']

# Choose a random word
word = random.choice(word_bank)

# Display hidden word
guessed_word = ['_'] * len(word)

# Number of attempts
attempts = 10

print("🎮 Welcome to the Word Guess Game!")

while attempts > 0:
    print("\nCurrent word:", " ".join(guessed_word))

    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("✅ Great guess!")
    else:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}")

    if "_" not in guessed_word:
        print(f"\n🎉 Congratulations! You guessed the word: {word}")
        break

if attempts == 0 and "_" in guessed_word:
    print(f"\n💀 You've run out of attempts! The word was: {word}")
