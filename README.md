# Number Guessing Game

A simple command-line game written in Python. The computer picks a secret number between 1 and 100 and you have 7 tries to guess it.

## Features

- Random number each game
- "Too high" / "Too low" hints
- Limited attempts (7)
- Handles wrong input (like letters) without crashing
- Option to play again

## Concepts used

`import random`, `while` loop, `if / elif / else`, `try / except`, functions

## How to run

1. Install [Python 3](https://www.python.org/downloads/)
2. Download or clone this repo
3. Open a terminal in the project folder and run:

```
python guessing_game.py
```

## Sample output

```
=== Number Guessing Game ===
I am thinking of a number between 1 and 100. You have 7 tries.
Enter your guess: 50
Too low!
Attempts left: 6
Enter your guess: 75
Correct! You guessed it in 2 attempt(s).
Play again? (y/n): n
Thanks for playing!
```

## Ideas to improve

- Add difficulty levels (easy / medium / hard)
- Keep a high score
- Make a GUI version with Tkinter

## Author

Made by a 1st year B.E. AI & Data Science student.
