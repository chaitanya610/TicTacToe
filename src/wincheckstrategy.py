from abc import ABC, abstractmethod
from src.board import Board
from src.move import Move
from src.player import Player

class WinCheckStrategy(ABC):
    @abstractmethod
    def check_win(self, board: Board, current_move: Move, current_player: Player) -> bool:
        pass

class RowWinStrategy(WinCheckStrategy):
    def check_win(self, board: Board, current_move: Move, current_player) -> bool:
        return all([cell.value == current_player.symbol.value for cell in board.get_row(current_move.x)])

class ColumnWinStrategy(WinCheckStrategy):
    def check_win(self, board: Board, current_move: Move, current_player: Player) -> bool:
        return all([cell.value == current_player.symbol.value for cell in board.get_col(current_move.y)])

class DiagonalWinStrategy(WinCheckStrategy):
    def check_win(self, board: Board, current_move: Move, current_player: Player) -> bool:
        if current_move.x == current_move.y or current_move.x + current_move.y == board.size - 1:
            return all([cell.value == current_player.symbol.value for cell in board.get_diagonal()]) or all([cell == current_player.symbol for cell in board.get_reverse_diagonal()])
        return False