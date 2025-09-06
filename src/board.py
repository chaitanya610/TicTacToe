from src.symbol_1 import Symbol
from src.move import Move


class Board:
    def __init__(self, size):
        self.size = size
        self.available_cells = size*size
        self._board = [[Symbol.EMPTY for _ in range(size)] for _ in range(size)]

    def __str__(self):
        result = ""

        for row in self._board:
            for cell in row:
                result += str(cell.value) + " "
            result += "\n"

        return result

    def is_position_empty(self, move: Move):
        return 0 <= move.x < self.size and 0 <= move.y < self.size and self._board[move.x][move.y] == Symbol.EMPTY

    def place_move(self, move: Move, symbol: Symbol) -> bool:
        if not self.is_position_empty(move):
            return False

        self.available_cells -= 1
        self._board[move.x][move.y] = symbol

    def get_row(self, row):
        return self._board[row]

    def get_col(self, col):
        return [row[col] for row in self._board]

    def get_diagonal(self):
        return [row[i] for i, row in enumerate(self._board)]

    def get_reverse_diagonal(self):
        return [row[-i - 1] for i, row in enumerate(self._board)]