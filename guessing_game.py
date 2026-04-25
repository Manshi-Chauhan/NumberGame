


import tkinter as tk
import random

# Generate random number
secret_number = random.randint(1, 100)
attempts = 0

# Function to check guess
def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        attempts += 1

        if guess < 1 or guess > 100:
            result_label.config(text="⚠️ Enter number between 1 and 100")
        elif guess < secret_number:
            result_label.config(text="📉 Too Low! Try Higher")
        elif guess > secret_number:
            result_label.config(text="📈 Too High! Try Lower")
        else:
            result_label.config(
                text=f"🎉 Correct! Attempts: {attempts}"
            )
            guess_button.config(state="disabled")

    except ValueError:
        result_label.config(text="❌ Enter a valid number")

# Function to restart game
def restart_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    entry.delete(0, tk.END)
    result_label.config(text="Game Restarted! Start guessing 😊")
    guess_button.config(state="normal")

# Create window
root = tk.Tk()
root.title("Number Guessing Game 🎮")
root.geometry("350x250")
root.resizable(False, False)

# Heading
title_label = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 14))
title_label.pack(pady=10)

# Entry box
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

# Guess button
guess_button = tk.Button(root, text="Guess", command=check_guess)
guess_button.pack(pady=5)

# Result label
result_label = tk.Label(root, text="Start guessing...", font=("Arial", 11))
result_label.pack(pady=10)

# Restart button
restart_button = tk.Button(root, text="Restart Game", command=restart_game)
restart_button.pack(pady=5)

# Run app
root.mainloop()