
# Python Quiz Game

A simple, clean multiple-choice quiz game built with Python's built-in `tkinter` GUI library — no external dependencies required.

## Application Preview

![Quiz Game Visual](Quiz%20Game%20Visual.png)

## Features

- GUI-based multiple-choice quiz (not a terminal app)
- Instant visual feedback — correct answers turn green, wrong answers turn red
- Live score tracking
- Progress indicator ("Question X of N")
- Questions shuffled on every run
- Final results screen with percentage score
- "Play Again" button to restart instantly
- Questions stored separately in `questions.json` — add, remove, or edit questions without touching the code

## Tech Stack

- **Python 3** — standard library
- **Tkinter** — graphical user interface
- **JSON** — question bank storage

## Project Structure

```text
quiz-game/
├── quiz_game.py      # Main application
├── questions.json    # Question bank
├── README.md
├── LICENSE
└── .gitignore
```

## How to Run

Requires Python 3.9+.

Tkinter is included with most standard Python installations. On some Linux distributions, you may need to install it separately:

```bash
sudo apt install python3-tk
```

### 1. Clone the repository

```bash
git clone https://github.com/Abdullah-Sajid-07/Quiz-Game.git
```

### 2. Open the project folder

```bash
cd Quiz-Game
```

### 3. Run the application

```bash
python quiz_game.py
```

No `pip install` required.

## Customizing the Questions

Open `questions.json` and add entries using this format:

```json
{
  "question": "Your question here?",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": 1
}
```

The `answer` field represents the zero-based index of the correct option (`1` means Option B).

## Possible Improvements

- Per-question timer
- Difficulty levels and categories
- Local high-score tracking
- Light/dark theme toggle

## License

MIT License — see [LICENSE](LICENSE).
