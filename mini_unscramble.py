# Daija Porter 
# Second Function

import random
import re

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
    
    clean_language = re.sub(r"[\W_]+", "", language)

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
    
        guess = re.sub(r"[\W_]+", "", guess)

    if guess == clean_language:
             print("Correct! You earned 100 bonus points!")
             return 100

    if attempt == 1:
        
        extra = set(guess) - set(clean_language)
        
        if extra: 
             print("Letters not in the answer:", extra)
             
             print("Incorrect! You have one attempt left.")

   
    print(f"The correct answer was {language.title()}.")
    return 0

if __name__ == "__main__":
    from language_hints import languages

    unscramble(languages)