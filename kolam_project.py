import tkinter as tk
from tkinter import messagebox

def check_winner():
    # Winning positions
    wins = [[0,1,2], [3,4,5], [6,7,8],
            [0,3,6], [1,4,7], [2,5,8],
            [0,4,8], [2,4,6]]

    for combo in wins:
        a, b, c = combo
        if buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"] != "":
            for i in combo:
                buttons[i].config(bg="lightgreen")
            messagebox.showinfo("Game Over", f"Player {buttons[a]['text']} wins!")
            root.quit()
            return

def click(index):
    if buttons[index]["text"] == "":
        buttons[index]["text"] = current[0]
        check_winner()
        current[0] = "O" if current[0] == "X" else "X"
        label.config(text=f"Player {current[0]}'s turn")

root = tk.Tk()
root.title("Tic-Tac-Toe")

# Track current player using a list (mutable in nested fn)
current = ["X"]

# Create buttons
buttons = [tk.Button(root, text="", font=("normal", 25), width=6, height=2,
                     command=lambda i=i: click(i)) for i in range(9)]

for i, b in enumerate(buttons):
    b.grid(row=i//3, column=i%3)

# Label for turns
label = tk.Label(root, text=f"Player {current[0]}'s turn", font=("normal", 16))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()
