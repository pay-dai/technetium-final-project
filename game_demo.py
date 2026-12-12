import json
import time
from language_hints import randomlang_hints, languages
from evaluate_guess import play_game
from mini_unscramble import unscramble
from mini_hello import hello_game
from user_registration import user_registration
from user_authentification import user_authentication
from leaderboard import build_leaderboard, update_user_stats


def main():
    """Implementation of word game "LINGO" by team Technetium."""

    # Stores used languages to eliminate them from the queue.
    used_languages = []

    print("""Welcome to our game Lingo! Lingo is a language-guessing
game made by our group, Technetium, that picks a random language
from a list of languages most commonly spoken around the world
and gives you hints and three tries to correctly name it.

If you guess correctly, you earn points and are added to the leaderboard.
You can also create an account to track your stats, and there are
minigames available to play after each round.""")

    # Load existing user data.
    try:
        with open("profiles.json", "r") as file:
            users = json.load(file)
    except FileNotFoundError:
        users = {}

    # Register user or authenticate.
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

    # Randomly select a language and its hints.
    round_data = randomlang_hints(languages, used_languages)

    correct_language = round_data["correct_language"]
    hints = round_data["hints"]
    aliases = round_data["aliases"]

    for language in languages:
        if language["language"] == correct_language:
            hello = language["hello"]
            hello_aliases = language["hello_aliases"]
            break

    # Start the round timer.
    time_limit = 300
    print("\nYou have 5 minutes to guess the language!")
    start_time = time.time()

    # Evaluate the guess and calculate the score.
    score = play_game(correct_language, aliases, hints)

    # Calculate the remaining time.
    elapsed_time = time.time() - start_time
    time_remaining = time_limit - elapsed_time

    # Check whether the player exceeded the time limit.
    if time_remaining <= 0:
        print("\nTime is up!")
        score = 0
    else:
        print("Time remaining:", int(time_remaining), "seconds")

    won = score > 0
    bonus = 0

    # Allow the player to play minigames if they won.
    if won:
        minigames = input(
            "Would you like to play minigames? Type yes or no: "
        ).strip().lower()

        if minigames == "yes":
            play = input(
                "Type '1' to play Unscramble or "
                "'2' to play HelloGuesser: "
            )

            if play == "1":
                bonus = unscramble(languages)

            elif play == "2":
                bonus = hello_game(correct_language, hello, hello_aliases)

    # Store the completed round's results.
    completed_rounds = [
        {
            "score": score,
            "bonus_points": bonus,
            "won": won
        }
    ]

    # Update the user's statistics.
    profile = update_user_stats(
        authenticated_user, completed_rounds, users
    )

    # Save updated user data.
    with open("profiles.json", "w") as file:
        json.dump(users, file, indent=4)

    print("\nFinal Score:", score + bonus)
    print("Lifetime points:", profile["total_score"])
    print("Games played:", profile["rounds_played"])
    print("Wins:", profile["wins"])

    # Prepare leaderboard data.
    leaderboard_data = []

    for player_name in users:
        player_profile = users[player_name]

        leaderboard_data.append({
            "username": player_name,
            "score": player_profile["total_score"],
            "rounds_played": player_profile["rounds_played"]
        })

    leaderboard = build_leaderboard(leaderboard_data)

    print("\nLeaderboard")

    for player in leaderboard:
        print(
            player["rank"],
            player["username"],
            " Points:", player["total_score"],
            " Games played:", player["rounds_played"]
        )


if __name__ == "__main__":
    main()
