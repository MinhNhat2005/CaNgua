import pygame
from ui.colors import COLORS


class GuideView:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 70, bold=True)
        self.font_text = pygame.font.SysFont(None, 30)

        # Nút quay lại
        self.back_button = pygame.Rect(350, 550, 200, 60)

    def draw(self):
        self.screen.fill(COLORS["background"])

        # Tiêu đề
        title = self.font_title.render("HƯỚNG DẪN", True, (255, 215, 0))
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 80))
        self.screen.blit(title, title_rect)

        # Nội dung hướng dẫn
        guide_lines = [
            "1. Mỗi người chơi có 4 quân cờ trong chuồng.",
            "2. Gieo xúc xắc ra 6 để đưa quân ra bàn.",
            "3. Quân đi theo đường mũi tên trên bàn cờ.",
            "4. Khi về đến đích đủ 4 quân thì thắng.",
        ]

        y = 180
        for line in guide_lines:
            text = self.font_text.render(line, True, COLORS["button_text"])
            self.screen.blit(text, (100, y))
            y += 50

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
