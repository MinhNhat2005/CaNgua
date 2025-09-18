import pygame
from ui.colors import COLORS

class StatusBar:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 28)
        self.back_rect = None
        self.message = ""

    def set_message(self, msg):
        """Cập nhật thông báo hiển thị"""
        self.message = msg

    def draw(self, game_manager):
        """
        Hiển thị:
        - Người chơi hiện tại / người vừa lắc
        - Giá trị xúc xắc nếu có
        - Thông báo di chuyển
        """
        bar_height = 50
        y = self.screen.get_height() - bar_height
        pygame.draw.rect(self.screen, (230, 230, 230), (0, y, self.screen.get_width(), bar_height))
        pygame.draw.line(self.screen, COLORS['border'], (0, y), (self.screen.get_width(), y), 2)

        # --- Nút Back ---
        self.back_rect = pygame.Rect(20, y + 5, 100, bar_height - 10)
        pygame.draw.rect(self.screen, (200, 200, 200), self.back_rect)
        pygame.draw.rect(self.screen, COLORS['border'], self.back_rect, 2)
        text = self.font.render("← Back", True, (0, 0, 0))
        text_rect = text.get_rect(center=self.back_rect.center)
        self.screen.blit(text, text_rect)

        # --- Xác định người chơi hiện tại ---
        player_color = None
        turn_str = ""
        if game_manager.last_roller_color:  # Người vừa lắc
            player_color = game_manager.last_roller_color
            dice_value = game_manager.last_dice_value
            turn_str = f"{player_color.upper()} rolled {dice_value}"
        else:  # Người chơi hiện tại
            current_player = game_manager.get_current_player()
            player_color = current_player.color
            turn_str = f"Turn: {player_color.upper()}"

        # --- Màu người chơi ---
        color_map = {
            "red": (220, 50, 50),
            "blue": (50, 100, 220),
            "green": (40, 180, 80),
            "yellow": (220, 200, 50)
        }
        color = color_map.get(player_color.lower(), (0, 0, 0))

        turn_text = self.font.render(turn_str, True, color)
        turn_rect = turn_text.get_rect(center=(self.screen.get_width() // 2, y + bar_height // 2))
        self.screen.blit(turn_text, turn_rect)

        # --- Thông báo ---
        if self.message:
            msg_text = self.font.render(self.message, True, (0, 0, 0))
            msg_rect = msg_text.get_rect(midright=(self.screen.get_width() - 20, y + bar_height // 2))
            self.screen.blit(msg_text, msg_rect)

    def is_back_clicked(self, pos):
        return self.back_rect and self.back_rect.collidepoint(pos)
