"""Number Guessing Game (CLI)

Synent Technologies - Python Development Internship, Task 2.

The computer picks a secret number and the player tries to guess it.
Features: difficulty levels, limited attempts, too high / too low hints,
hot-cold hints, attempt counter, persistent high scores and replay option.
"""

import json
import random
from pathlib import Path

HIGH_SCORE_FILE = Path(__file__).with_name("highscores.json")

DIFFICULTIES = {
    "1": {"name": "Easy", "max_number": 50, "max_attempts": 10},
    "2": {"name": "Medium", "max_number": 100, "max_attempts": 7},
    "3": {"name": "Hard", "max_number": 500, "max_attempts": 9},
}

QUIT_WORDS = {"q", "quit", "exit"}


# ---------------------------------------------------------------------------
# High score handling
# ---------------------------------------------------------------------------
def load_high_scores(path=HIGH_SCORE_FILE):
    """Return the saved high scores as a dict (empty dict if none/corrupt)."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {}


def save_high_scores(scores, path=HIGH_SCORE_FILE):
    """Write the high scores dict to disk."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(scores, file, indent=4)
    except OSError:
        print("(Could not save high score to file.)")


def update_high_score(difficulty_name, player, attempts, path=HIGH_SCORE_FILE):
    """Save the score if it beats the old one. Return True if new record."""
    scores = load_high_scores(path)
    best = scores.get(difficulty_name)
    if best is None or attempts < best.get("attempts", float("inf")):
        scores[difficulty_name] = {"player": player, "attempts": attempts}
        save_high_scores(scores, path)
        return True
    return False


def show_high_scores(path=HIGH_SCORE_FILE):
    """Print the best score for each difficulty."""
    scores = load_high_scores(path)
    print("\n--- High Scores (fewest attempts) ---")
    for level in DIFFICULTIES.values():
        best = scores.get(level["name"])
        if best:
            print(f"{level['name']:<7}: {best['attempts']} attempts by {best['player']}")
        else:
            print(f"{level['name']:<7}: no record yet")
    print("-------------------------------------")


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------
def choose_difficulty():
    """Ask the player to pick a difficulty and return its settings dict."""
    print("\nChoose a difficulty:")
    for key, level in DIFFICULTIES.items():
        print(
            f"  {key}. {level['name']} "
            f"(1-{level['max_number']}, {level['max_attempts']} attempts)"
        )
    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Invalid choice. Please enter 1, 2 or 3.")


def get_guess(max_number):
    """Read a valid guess. Return an int, or None if the player quits."""
    while True:
        raw = input(f"Your guess (1-{max_number}, or 'q' to quit): ").strip()
        if raw.lower() in QUIT_WORDS:
            return None
        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue
        if not 1 <= guess <= max_number:
            print(f"Out of range! Choose a number between 1 and {max_number}.")
            continue
        return guess


def ask_yes_no(question):
    """Ask a yes/no question and return True for yes."""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type 'y' or 'n'.")


# ---------------------------------------------------------------------------
# Game logic
# ---------------------------------------------------------------------------
def closeness_hint(guess, secret, max_number):
    """Return a hot/cold message based on how far the guess is."""
    distance = abs(guess - secret)
    if distance <= max(1, max_number * 0.05):
        return "Very close, you're burning hot!"
    if distance <= max_number * 0.15:
        return "Getting warm."
    return "Cold, you're far away."


def play_round(player):
    """Play one full game. Return True if the player won, False otherwise."""
    level = choose_difficulty()
    max_number = level["max_number"]
    max_attempts = level["max_attempts"]
    secret = random.randint(1, max_number)
    attempts = 0
    guessed = set()

    print(
        f"\nI'm thinking of a number between 1 and {max_number}. "
        f"You have {max_attempts} attempts. Good luck, {player}!"
    )

    while attempts < max_attempts:
        guess = get_guess(max_number)
        if guess is None:
            print(f"You gave up. The number was {secret}.")
            return False

        if guess in guessed:
            print("You already tried that number. Try a different one.")
            continue
        guessed.add(guess)
        attempts += 1

        if guess == secret:
            print(f"\nCorrect! You guessed it in {attempts} attempt(s).")
            if update_high_score(level["name"], player, attempts):
                print("New high score for this difficulty!")
            return True

        direction = "Too high!" if guess > secret else "Too low!"
        remaining = max_attempts - attempts
        print(f"{direction} {closeness_hint(guess, secret, max_number)} "
              f"Attempts left: {remaining}")

    print(f"\nGame over! You ran out of attempts. The number was {secret}.")
    return False


def main():
    """Program entry point."""
    print("=" * 40)
    print("      NUMBER GUESSING GAME")
    print("=" * 40)
    player = input("Enter your name: ").strip() or "Player"

    wins = 0
    rounds = 0
    try:
        while True:
            show_high_scores()
            rounds += 1
            if play_round(player):
                wins += 1
            if not ask_yes_no("\nPlay again?"):
                break
    except (KeyboardInterrupt, EOFError):
        print()

    print(f"\nThanks for playing, {player}! You won {wins} of {rounds} round(s).")


if __name__ == "__main__":
    main()
