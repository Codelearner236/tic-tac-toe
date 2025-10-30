import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):  # ✅ Fixed __init__
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x470")
        self.root.resizable(False, False)
        self.root.configure(bg="#222831")

        # --- Game Variables ---
        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        # --- Color Scheme ---
        self.COLOR_BG = "#222831"
        self.COLOR_BTN = "#393E46"
        self.COLOR_TEXT = "#EEEEEE"
        self.COLOR_X = "#00ADB5"
        self.COLOR_O = "#FF5722"
        self.COLOR_HIGHLIGHT = "#00FFB3"

        # --- Build UI ---
        self.create_widgets()

    # ----------------------------------------------------------------
    # UI Setup
    # ----------------------------------------------------------------
    def create_widgets(self):
        # Title
        tk.Label(
            self.root,
            text="Tic Tac Toe",
            font=("Helvetica", 22, "bold"),
            bg=self.COLOR_BG,
            fg=self.COLOR_HIGHLIGHT
        ).pack(pady=10)

        # Status Label
        self.label_status = tk.Label(
            self.root,
            text=f"Player {self.current_player}'s Turn",
            font=("Helvetica", 14),
            bg=self.COLOR_BG,
            fg=self.COLOR_TEXT
        )
        self.label_status.pack(pady=5)

        # Game Board Frame
        frame = tk.Frame(self.root, bg=self.COLOR_BG)
        frame.pack()

        # Create 3x3 Grid of Buttons
        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    frame,
                    text="",
                    font=("Helvetica", 24, "bold"),
                    width=5,
                    height=2,
                    bg=self.COLOR_BTN,
                    fg=self.COLOR_TEXT,
                    activebackground="#00ADB5",
                    command=lambda r=i, c=j: self.on_click(r, c)
                )
                btn.grid(row=i, column=j, padx=8, pady=8)
                self.buttons[i][j] = btn

        # Reset Button
        tk.Button(
            self.root,
            text="🔄 Reset Game",
            font=("Helvetica", 12, "bold"),
            bg="#00ADB5",
            fg="#222831",
            width=15,
            command=self.reset_game
        ).pack(pady=20)

        # Footer
        tk.Label(
            self.root,
            text="Created by Bitan Karmakar",
            font=("Helvetica", 9),
            bg=self.COLOR_BG,
            fg="#888"
        ).pack(side="bottom", pady=5)

    # ----------------------------------------------------------------
    # Game Logic
    # ----------------------------------------------------------------
    def on_click(self, row, col):
        btn = self.buttons[row][col]

        # Ignore already clicked buttons
        if btn["text"] != "":
            return

        # Update button text and color
        btn["text"] = self.current_player
        btn["fg"] = self.COLOR_X if self.current_player == "X" else self.COLOR_O

        if self.check_winner():
            self.label_status.config(
                text=f"🏆 Player {self.current_player} Wins!",
                fg=self.COLOR_HIGHLIGHT
            )
            self.disable_all_buttons()
            messagebox.showinfo("Game Over", f"Player {self.current_player} Wins!")
        elif self.check_draw():
            self.label_status.config(text="🤝 It's a Draw!", fg="#FFD369")
            messagebox.showinfo("Game Over", "It's a Draw!")
        else:
            # Switch player
            self.current_player = "O" if self.current_player == "X" else "X"
            self.label_status.config(
                text=f"Player {self.current_player}'s Turn",
                fg=self.COLOR_TEXT
            )

    def check_winner(self):
        for i in range(3):
            # Row Check
            if self.same(self.buttons[i][0], self.buttons[i][1], self.buttons[i][2]):
                self.highlight(self.buttons[i][0], self.buttons[i][1], self.buttons[i][2])
                return True
            # Column Check
            if self.same(self.buttons[0][i], self.buttons[1][i], self.buttons[2][i]):
                self.highlight(self.buttons[0][i], self.buttons[1][i], self.buttons[2][i])
                return True

        # Diagonals
        if self.same(self.buttons[0][0], self.buttons[1][1], self.buttons[2][2]):
            self.highlight(self.buttons[0][0], self.buttons[1][1], self.buttons[2][2])
            return True
        if self.same(self.buttons[0][2], self.buttons[1][1], self.buttons[2][0]):
            self.highlight(self.buttons[0][2], self.buttons[1][1], self.buttons[2][0])
            return True

        return False

    def same(self, b1, b2, b3):
        """Helper: check if all 3 buttons have same text (non-empty)."""
        return b1["text"] == b2["text"] == b3["text"] != ""

    def highlight(self, *buttons):
        """Highlight winning cells."""
        for b in buttons:
            b.config(bg=self.COLOR_HIGHLIGHT)

    def check_draw(self):
        """Return True if all buttons filled and no winner."""
        for row in self.buttons:
            for b in row:
                if b["text"] == "":
                    return False
        return True

    def disable_all_buttons(self):
        for row in self.buttons:
            for b in row:
                b.config(state="disabled")

    def reset_game(self):
        """Restart the game board."""
        self.current_player = "X"
        self.label_status.config(
            text=f"Player {self.current_player}'s Turn",
            fg=self.COLOR_TEXT
        )
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(
                    text="", state="normal", bg=self.COLOR_BTN
                )


# ----------------------------------------------------------------
# Run Game
# ----------------------------------------------------------------
if __name__ == "__main__":  # ✅ Fixed main block
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
