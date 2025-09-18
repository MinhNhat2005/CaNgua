import random

class RandomBot:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.pieces = []

    def make_move(self, game_manager, dice_value):
        movable = [p for p in self.pieces if p.can_move(dice_value, game_manager.board)]
        if not movable:
            return False
        piece = random.choice(movable)
        piece.move(dice_value, game_manager.board)
        print(f"🤖 {self.name} ({self.color}) di chuyển quân {piece.id} đến {piece.position}")
        return True
