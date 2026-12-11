# Catherine Kati Casella
# Evaluating guesses and getting a game score



points = {1 : 600,
          2 : 400,
          3 : 200}
max_attempts = 3

def play_game(correct_language, aliases, hints):
    """
    Play game and get three tries to win.
    Args:
        correct_language: the language randomly generated. 
        aliases: Other accepted names from the JSON
    Returns:
        points_scored: points you have scored.
        0: if you lose the game you get 0 points.
    """
    accepted_names = [correct_language.lower()]
    for alias in aliases:
        accepted_names.append(alias.lower())
        
    for attempt in range (1, max_attempts + 1):
        print(hints[attempt - 1])
        guess = input("This language is: ")
        if guess.lower() in accepted_names:
            points_scored = points[attempt]
            # idealistically this data would 
            # be stored in your user stats 
            # that we will connect later on. 
            print(f"Congrats! It was {correct_language}! You earned {points_scored} points.")
            return points_scored
        attempts_left = max_attempts - attempt
        if attempts_left:
            print(f"Not it! Try again. Attempts left: {attempts_left}") 
    print(f"All out of tries! The language was {correct_language}.")
    return 0
