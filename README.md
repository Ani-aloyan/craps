# Casino Craps Game (Python)

A simple command-line implementation of the classic casino dice game **Craps**, written in Python.

## Description

This project simulates a basic game of Craps using Python's built-in `random` module. It follows the standard introductory rules of the game, making it a great example of conditional logic and game loops in Python.

## Game Rules

1. **The First Roll (Come-out Roll):**
   * If you roll a **7 or 11**, you win immediately (**Natural**).
   * If you roll a **2, 3, or 12**, you lose immediately (**Craps**).
   * If you roll any other number ($4, 5, 6, 8, 9, 10$), that number becomes your **"Goal" (The Point)**.

2. **Subsequent Rolls:**
   * If a Point is established, you keep rolling the dice by pressing **Enter**.
   * If you roll your **Goal number** again, you win!
   * If you roll a **7**, the casino wins (**Seven-out**), and the game ends.
   * Any other number means you roll again.

## How to Run

### Prerequisites
* Make sure you have **Python 3.x** installed on your system.

### Execution
1. Clone or download this repository.
2. Open your terminal or command prompt in the project directory.
3. Run the following command:

```bash
python craps_game.py
