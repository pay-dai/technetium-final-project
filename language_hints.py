# Daija Porter & Joseph Sandberg
# Function to randomly select a language and 
# generate hints from the selected language

import random
import json

# Loads language data and hints from json file
with open("languages_full_sentences.json", "r", encoding="utf-8") as file:
    languages = json.load(file)


def randomlang_hints(languages, used_languages):
    """
     Randomly selects an unused language and retrieves its hints
    and other accepted aliases.

    Args:
        languages (list): List of dictionaries containing language data.
        used_languages (list: Languages previously selected in the game.

    Raises:
        ValueError:  If no unused languages remain.

    Returns:
        dict: The correct language, hints, and accepted aliases.
    """
    unused = []
    for lang in languages:
        if lang["language"] not in used_languages:
            unused.append(lang)

    if not unused:
        raise ValueError("No unused languages remain.")

    facts = random.choice(unused)
    correct_language = facts["language"]

    hints = [
        facts["hints"]["speaker_count"],
        facts["hints"]["location"],
        facts["hints"]["history"]
    ]

    aliases = facts["aliases"]

    return {
        "correct_language": correct_language,
        "hints": hints,
        "aliases": aliases
    }

if __name__ == "__main__":
    round_data = randomlang_hints(languages, ["Korean"])
    print(round_data["correct_language"])
    for hint in round_data["hints"]:
        print(hint)
        