import pygame
from ui.colors import COLORS


class SettingView:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 70, bold=True)
        self.font_text = pygame.font.SysFont(None, 40)

        # Nút quay lại
        self.back_button = pygame.Rect(350, 550, 200, 60)

    def draw(self):
        self.screen.fill(COLORS["background"])

        # Tiêu đề
        title = self.font_title.render("CÀI ĐẶT", True, (255, 215, 0))
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 100))
        self.screen.blit(title, title_rect)

        # Ví dụ: âm thanh & độ khó
        sound_text = self.font_text.render("Âm thanh: BẬT", True, COLORS["button_text"])
        difficulty_text = self.font_text.render("Độ khó: Trung bình", True, COLORS["button_text"])

        self.screen.blit(sound_text, (200, 250))
        self.screen.blit(difficulty_text, (200, 320))

        # Nút Back
        pygame.draw.rect(self.screen, COLORS["button_bg"], self.back_button, border_radius=15)
        pygame.draw.rect(self.screen, COLORS["border"], self.back_button, 3, border_radius=15)
        text = self.font_text.render("Quay lại", True, COLORS["button_text"])
        text_rect = text.get_rect(center=self.back_button.center)
        self.screen.blit(text, text_rect)

    def handle_click(self, pos):
        if self.back_button.collidepoint(pos):
            return "back"
        return None
