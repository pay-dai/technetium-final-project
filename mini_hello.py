# Catherine Kati Casella
# Second Function
# Minigame to guess hello in correct language

points = {1: 100,
          2: 75,
          3: 50}
max_attempts = 3

def hello_game(correct_language, hello, hello_aliases):
    """
    Guess how to say "Hello" in the correct language.
    Args:
        correct_language: The correct language from the original game.
        hello: How to say "hello" in correct_language.
        hello_aliases: How to say "hello" in correct language 
        without accents on letters.
    Returns:
        points_scored: points earned while playing the minigame.
        0: If no points were earned playing the minigame. 
    """
    print(f"Hello Guesser! Guess how to say 'hello' in {correct_language}")
    print("-Rules-")
    print("Your guess should be using the latin alphabet")
    print("Three guess! You are able to earn up to 100 points :)")
    print("first try: 100 pts\nsecond try: 75 pts\nthird try: 50 pts")    
    accepted_answer = [hello.lower()]
    for hello_alias in hello_aliases:
        accepted_answer.append(hello_alias.lower())   
    for attempt in range(1, max_attempts + 1):
        hello_guess = input("guess: ")
        if hello_guess.lower() in accepted_answer:
            points_scored = points[attempt]
            print(f"Yayyyy you got it! You earned {points_scored}!")
            return points_scored
        attempts_left = max_attempts - attempt
        if attempts_left:
            print(f"That's not it! Try again! Attempts left: {attempts_left}")
    print(f"Nice try! The correct answer was {hello}")
    return 0
        
    
   
        
        
    
    
    
   
