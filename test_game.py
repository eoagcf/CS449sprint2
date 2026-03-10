import unittest
from game import PegSolitaireGame
from board import Board


class TestPegSolitaireGame(unittest.TestCase):

    def test_english_board_center_is_empty(self):
        board = Board(7, "English")
        self.assertEqual(board.get_cell(3, 3), 0)

    def test_diamond_board_center_is_empty(self):
        board = Board(7, "Diamond")
        self.assertEqual(board.get_cell(3, 3), 0)

    def test_hexagon_board_center_is_empty(self):
        board = Board(7, "Hexagon")
        self.assertEqual(board.get_cell(3, 3), 0)

    def test_valid_horizontal_move(self):
        game = PegSolitaireGame(7, "English")
        result = game.make_move(3, 1, 3, 3)

        self.assertTrue(result)
        self.assertEqual(game.board.get_cell(3, 1), 0)
        self.assertEqual(game.board.get_cell(3, 2), 0)
        self.assertEqual(game.board.get_cell(3, 3), 1)

    def test_new_game_resets_selected_board_type(self):
        game = PegSolitaireGame(7, "Diamond")
        game.make_move(3, 1, 3, 3)
        game.new_game("Diamond")

        self.assertEqual(game.board.get_cell(3, 3), 0)


if __name__ == "__main__":
    unittest.main()