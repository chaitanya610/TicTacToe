import unittest

from src.board import Board
from src.move import Move
from src.symbol_1 import Symbol

class BoardTests(unittest.TestCase):
    board: Board = None
    def setUp(self) -> None:
        self.board = Board(3)

    def test_is_position_empty(self):
        self.assertTrue(self.board.is_position_empty(Move(0, 0)))
        self.board.place_move(Move(0, 0), Symbol.X)
        self.assertFalse(self.board.is_position_empty(Move(0, 0)))
        self.assertEqual(self.board.size**2 - 1, self.board.available_cells)

    def test_get_row(self):
        self.board.place_move(Move(0, 0), Symbol.X)
        row = self.board.get_row(0)
        self.assertListEqual([Symbol.X, Symbol.EMPTY, Symbol.EMPTY], row)

    def test_get_col(self):
        self.board.place_move(Move(1, 1), Symbol.X)
        self.board.place_move(Move(2, 1), Symbol.O)
        col = self.board.get_col(1)
        self.assertListEqual([Symbol.EMPTY, Symbol.X, Symbol.O], col)

if __name__ == "__main__":
    unittest.main()