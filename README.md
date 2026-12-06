# Python Quiz Game

A simple, clean multiple-choice quiz game built with Python's built-in `tkinter` GUI library — no external dependencies required.

## Features

- GUI-based multiple choice quiz (not a terminal app)
- Instant visual feedback — correct answers turn green, wrong answers turn red
- Live score tracking
- Progress indicator ("Question X of N")
- Questions shuffled on every run
- Final results screen with percentage score
- "Play Again" button to restart instantly
- Questions stored separately in `questions.json` — add, remove, or edit questions without touching the code

## Tech Stack

- **Python 3** (standard library only)
- **Tkinter** for the GUI
- **JSON** for the question bank

## Project Structure

```
quiz-game/
├── quiz_game.py      # Main application
├── questions.json    # Question bank — edit this to add your own questions
├── README.md
├── LICENSE
└── .gitignore
```

## How to Run

Requires Python 3.9+ (Tkinter ships with most standard Python installs; on some Linux distros you may need `sudo apt install python3-tk`).

```bash
git clone https://github.com/<your-username>/quiz-game.git
cd quiz-game
python quiz_game.py
```

No `pip install` needed.

## Customizing the Questions

Open `questions.json` and add entries in this format:

```json
{
  "question": "Your question here?",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": 1
}
```

`"answer"` is the zero-based index of the correct option (`1` = Option B above).

## Possible Improvements

- Per-question timer
- Difficulty levels / categories
- Local high-score tracking
- Light/dark theme toggle

## License

MIT — see [LICENSE](LICENSE).
