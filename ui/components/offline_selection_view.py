import pygame
from ui.colors import COLORS

class OfflineSelectionView:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 70, bold=True)
        self.font_button = pygame.font.SysFont(None, 40)

        self.buttons = {
            "2_players_offline": pygame.Rect(250, 200, 400, 60),
            "3_players_offline": pygame.Rect(250, 280, 400, 60),
            "4_players_offline": pygame.Rect(250, 360, 400, 60),
            "back": pygame.Rect(250, 440, 400, 60),
        }

    def draw(self):
        self.screen.fill(COLORS["background"])

        # Tiêu đề
        title_text = self.font_title.render("Chọn số người chơi", True, (255, 215, 0))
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
            "2_players_offline": "2 Người chơi",
            "3_players_offline": "3 Người chơi",
            "4_players_offline": "4 Người chơi",
            "back": "Quay lại"
        }
        return mapping.get(key, key)
