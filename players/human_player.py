from players.player import Player
import random

class HumanPlayer(Player):
    def make_move(self, game_manager, dice_roll):
        movable = self.get_movable_pieces(dice_roll, game_manager.board)
        if not movable:
            return False
        piece = random.choice(movable)  # sau này thay bằng input từ GUI
        self.move_piece(piece, dice_roll, game_manager.board)
        print(f"👤 {self.name} ({self.color}) di chuyển quân {piece.id} đến {piece.position}")
        return True
