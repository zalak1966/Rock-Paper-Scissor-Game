# 🎮 Rock Paper Scissors Game

A simple and interactive Rock-Paper-Scissors game built using Python. The player competes against the computer, which randomly selects Rock, Paper, or Scissors.

The game follows the best-of-5 format, where the first player to win 3 rounds wins the match.

## ✨ Features

- Play against the computer.
- Random computer moves using Python's `random.choice()`.
- Supports full choices and short forms (`r`, `p`, `s`).
- Dictionary-based winning rules.
- Best-of-5 scoring system.
- Automatic score tracking.
- Handles invalid user inputs.
- Option to play multiple matches.

## 🛠️ Technologies Used

- Python
- Random module
- Dictionaries
- Functions
- Loops and conditional statements

## 📂 Project Structure

```text
Rock-Paper-Scissors/
│
├── main.py
├── README.md
└── .gitignore
```

## ▶️ How to Run

**Step 1:** Clone the repository.

```bash
git clone https://github.com/YOUR-USERNAME/Rock-Paper-Scissors.git
```

**Step 2:** Open the project folder.

```bash
cd Rock-Paper-Scissors
```

**Step 3:** Run the Python file.

```bash
python main.py
```

## 🎯 Game Rules

| Player | Computer | Result |
|---|---|---|
| Rock | Scissors | Player wins |
| Paper | Rock | Player wins |
| Scissors | Paper | Player wins |
| Same choices | Same choices | Tie |

- Rock beats Scissors.
- Paper beats Rock.
- Scissors beats Paper.
- The first player to win 3 decisive rounds wins.
- Ties do not count towards the score.

## 💻 Sample Game

```text
===== ROCK PAPER SCISSORS =====
Best of 5! First to 3 wins.

--- Round 1 ---
Choose Rock (r), Paper (p), or Scissors (s): r

You chose: rock
Computer chose: scissors
You win this round!

Current Score:
Player: 1
Computer: 0

--- Round 2 ---
Choose Rock (r), Paper (p), or Scissors (s): p

You chose: paper
Computer chose: scissors
Computer wins this round!

Current Score:
Player: 1
Computer: 1

--- Round 3 ---
Choose Rock (r), Paper (p), or Scissors (s): s

You chose: scissors
Computer chose: paper
You win this round!

Current Score:
Player: 2
Computer: 1

--- Round 4 ---
Choose Rock (r), Paper (p), or Scissors (s): r

You chose: rock
Computer chose: scissors
You win this round!

Current Score:
Player: 3
Computer: 1

===== GAME OVER =====
Congratulations! You won the game!

Final Score:
Player: 3
Computer: 1
```

## 📌 Learning Outcomes

- Understanding Python functions.
- Using dictionaries for game rules.
- Implementing random selection.
- Working with loops and conditions.
- Handling invalid inputs.
- Managing scores and game logic.

## 👩‍💻 Author

Zalak Patel

## 📜 License

This project is open-source and available for educational purposes.
