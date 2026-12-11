import json
import random
from tkinter import END, Button, Entry, Frame, Label, Tk, messagebox

CARD_FILE = "cards.json"
current_question = ""
current_answer = ""
score = 0


def add_card():
    q = entry_q.get().strip().title()
    a = entry_a.get().strip().title()

    if len(q) == 0 or len(a) == 0:
        messagebox.showwarning(
            title="Missing Data",
            message="Please enter both the answer and the question!",
        )
        return

    new_date = {q: a}

    try:
        with open(CARD_FILE, mode="r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        with open(CARD_FILE, mode="w", encoding="utf-8") as file:
            json.dump(new_date, file, ensure_ascii=False, indent=4)

    else:
        data.update(new_date)
        with open(CARD_FILE, mode="w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    entry_q.delete(0, END)
    entry_a.delete(0, END)
    messagebox.showinfo(title="SAVED", message=f"Saved card {q} successfully!")


def next_card():
    global current_question, current_answer
    try:
        with open(CARD_FILE, mode="r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showwarning(
            title="No Cards", message="No flashcards found! Add a card first."
        )
    else:
        question_list = list(data.keys())
        current_question = random.choice(question_list)
        current_answer = data[current_question]
        card_label.config(text=f"What is the answer for: {current_question} ?")
        user_ansewr.delete(0, END)


def check_answer():
    global score
    try:
        if not current_answer:
            messagebox.showinfo(
                title="No Q", message="Please Click 'New Question' first"
            )
            return
        user_guess = user_ansewr.get().strip().title()
        if user_guess == current_answer:
            card_label.config(text="Correct answer")
            score += 1
            score_label.config(text=f"Score : {score}")

        else:
            card_label.config(
                text=f"Wrong answer! The correct answer : {current_answer}."
            )
        if len(user_guess) == 0:
            card_label.config(text="Please enter your answer.")
            messagebox.showwarning(
                title="Missing answer", message="Please enter your answer."
            )
            return
    except Exception as e:
        messagebox.showerror(title=f"Something went wrong {e}")


# --- Dark Mode Soft Palette ---
BG_DARK = "#12161F"
FRAME_SOFT_DARK = "#1B2230"
FRAME_BORDER = "#2A3448"
INPUT_DARK = "#252E40"
TEXT_LIGHT = "#E6EDF7"
TEXT_MUTED = "#9AA7BD"
SAVE_BG = "#2563EB"
CHECK_BG = "#16A34A"
NEXT_BG = "#4F46E5"
SCORE_BG = "#232F47"
SCORE_FG = "#93C5FD"

window = Tk()
window.title("Smart Flashcards App")
window.geometry("650x670")
window.config(bg=BG_DARK, padx=22, pady=16)

# --- Section 1 Frame (Add Card) ---
add_frame = Frame(
    window,
    bg=FRAME_SOFT_DARK,
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
    padx=20,
    pady=14,
)
add_frame.pack(fill="x", pady=(0, 8))

section1_label = Label(
    add_frame,
    text="Add a new Flashcard",
    font=("Arial", 18, "bold"),
    bg=FRAME_SOFT_DARK,
    fg=TEXT_LIGHT,
)
section1_label.pack(pady=(2, 8))

section1_q = Label(
    add_frame,
    text="Question or English word",
    font=("Arial", 13, "bold"),
    bg=FRAME_SOFT_DARK,
    fg=TEXT_MUTED,
)
section1_q.pack()

entry_q = Entry(
    add_frame,
    width=32,
    font=("Arial", 14),
    bg=INPUT_DARK,
    fg=TEXT_LIGHT,
    insertbackground=TEXT_LIGHT,
    relief="flat",
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
)
entry_q.pack(pady=(4, 8), ipady=4)


section1_a = Label(
    add_frame,
    text="Correct answer or meaning",
    font=("Arial", 13, "bold"),
    bg=FRAME_SOFT_DARK,
    fg=TEXT_MUTED,
)
section1_a.pack()

entry_a = Entry(
    add_frame,
    width=32,
    font=("Arial", 14),
    bg=INPUT_DARK,
    fg=TEXT_LIGHT,
    insertbackground=TEXT_LIGHT,
    relief="flat",
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
)
entry_a.pack(pady=(4, 10), ipady=4)

save_button = Button(
    add_frame,
    text="Save Flashcard",
    font=("Arial", 14, "bold"),
    bg=SAVE_BG,
    fg="#FFFFFF",
    activebackground="#1D4ED8",
    activeforeground="#FFFFFF",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=6,
    command=add_card,
)
save_button.pack(pady=(2, 4))

devider = Label(
    window,
    text="──────────────────────────────────────────────────",
    font=("Arial", 11),
    bg=BG_DARK,
    fg=FRAME_BORDER,
)
devider.pack(pady=4)

# --- Section 2 Frame (Quiz / Practice) ---
quiz_frame = Frame(
    window,
    bg=FRAME_SOFT_DARK,
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
    padx=20,
    pady=14,
)
quiz_frame.pack(fill="x", pady=(4, 0))

score_label = Label(
    quiz_frame,
    text=f"Score = 0",
    font=("Arial", 16, "bold"),
    bg=SCORE_BG,
    fg=SCORE_FG,
    padx=16,
    pady=4,
)
score_label.pack(pady=(2, 8))

card_label = Label(
    quiz_frame,
    text="Click 'New Question' to start",
    font=("Arial", 15, "bold"),
    bg=INPUT_DARK,
    fg=TEXT_LIGHT,
    wraplength=540,
    padx=14,
    pady=12,
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
)
card_label.pack(fill="x", pady=(0, 10))

user_ansewr = Entry(
    quiz_frame,
    width=40,
    font=("Arial", 14),
    bg=INPUT_DARK,
    fg=TEXT_LIGHT,
    insertbackground=TEXT_LIGHT,
    relief="flat",
    highlightbackground=FRAME_BORDER,
    highlightthickness=1,
)
user_ansewr.pack(pady=(0, 10), ipady=4)


check_button = Button(
    quiz_frame,
    text="Check Answer",
    font=("Arial", 14, "bold"),
    bg=CHECK_BG,
    fg="#FFFFFF",
    activebackground="#15803D",
    activeforeground="#FFFFFF",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=6,
    command=check_answer,
)
check_button.pack(pady=(2, 6))

new_q = Button(
    quiz_frame,
    text="New Question",
    font=("Arial", 14, "bold"),
    bg=NEXT_BG,
    fg="#FFFFFF",
    activebackground="#4338CA",
    activeforeground="#FFFFFF",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=6,
    command=next_card,
)
new_q.pack(pady=(0, 2))

window.mainloop()
