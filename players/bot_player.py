# players/bot_player.py
import random

class BotPlayer:
    def __init__(self, name):
        self.name = name
        self.pieces = []

    def make_move(self, dice_value):
        # sau này sẽ thêm AI (tạm test random)
        print(f"{self.name} suy nghĩ...")
        return random.choice(["ra quân", "di chuyển"])
