'''Write a Python Program to create an application to play a rock paper scissor game between a user 
and the computer, using the Python Tkinter Library'''


import tkinter as tk
import random

# Core game logic function
def play(user_choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)
    
    # Determine the winner
    if user_choice == computer_choice:
        result = f"It's a Tie!\nComputer also chose {computer_choice}."
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result = f"You Win!\n{user_choice} beats {computer_choice}."
    else:
        result = f"You Lose!\n{computer_choice} beats {user_choice}."
    
    # Update the result label
    label_result.config(text=result)

# Initialize the main window
root = tk.Tk()
root.title("Lenght Converter App") # Title set as requested
root.geometry("400x400") # Fixed window size

# UI Elements
title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold"), pady=20)
title_label.pack()

instructions = tk.Label(root, text="Click a button to make your move:", font=("Arial", 10))
instructions.pack(pady=10)

# Buttons for User Input
tk.Button(root, text="Rock", width=15, bg="lightgrey", command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=15, bg="lightgrey", command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=15, bg="lightgrey", command=lambda: play("Scissors")).pack(pady=5)

# Label to display game results
label_result = tk.Label(root, text="", font=("Arial", 12, "italic"), fg="blue", pady=30)
label_result.pack()

# Run the application
root.mainloop()
