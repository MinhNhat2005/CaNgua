import pygame
from ui.colors import COLORS

class ModeSelectionView:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 70, bold=True)
        self.font_button = pygame.font.SysFont(None, 40)

        self.buttons = {
            "players_offline": pygame.Rect(250, 180, 400, 60),
            "player_vs_bot": pygame.Rect(250, 340, 400, 60),
            "2_players_online": pygame.Rect(250, 260, 400, 60),  # ✅ mới thêm
            "back": pygame.Rect(250, 420, 400, 60),
        }

    def draw(self):
        self.screen.fill(COLORS["background"])

        # Tiêu đề
        title_text = self.font_title.render("Chọn chế độ chơi", True, (255, 215, 0))
        title_rect = title_text.get_rect(center=(self.screen.get_width() // 2, 100))
        self.screen.blit(title_text, title_rect)

        # Vẽ các nút
        for name, rect in self.buttons.items():
            pygame.draw.rect(self.screen, COLORS["button_bg"], rect, border_radius=15)
            pygame.draw.rect(self.screen, COLORS["border"], rect, 3, border_radius=15)

            label = self.get_label(name)
            text_surf = self.font_button.render(label, True, COLORS["button_text"])
            text_rect = text_surf.get_rect(center=rect.center)
            self.screen.blit(text_surf, text_rect)

    def handle_click(self, pos):
        for name, rect in self.buttons.items():
            if rect.collidepoint(pos):
                return name
        return None

    def get_label(self, key):
        mapping = {
            "players_offline": "2 Người chơi (Offline)",
            "player_vs_bot": "Người chơi vs Máy",
            "2_players_online": "2 Người chơi (Online)",   # ✅ label mới
            "back": "Quay lại"
        }
        return mapping.get(key, key)
