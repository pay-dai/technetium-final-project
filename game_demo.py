import json
from language_hints import randomlang_hints, languages
from evaluate_guess import play_game
from mini_unscramble import unscramble
from user_registration import user_registration, load_users, save_users
from user_authentification import user_authentication


def main():
  
    #Stores used languages to eliminate them from the queue.
    used_languages = []

    print("""Welcome to our game Lingo! Lingo is a language-guessing
game made by our group, Technetium, that picks a random language
from a list of languages most commonly spoken around the world
and gives you hints and three tries to correctly name it.

If you guess correctly, you earn points and are added to the leaderboard.
You can also create an account to track your stats, and there are
minigames available to play after each round.""")
  
  #Load existing user data
  try:
      with open("profiles.json", "r") as file:
          users = json.load(file)
  except FileNotFoundError:
      users = {}

  #Register user or authenticate
    while True:
        print("\n1. Create an account")
        print("2. Log in")
        print("3. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            username = input("Create a username: ")
            password = input("Create a password: ")
            user_registration(username, password, users)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password (or type 'forgot password' to answer a security question): ")
            authenticated_user = user_authentication(username, password, users)
            if authenticated_user is not None:
                print(f"\nWelcome, {authenticated_user}!")
                break

        elif choice == "3":
            print("Thanks for visiting Lingo!")
            return
        else:
            print("Invalid option. Please try again!")
          
    # Randomly select a language and its hints, prints the hints for the player.
    round_data = randomlang_hints(languages, used_languages)

    correct_language = round_data["correct_language"]
    hints = round_data["hints"]
    aliases = round_data["aliases"]
    hello = round_data["hello"]
    hello_aliases = round_data["hello_aliases"]

    #Evaluate the guess and prints the score.
    score = play_game(correct_language, aliases, hints)

    if score > 0:
      minigames = input("Would you like to play minigames? type yes or no.")
      if minigames == "yes":
          play = input("type '1' to play Unscramble or type '2' to play HelloGuesser!")
          if play == "1":
            bonus = unscramble(languages)
            score += bonus
          elif play == "2":
            bonus = hello_game(correct_language, hello, hello_aliases)
            score += bonus
          else:
            print("Thanks for playing!")

    print(f"\nFinal Score: {score}")


if __name__ == "__main__":
    main()
