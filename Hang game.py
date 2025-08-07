import random

# Word list (you can expand it)
words = ["python", "developer", "hangman", "challenge", "programming", "keyboard"]

# Hangman stages (visual representation)
stages = [
    """
       --------
       |      |
       |      
       |     
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |      |
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / 
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / \\
       |     
    --------
    """
]

def get_word():
    return random.choice(words)

def play_game():
    word = get_word()
    guessed = "_" * len(word)
    guessed_letters = []
    tries = 6
    print("🎮 Welcome to Hangman!")
    print(stages[0])
    print(f"Word: {guessed}\n")

    while tries > 0 and "_" in guessed:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⛔ Please enter a single alphabetical letter.")
            continue

        if guess in guessed_letters:
            print("🔁 You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            guessed = "".join([letter if letter == guess or guessed[i] != "_" else "_" for i, letter in enumerate(word)])
            print("✅ Correct!")
        else:
            tries -= 1
            print("❌ Incorrect!")

        print(stages[6 - tries])
        print(f"Word: {guessed}")
        print(f"Guessed letters: {', '.join(guessed_letters)}\n")

    if "_" not in guessed:
        print("🎉 You won! The word was:", word)
    else:
        print("💀 You lost! The word was:", word)

if __name__ == "__main__":
    play_game()

