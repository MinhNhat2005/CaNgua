import pygame
from ui.colors import COLORS


class MenuView:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 80, bold=True)
        self.font_button = pygame.font.SysFont(None, 50)

        # Các nút trong menu
        self.buttons = {
            "play": pygame.Rect(300, 200, 300, 70),
            "setting": pygame.Rect(300, 290, 300, 70),
            "guide": pygame.Rect(300, 380, 300, 70),
            "back": pygame.Rect(300, 470, 300, 70),
        }

    # ==========================================================
    # VẼ MENU
    # ==========================================================
    def draw(self):
        # Nền menu
        self.screen.fill(COLORS["background"])

        # Tiêu đề game (thêm bóng)
        title_text = self.font_title.render("CỜ CÁ NGỰA", True, (255, 215, 0))
        shadow = self.font_title.render("CỜ CÁ NGỰA", True, (0, 0, 0))
        title_rect = title_text.get_rect(center=(self.screen.get_width() // 2, 100))
        shadow_rect = shadow.get_rect(center=(self.screen.get_width() // 2 + 3, 103))
        self.screen.blit(shadow, shadow_rect)
        self.screen.blit(title_text, title_rect)

        # Lấy vị trí chuột
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]  # nút trái

        # Vẽ từng nút
        for name, rect in self.buttons.items():
            # Hover + bấm
            if rect.collidepoint(mouse_pos):
                color = COLORS["button_hover"] if not mouse_pressed else (180, 180, 180)
            else:
                color = COLORS["button_bg"]

            pygame.draw.rect(self.screen, color, rect, border_radius=15)
            pygame.draw.rect(self.screen, COLORS["border"], rect, 3, border_radius=15)

            # Vẽ chữ
            label = self.get_label(name)
            text_surf = self.font_button.render(label, True, COLORS["button_text"])
            text_rect = text_surf.get_rect(center=rect.center)
            self.screen.blit(text_surf, text_rect)

    # ==========================================================
    # XỬ LÝ CLICK
    # ==========================================================
    def handle_click(self, pos):
        for name, rect in self.buttons.items():
            if rect.collidepoint(pos):
                return name
        return None

    def get_label(self, key):
        mapping = {
            "play": "Play",
            "setting": "setting",
            "guide": "guide",
            "back": "back"
        }
        return mapping.get(key, key)
