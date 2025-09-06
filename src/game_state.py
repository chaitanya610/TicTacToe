from src.status import Status

class GameState:
    def update_state(self, game) -> Status:
        if self.check_win(game):
            return Status.COMPLETED

        if not game.board.available_cells:
            return Status.DRAW

        return Status.IN_PROGRESS


    def check_win(self, game):
        for strategy in game.win_strategies:
            if strategy.check_win(game.board, game.current_move, game.current_player):
                return True
        return False