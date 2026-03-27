import random

# Step 1: Predefined word list
words = ["apple", "banana", "grape", "mango", "peach"]

# Step 2: Randomly choose a word
word = random.choice(words)

# Step 3: Create display (hidden word)
guessed_word = ["_"] * len(word)

# Step 4: Set attempts
attempts = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")

# Step 5: Game loop
while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)

    guess = input("Guess a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("✅ Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("❌ Wrong guess!")
        attempts -= 1

# Step 6: Result
if "_" not in guessed_word:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n💀 You lost! The word was:", word)