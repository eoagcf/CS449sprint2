from board import Board


class PegSolitaireGame:
    def __init__(self, size=7, board_type="English"):
        self.size = size
        self.board_type = board_type
        self.board = Board(size, board_type)

    def new_game(self, board_type=None):
        if board_type is not None:
            self.board_type = board_type
        self.board = Board(self.size, self.board_type)

    def is_valid_move(self, r1, c1, r2, c2):
        mid_r = (r1 + r2) // 2
        mid_c = (c1 + c2) // 2

        if self.board.get_cell(r1, c1) != 1:
            return False

        if self.board.get_cell(r2, c2) != 0:
            return False

        if self.board.get_cell(mid_r, mid_c) != 1:
            return False

        if abs(r1 - r2) == 2 and c1 == c2:
            return True

        if abs(c1 - c2) == 2 and r1 == r2:
            return True

        return False

    def make_move(self, r1, c1, r2, c2):
        if not self.is_valid_move(r1, c1, r2, c2):
            return False

        mid_r = (r1 + r2) // 2
        mid_c = (c1 + c2) // 2

        self.board.set_cell(r1, c1, 0)
        self.board.set_cell(mid_r, mid_c, 0)
        self.board.set_cell(r2, c2, 1)

        return True