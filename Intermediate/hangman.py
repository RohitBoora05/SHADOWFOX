import random

# Word list with hints
words = {
    "python": "A popular programming language",
    "matrix": "2D array used in mathematics",
    "algorithm": "Step-by-step problem solving method",
    "neuron": "Basic unit of a neural network",
    "compiler": "Translates code into machine language"
}

hangman_stages = [
    """
      -----
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      -----
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]

def play_game():
    word = random.choice(list(words.keys()))
    hint = words[word]
    guessed_letters = []
    wrong_attempts = 0
    max_attempts = 6

    print("🎮 Welcome to Hangman!")
    print("Hint:", hint)

    while wrong_attempts < max_attempts:
        print(hangman_stages[wrong_attempts])
        
        # Show word progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("Word:", display_word)

        if "_" not in display_word:
            print("🎉 You Won!")
            return

        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            wrong_attempts += 1
            print("❌ Wrong guess!")

    print(hangman_stages[wrong_attempts])
    print("💀 Game Over! The word was:", word)

play_game()
