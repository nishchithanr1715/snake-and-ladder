import tkinter as tk
from tkinter import messagebox
import random

cell_size = 50

# Snakes and Ladders positions
snakes_ladders = {
    16: 6, 47: 26, 49: 11, 56: 53, 62: 19,
    64: 60, 87: 24, 93: 73, 95: 75, 98: 78,
    1: 38, 4: 14, 9: 31, 21: 42, 28: 84,
    36: 44, 51: 67, 71: 91, 80: 100
}

# Tkinter setup
root = tk.Tk()
root.title("Snake & Ladder Game 🎲")

canvas = tk.Canvas(root, width=500, height=500, bg="white")
canvas.pack(side="left")

# Draw board with alternating green-yellow colors
for row in range(10):
    for col in range(10):
        x1, y1 = col * cell_size, row * cell_size
        x2, y2 = x1 + cell_size, y1 + cell_size
        num = 100 - (row * 10 + (col if row % 2 == 0 else (9 - col)))

        # Alternate background colors (green-yellow)
        color = "lightgreen" if (row + col) % 2 == 0 else "yellow"

        canvas.create_rectangle(x1, y1, x2, y2, outline="black", fill=color)
        canvas.create_text(x1 + 25, y1 + 25, text=str(num), font=("Arial", 10))

# Function to get coordinates for a cell number
def get_coords(num):
    row = (num - 1) // 10
    col = (num - 1) % 10
    if row % 2 == 1:
        col = 9 - col
    x = col * cell_size + 25
    y = (9 - row) * cell_size + 25
    return x, y

# Draw snakes and ladders
for start, end in snakes_ladders.items():
    x1, y1 = get_coords(start)
    x2, y2 = get_coords(end)
    if end > start:
        canvas.create_line(x1, y1, x2, y2, fill="white", width=4)  # Ladder
    else:
        canvas.create_line(x1, y1, x2, y2, fill="gray", width=4)   # Snake

# Sidebar for info
sidebar = tk.Frame(root)
sidebar.pack(side="right", fill="y")

# --- NEW: Current player emoji box ---
current_emoji_label = tk.Label(
    sidebar, text="", font=("Arial", 30), width=4,
    relief="solid", bg="white", bd=4
)
current_emoji_label.pack(pady=5)

message_label = tk.Label(sidebar, text="Choose number of players (2-6)", font=("Arial", 12))
message_label.pack(pady=5)

dice_label = tk.Label(sidebar, text="Dice: -", font=("Arial", 12))
dice_label.pack(pady=5)

player_entry = tk.Spinbox(sidebar, from_=2, to=6, font=("Arial", 12))
player_entry.pack(pady=5)

# Emoji options
emoji_options = ["🐍", "🐢", "🐼", "🚀", "🌟", "🐧", "🐸", "🐯", "🦄", "😎"]

positions = []
emojis = []
token_texts = []
current_player = 0
num_players = 0
selecting_player = 0
emoji_buttons = []

# Fix button reference dictionary
btn_ref = {}

# Update token positions
def update_tokens():
    for t in token_texts:
        canvas.delete(t)
    token_texts.clear()

    position_groups = {}
    for i, pos in enumerate(positions):
        if pos not in position_groups:
            position_groups[pos] = []
        position_groups[pos].append(i)

    for pos, players in position_groups.items():
        x, y = get_coords(pos)
        if len(players) == 1:
            i = players[0]
            t = canvas.create_text(x, y, text=emojis[i], font=("Arial", 20))
            token_texts.append(t)
        else:
            for j, i in enumerate(players):
                offset = (j - (len(players)-1)/2) * 20
                t = canvas.create_text(x+offset, y, text=emojis[i], font=("Arial", 20))
                token_texts.append(t)

# Roll dice
def roll_dice():
    global current_player
    dice = random.randint(1, 6)
    dice_label.config(text=f"Dice: {dice}")

    # Move current player's token
    positions[current_player] += dice
    if positions[current_player] in snakes_ladders:
        positions[current_player] = snakes_ladders[positions[current_player]]

    if positions[current_player] >= 100:
        positions[current_player] = 100
        update_tokens()
        message_label.config(text=f"🎉  Player {emojis[current_player]} Wins! 🎉")
        current_emoji_label.config(text=emojis[current_player], bg="gold")  # Winner highlight
        roll_button.config(state="disabled")
        return

    update_tokens()

    # ✅ After rolling, NOW switch to next player
    current_player = (current_player + 1) % num_players

    # Update emoji box + message with green highlight
    current_emoji_label.config(text=emojis[current_player], bg="lightgreen")
    message_label.config(text=f"{emojis[current_player]} Player Turn")

# Select emoji for players
def select_emoji(emoji, button):
    global selecting_player
    emojis.append(emoji)
    button.config(state="disabled")  # disable chosen emoji
    selecting_player += 1

    if selecting_player >= num_players:
        for b in emoji_buttons:
            b.pack_forget()
        update_tokens()
        current_emoji_label.config(text=emojis[current_player], bg="lightgreen")  # First player starts
        message_label.config(text=f"{emojis[current_player]}'s Turn")
        roll_button.config(state="normal")
    else:
        message_label.config(text=f"Player {selecting_player+1}, choose your emoji")

# Start game
def start_game():
    global num_players, positions, emojis, current_player, selecting_player
    num_players = int(player_entry.get())
    positions = [1] * num_players
    emojis = []
    current_player = 0
    selecting_player = 0

    message_label.config(text=f"Player 1, choose your emoji")
    player_entry.pack_forget()
    start_button.pack_forget()

    # Clear emoji_buttons to avoid duplicates
    emoji_buttons.clear()

    for emoji in emoji_options:
        btn = tk.Button(sidebar, text=emoji, font=("Arial", 20),
                        command=lambda e=emoji, b=None: select_emoji(e, btn_ref[e]))
        btn_ref[emoji] = btn
        btn.pack(pady=2)
        emoji_buttons.append(btn)

# Buttons
start_button = tk.Button(sidebar, text="Start Game ✅", font=("Arial", 12), command=start_game)
start_button.pack(pady=10)

roll_button = tk.Button(sidebar, text="Roll Dice 🎲", font=("Arial", 12), command=roll_dice, state="disabled")
roll_button.pack(pady=10)

root.mainloop()
