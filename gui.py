import tkinter as tk
from game import PegSolitaireGame


class PegSolitaireGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Peg Solitaire")

        self.board_type_var = tk.StringVar(value="English")
        self.game = PegSolitaireGame(7, self.board_type_var.get())
        self.selected_peg = None

        self.status_label = tk.Label(
            self.root,
            text="Click a peg, then click an empty hole."
        )
        self.status_label.grid(row=0, column=0, columnspan=10, pady=10)

        self.board_type_menu = tk.OptionMenu(
            self.root,
            self.board_type_var,
            "English",
            "Diamond",
            "Hexagon"
        )
        self.board_type_menu.grid(row=1, column=0, columnspan=10, pady=5)

        self.board_frame = tk.Frame(self.root)
        self.board_frame.grid(row=2, column=0, columnspan=10)

        self.new_game_button = tk.Button(
            self.root,
            text="New Game",
            command=self.start_new_game
        )
        self.new_game_button.grid(row=3, column=0, columnspan=10, pady=10)

        self.draw_board()

    def start_new_game(self):
        board_type = self.board_type_var.get()
        self.game = PegSolitaireGame(7, board_type)
        self.selected_peg = None
        self.status_label.config(text=f"New {board_type} game started.")
        self.draw_board()

    def draw_board(self):
        for widget in self.board_frame.winfo_children():
            widget.destroy()

        for r in range(self.game.board.size):
            for c in range(self.game.board.size):
                value = self.game.board.get_cell(r, c)

                if value == -1:
                    label = tk.Label(self.board_frame, text=" ", width=4, height=2)
                    label.grid(row=r, column=c, padx=1, pady=1)
                else:
                    text = "●" if value == 1 else "○"

                    button = tk.Button(
                        self.board_frame,
                        text=text,
                        width=4,
                        height=2,
                        command=lambda row=r, col=c: self.handle_click(row, col)
                    )
                    button.grid(row=r, column=c, padx=1, pady=1)

    def handle_click(self, row, col):
        value = self.game.board.get_cell(row, col)

        if self.selected_peg is None:
            if value == 1:
                self.selected_peg = (row, col)
                self.status_label.config(
                    text=f"Selected peg at ({row}, {col}). Now choose destination."
                )
            else:
                self.status_label.config(text="Please select a peg first.")
        else:
            from_row, from_col = self.selected_peg
            moved = self.game.make_move(from_row, from_col, row, col)

            if moved:
                self.status_label.config(
                    text=f"Moved peg from ({from_row}, {from_col}) to ({row}, {col})."
                )
            else:
                self.status_label.config(text="Invalid move. Try again.")

            self.selected_peg = None
            self.draw_board()