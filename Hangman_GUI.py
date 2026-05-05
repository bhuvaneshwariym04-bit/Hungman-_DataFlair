import tkinter as tk
from tkinter import messagebox
import random

# Initializing the main window
root = tk.Tk()
root.title("Hangman Game - DataFlair")
root.geometry("600x400")

# Sample word list (You can link this to your existing words.txt)
words = ["PYTHON", "JAVA", "KOTLIN", "REACT", "NODE"]
target_word = random.choice(words).upper()
guessed_letters = []
attempts_left = 6

# GUI Elements
word_display = tk.Label(root, text="_ " * len(target_word), font=("Helvetica", 30))
word_display.pack(pady=20)

status_label = tk.Label(root, text=f"Attempts left: {attempts_left}", font=("Helvetica", 12))
status_label.pack()

def handle_guess(letter):
    global attempts_left
    if letter in guessed_letters:
        return
    
    guessed_letters.append(letter)
    
    if letter in target_word:
        # Update the displayed word
        current_display = [l if l in guessed_letters else "_" for l in target_word]
        word_display.config(text=" ".join(current_display))
        
        if "_" not in current_display:
            messagebox.showinfo("Hangman", "Congratulations! You won!")
            root.destroy()
    else:
        attempts_left -= 1
        status_label.config(text=f"Attempts left: {attempts_left}")
        if attempts_left == 0:
            messagebox.showwarning("Hangman", f"Game Over! The word was {target_word}")
            root.destroy()

# Creating alphabet buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i, char in enumerate(alphabet):
    btn = tk.Button(btn_frame, text=char, width=4, command=lambda c=char: handle_guess(c))
    btn.grid(row=i//9, column=i%9)

root.mainloop()