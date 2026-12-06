"""
Python Quiz Game
-----------------
A simple GUI-based multiple-choice quiz built with Tkinter (Python's
built-in GUI library, so there is nothing to pip install).

Run with:
    python quiz_game.py
"""

import json
import random
import tkinter as tk
from tkinter import font as tkfont
from pathlib import Path

QUESTIONS_FILE = Path(__file__).parent / "questions.json"


def load_questions(path: Path):
    """Load the question bank from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["questions"]


class QuizApp(tk.Tk):
    def __init__(self, questions):
        super().__init__()
        self.title("Python Quiz Game")
        self.geometry("600x480")
        self.resizable(False, False)
        self.configure(bg="#1e1e2f")

        self.questions = list(questions)
        random.shuffle(self.questions)
        self.current_index = 0
        self.score = 0
        self.answered = False

        self.header_font = tkfont.Font(family="Helvetica", size=14, weight="bold")
        self.question_font = tkfont.Font(family="Helvetica", size=16, weight="bold")
        self.option_font = tkfont.Font(family="Helvetica", size=12)

        self._build_widgets()
        self._show_question()

    # ---------- UI construction ----------

    def _build_widgets(self):
        self.progress_label = tk.Label(
            self, text="", font=self.header_font, bg="#1e1e2f", fg="#9aa0c3"
        )
        self.progress_label.pack(pady=(20, 5))

        self.score_label = tk.Label(
            self, text="Score: 0", font=self.header_font, bg="#1e1e2f", fg="#9aa0c3"
        )
        self.score_label.pack(pady=(0, 15))

        self.question_label = tk.Label(
            self,
            text="",
            font=self.question_font,
            bg="#1e1e2f",
            fg="#ffffff",
            wraplength=520,
            justify="center",
        )
        self.question_label.pack(pady=(0, 25), padx=20)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self,
                text="",
                font=self.option_font,
                bg="#2d2d44",
                fg="#ffffff",
                activebackground="#3d3d5c",
                activeforeground="#ffffff",
                relief="flat",
                width=45,
                wraplength=480,
                justify="center",
                command=lambda i=i: self._select_answer(i),
            )
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        self.feedback_label = tk.Label(
            self, text="", font=self.option_font, bg="#1e1e2f", fg="#ffffff"
        )
        self.feedback_label.pack(pady=(15, 5))

        self.next_button = tk.Button(
            self,
            text="Next",
            font=self.option_font,
            bg="#4caf50",
            fg="#ffffff",
            relief="flat",
            width=12,
            command=self._next_question,
        )
        self.next_button.pack(pady=10)
        self.next_button.pack_forget()

    # ---------- Quiz flow ----------

    def _show_question(self):
        self.answered = False
        self.feedback_label.config(text="")
        self.next_button.pack_forget()

        q = self.questions[self.current_index]
        total = len(self.questions)
        self.progress_label.config(text=f"Question {self.current_index + 1} of {total}")
        self.question_label.config(text=q["question"])

        for btn, option in zip(self.option_buttons, q["options"]):
            btn.config(text=option, state="normal", bg="#2d2d44")

    def _select_answer(self, index: int):
        if self.answered:
            return
        self.answered = True

        q = self.questions[self.current_index]
        correct_index = q["answer"]

        for i, btn in enumerate(self.option_buttons):
            btn.config(state="disabled")
            if i == correct_index:
                btn.config(bg="#4caf50")
            elif i == index:
                btn.config(bg="#e05263")

        if index == correct_index:
            self.score += 1
            self.feedback_label.config(text="Correct!", fg="#4caf50")
        else:
            self.feedback_label.config(text="Incorrect.", fg="#e05263")

        self.score_label.config(text=f"Score: {self.score}")

        is_last = self.current_index == len(self.questions) - 1
        self.next_button.config(text="See Results" if is_last else "Next")
        self.next_button.pack(pady=10)

    def _next_question(self):
        self.current_index += 1
        if self.current_index < len(self.questions):
            self._show_question()
        else:
            self._show_results()

    def _show_results(self):
        for widget in self.winfo_children():
            widget.destroy()

        total = len(self.questions)
        percent = round((self.score / total) * 100)

        tk.Label(
            self, text="Quiz Complete!", font=self.question_font,
            bg="#1e1e2f", fg="#ffffff",
        ).pack(pady=(70, 10))

        tk.Label(
            self, text=f"You scored {self.score} / {total} ({percent}%)",
            font=self.header_font, bg="#1e1e2f", fg="#9aa0c3",
        ).pack(pady=(0, 35))

        tk.Button(
            self, text="Play Again", font=self.option_font,
            bg="#4caf50", fg="#ffffff", relief="flat", width=15,
            command=self._restart,
        ).pack(pady=5)

        tk.Button(
            self, text="Quit", font=self.option_font,
            bg="#e05263", fg="#ffffff", relief="flat", width=15,
            command=self.destroy,
        ).pack(pady=5)

    def _restart(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.current_index = 0
        self.score = 0
        random.shuffle(self.questions)
        self._build_widgets()
        self._show_question()


def main():
    questions = load_questions(QUESTIONS_FILE)
    app = QuizApp(questions)
    app.mainloop()


if __name__ == "__main__":
    main()
