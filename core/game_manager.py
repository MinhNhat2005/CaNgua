import random
from core.board import Board
from core.piece import Piece
from players.human_player import HumanPlayer
from AI.random_bot import RandomBot
from utils.constants import COLORS, NUM_PIECES  # NUM_PIECES = 4


class GameManager:
    def __init__(self, num_players=4):
        # Khởi tạo người chơi rỗng, sẽ thêm sau
        self.players = []
        self.num_players = num_players
        self.board = Board(num_players)
        self.dice_values = {c: 1 for c in ["blue","green","yellow","red"]}
        self.current_player_index = 0
        self.is_game_over = False
        self.last_dice_value = None
        self.last_roller_color = None  # ✅ người vừa lắc xúc xắc

    # ======================= Setup =======================

    def setup_game(self, player_configs=None):
            if player_configs is None:
                player_configs = [
                    {"type": "human", "name": "Player1"},
                    {"type": "human", "name": "Player2"},
                    {"type": "bot", "name": "Player3"},
                    {"type": "bot", "name": "Player4"}
                ]

            color_order = ["blue", "green", "yellow", "red"]
            self.players.clear()
            for i, cfg in enumerate(player_configs[:self.num_players]):
                color = color_order[i]
                if cfg["type"] == "human":
                    player = HumanPlayer(cfg["name"], color)
                else:
                    player = RandomBot(cfg["name"], color)
                player.pieces = [Piece(j, color, player) for j in range(NUM_PIECES)]
                self.players.append(player)

            # ✅ Chọn ngẫu nhiên lượt đầu tiên
            self.current_player_index = random.randint(0, len(self.players)-1)
            self.last_dice_value = None
            self.last_roller_color = None

    def reset(self):
        """Reset lại toàn bộ game"""
        self.players.clear()
        self.current_player_index = 0
        self.is_game_over = False
        self.dice_values = {c: 1 for c in COLORS}
        self.last_dice_value = None   # ✅ reset luôn

    # ======================= Core Logic =======================

    def roll_dice(self, color):
        value = random.randint(1, 6)
        self.dice_values[color] = value
        self.last_dice_value = value
        self.last_roller_color = color  # ✅ lưu người vừa lắc

    def get_current_player(self):
        return self.players[self.current_player_index]
    

    def play_turn(self):
        if self.is_game_over or len(self.players) == 0:
            return

        current_player = self.get_current_player()
        roll = self.roll_dice(current_player.color)
        print(f"{current_player.name} ({current_player.color}) gieo được: {roll}")

        moved = current_player.make_move(self, roll)

        if moved:
            self.handle_captures(current_player)
            self.check_for_winner()
        else:
            print(f"{current_player.name} ({current_player.color}) không đi được!")

        # Chỉ đổi lượt nếu không ra 6 và chưa thắng
        if not self.is_game_over and roll != 6:
            self.current_player_index = (self.current_player_index + 1) % len(self.players)
            self.last_dice_value = None


    def handle_captures(self, current_player):
        """Xử lý ăn quân nếu quân vừa đi đến ô có quân đối thủ"""
        for piece in current_player.pieces:
            if piece.position == -1 or piece.finished:
                continue
            for other in self.players:
                if other == current_player:
                    continue
                for op in other.pieces:
                    if op.position == piece.position and not op.finished:
                        # Ăn quân đối thủ
                        op.position = -1
                        op.finished = False
                        print(f"⚔ {current_player.name} ({current_player.color}) ăn quân {other.name} ({other.color})!")

    def check_for_winner(self):
        """Kiểm tra xem đã có người thắng cuộc chưa."""
        for player in self.players:
            all_pieces_at_end = all(p.finished for p in player.pieces)
            if all_pieces_at_end:
                self.is_game_over = True
                print(f"🏆 Người chơi {player.name} ({player.color}) đã thắng!")
                break
