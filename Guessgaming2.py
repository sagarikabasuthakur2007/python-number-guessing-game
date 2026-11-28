import tkinter as tk
import random

# Generate secret number
number = random.randint(1, 100)
attempts = 0

# Create window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x450")
root.config(bg="#202040")
root.resizable(False, False)

# Game title
title = tk.Label(
    root,
    text="NUMBER GUESSING GAME",
    font=("Arial", 20, "bold"),
    bg="#202040",
    fg="white"
)
title.pack(pady=25)

# Instruction
instruction = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 12),
    bg="#202040",
    fg="white"
)
instruction.pack(pady=10)

# Input box
entry = tk.Entry(
    root,
    font=("Arial", 18),
    justify="center",
    width=15
)
entry.pack(pady=15)
entry.focus()

# Result message
result = tk.Label(
    root,
    text="Good Luck!",
    font=("Arial", 14, "bold"),
    bg="#202040",
    fg="yellow"
)
result.pack(pady=15)

# Attempts label
attempt_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 12),
    bg="#202040",
    fg="white"
)
attempt_label.pack(pady=5)


# Check guess function
def check_guess():
    global attempts

    try:
        guess = int(entry.get())

        if guess < 1 or guess > 100:
            result.config(text="Enter a number from 1 to 100!")
            return

        attempts += 1
        attempt_label.config(text=f"Attempts: {attempts}")

        if guess == number:
            result.config(
                text="Congratulations! You Win!",
                fg="lightgreen"
            )
            guess_button.config(state="disabled")

        elif guess > number:
            result.config(text="Too High! Try Again", fg="orange")

        else:
            result.config(text="Too Low! Try Again", fg="orange")

        entry.delete(0, tk.END)

    except ValueError:
        result.config(text="Please enter a valid number!", fg="red")


# Guess button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Arial", 14, "bold"),
    bg="#5B5FEF",
    fg="white",
    width=12,
    command=check_guess
)
guess_button.pack(pady=10)


# Restart function
def restart_game():
    global number, attempts

    number = random.randint(1, 100)
    attempts = 0

    entry.delete(0, tk.END)
    result.config(text="New Game! Good Luck!", fg="yellow")
    attempt_label.config(text="Attempts: 0")
    guess_button.config(state="normal")
    entry.focus()


# Play again button
restart_button = tk.Button(
    root,
    text="PLAY AGAIN",
    font=("Arial", 11, "bold"),
    bg="#16A085",
    fg="white",
    command=restart_game
)
restart_button.pack(pady=10)

# Press Enter to guess
root.bind("<Return>", lambda event: check_guess())

# Run application
root.mainloop()