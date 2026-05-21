import random
import tkinter as tk

choices = ["Rock", "Paper", "Scissors"]
scores = {"Player": 0, "Computer": 0, "Ties": 0}


def get_computer_choice():
	return random.choice(choices)


def decide_winner(player, comp):
	if player == comp:
		return "Tie"
	wins = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
	if wins[player] == comp:
		return "Player"
	return "Computer"


def play(player_choice):
	comp = get_computer_choice()
	result = decide_winner(player_choice, comp)
	if result == "Player":
		scores["Player"] += 1
		res_text = f"You win! {player_choice} beats {comp}."
	elif result == "Computer":
		scores["Computer"] += 1
		res_text = f"You lose! {comp} beats {player_choice}."
	else:
		scores["Ties"] += 1
		res_text = f"It's a tie! Both chose {player_choice}."
	update_labels(player_choice, comp, res_text)


def update_labels(player_choice, comp_choice, res_text):
	player_label.config(text=f"Player: {player_choice}")
	comp_label.config(text=f"Computer: {comp_choice}")
	result_label.config(text=res_text)
	score_label.config(
		text=(f"Score — You: {scores['Player']}  Computer: {scores['Computer']}  "
			  f"Ties: {scores['Ties']}")
	)


def reset():
	scores["Player"] = 0
	scores["Computer"] = 0
	scores["Ties"] = 0
	player_label.config(text="Player: -")
	comp_label.config(text="Computer: -")
	result_label.config(text="Make your move!")
	score_label.config(text="Score — You: 0  Computer: 0  Ties: 0")


def on_key(event):
	key = event.char.lower()
	mapping = {"r": "Rock", "p": "Paper", "s": "Scissors"}
	if key in mapping:
		play(mapping[key])


# --- GUI Setup ---
root = tk.Tk()
root.title("Rock Paper Scissors")
root.resizable(False, False)

frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

player_label = tk.Label(frame, text="Player: -", font=("Helvetica", 12))
player_label.grid(row=0, column=0)
comp_label = tk.Label(frame, text="Computer: -", font=("Helvetica", 12))
comp_label.grid(row=0, column=1)

result_label = tk.Label(frame, text="Make your move!", font=("Helvetica", 14))
result_label.grid(row=1, column=0, columnspan=2, pady=10)

btn_frame = tk.Frame(frame)
btn_frame.grid(row=2, column=0, columnspan=2)

for i, choice in enumerate(choices):
	b = tk.Button(btn_frame, text=choice, width=10, command=lambda c=choice: play(c))
	b.grid(row=0, column=i, padx=5)

reset_btn = tk.Button(frame, text="Reset", command=reset)
reset_btn.grid(row=3, column=0, columnspan=2, pady=10)

score_label = tk.Label(frame, text="Score — You: 0  Computer: 0  Ties: 0", font=("Helvetica", 12))
score_label.grid(row=4, column=0, columnspan=2)

root.bind("<Key>", on_key)

if __name__ == "__main__":
	root.mainloop()

