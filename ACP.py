import random
from tkinter import *
root = Tk()
root.geometry("300x300")
root.title("Rock Paper Scissors")
def determine_winner(player_choice):
    moves = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(moves) 
    
    if player_choice == computer_choice:
        result = "Tie!"
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!" #
    else:
        result = "Computer Wins!" 
    result_label.config(text=f"{player_choice} vs {computer_choice}\n{result}")
Label(root, text="Select Move", font=("Arial", 12)).pack(pady=10)
result_label = Label(root, text="", font=("Arial", 10, "bold"))
result_label.pack(pady=10)
frame = Frame(root)
frame.pack()
Button(frame, text="Rock", width=8, command=lambda: determine_winner("Rock")).pack(side=LEFT)
Button(frame, text="Paper", width=8, command=lambda: determine_winner("Paper")).pack(side=LEFT)
Button(frame, text="Scissors", width=8, command=lambda: determine_winner("Scissors")).pack(side=LEFT)
root.mainloop() 

