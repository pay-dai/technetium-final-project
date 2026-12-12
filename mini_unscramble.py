# Daija Porter 
# Second Function

import random

def unscramble(languages):
    """
     Selects a language, scrambles it, and gives the
    player two attempts to unscramble it for bonus points.


    Args:
        languages (list): List of dictionaries containing language data.


    Returns:
        int: 100 points for a correct guess or 0 points otherwise.
    """
    names = [lang["language"].lower() for lang in languages]
    language = random.choice(names)

    letters = list(language)
    random.shuffle(letters)
    scrambled = "".join(letters)
    while scrambled == language:
        random.shuffle(letters)
        scrambled = "".join(letters)
    print("\nWelcome to Unscramble!")
    print(f"Unscramble this language: {scrambled}")
    
    for attempt in range(1, 3):
        guess = input("Your guess: ").strip().lower()

        if guess == language:
             print("Correct! You earned 100 bonus points!")
             return 100

        if attempt == 1:
            print(f"Incorrect! Attempts left: {2 - attempt}")
   
    print(f"The correct answer was {language.title()}.")
    return 0

if __name__ == "__main__":
    from language_hints import languages

    unscramble(languages)