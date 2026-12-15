# Number Guessing Game (CLI)

A command-line number guessing game built in Python as part of the **Synent Technologies Python Development Internship** (Task 2, Basic Level).

The computer picks a secret number and you try to guess it. After every wrong guess you get a hint telling you whether to go higher or lower, and how close you are.

## Features

- Random secret number generated with the `random` module
- Multiple attempts per game with an **attempt counter**
- **Hint system**: "Too high!" / "Too low!"
- **Hot/cold hints** (burning hot, warm, cold) based on how close the guess is
- **Three difficulty levels** with limited attempts

  | Level  | Range | Attempts |
  |--------|-------|----------|
  | Easy   | 1-50  | 10       |
  | Medium | 1-100 | 7        |
  | Hard   | 1-500 | 9        |

- **Input validation**: letters, empty input and out-of-range numbers don't crash the game
- Repeated guesses are detected and don't waste an attempt
- **Persistent high scores** (fewest attempts per difficulty) saved in `highscores.json`
- "Play again?" option and a final win summary
- Type `q` at any guess to quit the round
- Game ends when the correct number is guessed (or attempts run out)

## Requirements

- Python 3.8 or higher
- No external libraries needed (uses only the standard library)

## How to Run

```bash
python main.py
```

## Sample Output

```
========================================
      NUMBER GUESSING GAME
========================================
Enter your name: Ayesha

Choose a difficulty:
  1. Easy (1-50, 10 attempts)
  2. Medium (1-100, 7 attempts)
  3. Hard (1-500, 9 attempts)
Enter 1, 2 or 3: 2

I'm thinking of a number between 1 and 100. You have 7 attempts. Good luck, Ayesha!
Your guess (1-100, or 'q' to quit): 50
Too low! Getting warm. Attempts left: 6
Your guess (1-100, or 'q' to quit): 62
Too high! Very close, you're burning hot! Attempts left: 5
Your guess (1-100, or 'q' to quit): 58

Correct! You guessed it in 3 attempt(s).
New high score for this difficulty!
```

## How It Works

1. `main()` asks for the player's name and starts the game loop.
2. `play_round()` lets the player choose a difficulty, generates the secret number with `random.randint`, and loops until the player wins, runs out of attempts or quits.
3. `get_guess()` validates every input (must be a whole number inside the allowed range).
4. `closeness_hint()` compares the distance between the guess and the secret number to give hot/cold feedback.
5. `update_high_score()` stores the best result per difficulty in a JSON file.

## Project Structure

```
.
├── main.py          # The game
├── test_game.py     # Unit tests
├── README.md
└── .gitignore
```

## Running the Tests

```bash
python -m unittest -v
```

## Author

Made by **<Your Name>** for the Synent Technologies Python Internship.

`#internship #python #programming #technology`
