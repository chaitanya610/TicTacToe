from src.board import Board
from src.invalid_move_exception import InvalidMoveException
from src.player import Player
from src.status import Status
from src.wincheckstrategy import RowWinStrategy, ColumnWinStrategy, DiagonalWinStrategy, WinCheckStrategy
from src.move import Move
from src.game_state import GameState

class Game:
    def __init__(self, board: Board, player1: Player, player2: Player):
        self.board: Board = board
        self._player1 = player1
        self._player2 = player2
        self.status = Status.IN_PROGRESS
        self.current_player = self._player1
        self.current_move = None
        self.winner = None
        self.win_strategies: list[WinCheckStrategy] = [RowWinStrategy(), ColumnWinStrategy(), DiagonalWinStrategy()]
        self.game_state = GameState()

    def is_in_progress(self):
        return self.status == Status.IN_PROGRESS

    def play(self, move: Move):
        if not self.board.is_position_empty(move):
            raise InvalidMoveException()

        self.current_move = move
        self.board.place_move(move, self.current_player.symbol)

        self.status = self.game_state.update_state(self)

        if self.status == Status.COMPLETED:
            self.winner = self.current_player
            return

        self.switch_move()
        
    
    def switch_move(self):
        self.current_player = self._player1 if self.current_player == self._player2 else self._player2

    def declare(self):
        if self.status == Status.DRAW:
            print("GAME IS DRAW")

        if self.status == Status.COMPLETED:
            print(self.winner.name, "WON!")


