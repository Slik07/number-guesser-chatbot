# NumberGuesser Chatbot

A Python implementation of an object-oriented number-guessing chatbot. When initialized, the `NumberGuesser` class picks a secret number within a configurable range and pre-calculates five hint properties using private methods.

## Features

* **Configurable Range & Hint Limit:** Defaults to guessing a number between `1` and `100` with a maximum of `3` hints per game.
* **Private Initialization Methods:** Automatically computes the secret number and all hint attributes upon object creation (`__generate_secret_number`, `__compute_parity`, `__compute_factors`, `__compute_multiples`, `__compute_larger`, `__compute_smaller`).
* **Read-Only Properties:** Safely exposes game state via `@property` decorators (`secret_number`, `parity`, `factors`, `multiples`, `larger`, `smaller`, `hints_remaining`).
* **Interactive CLI Demo:** Includes a built-in terminal loop so you can play immediately.

## Requirements

* Python 3.9+ (uses standard library `random` only—no external dependencies required).

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com<YOUR-USERNAME>/<YOUR-REPO-NAME>.git
   cd <YOUR-REPO-NAME>
   ```

2. Run the interactive CLI demo:
   ```bash
   python number_guesser.py
   ```

## Usage Example

You can also import `NumberGuesser` directly into your own chatbot framework (e.g., Discord, Slack, or a web backend):

```python
from number_guesser import NumberGuesser

# Create a new game (range 1–100, up to 3 hints)
game = NumberGuesser(min_val=1, max_val=100, max_hints=3)

# Request hints (choose from: parity, factors, multiples, larger, smaller)
print(game.get_hint("parity"))
print(game.get_hint("larger"))

# Check a player's guess
print(game.check_guess(42))

# Inspect read-only properties directly
print("Hints left:", game.hints_remaining)
```

## Available Hint Types

| Hint Key | Description |
| :--- | :--- |
| `parity` | Tells whether the secret number is `even` or `odd`. |
| `factors` | Lists proper factors of the secret number (excluding the number itself). |
| `multiples` | Shows up to five multiples of the secret number within the upper bound. |
| `larger` | Indicates whether the secret number is strictly greater than the range midpoint. |
| `smaller` | Indicates whether the secret number is strictly less than the range midpoint. |

## Project Structure

```text
.
├── number_guesser.py   # NumberGuesser class and CLI demo
└── README.md           # Project documentation
```
