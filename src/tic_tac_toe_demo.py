from src.board import Board
from src.game import Game
from src.move import Move
from src.player import Player
from src.symbol_1 import Symbol


board = Board(3)
player1_name, player2_name = input("Enter player names comma separated: ").split(',')

player1 = Player(player1_name, Symbol.X)
player2 = Player(player2_name, Symbol.O)

game = Game(board, player1, player2)

while game.is_in_progress():
    print(game.board)
    x, y = input(game.current_player.name + " Enter row, col ").split()

    try:
        game.play(Move(int(x), int(y)))
    except:
        print("Invalid move! Try again.")

print(game.board)
game.declare()