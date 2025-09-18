import pygame
from ui.colors import COLORS


class DiceView:
    def __init__(self, screen, board_view):
        self.screen = screen
        self.board_view = board_view
        self.dice_size = 2 * board_view.tile_size
        margin = 10
        top_margin = 50
        self.positions = {
            "blue":   (margin + 30, top_margin + 80),
            "green":  (screen.get_width() - self.dice_size - margin - 30, top_margin + 80),
            "yellow": (margin + 30, screen.get_height() - self.dice_size - margin - 80),
            "red":    (screen.get_width() - self.dice_size - margin - 30,
                       screen.get_height() - self.dice_size - margin - 80)
        }

    def draw(self, dice_values=None):
        values = dice_values or self.board_view.game_manager.dice_values
        for color, (dx, dy) in self.positions.items():
            self._draw_one(color, dx, dy, values[color])

    def _draw_one(self, color, dx, dy, number):
        rect = pygame.Rect(dx, dy, self.dice_size, self.dice_size)
        pygame.draw.rect(self.screen, (255, 255, 255), rect)
        pygame.draw.rect(self.screen, COLORS['border'], rect, 3)
        self._draw_dice_number(rect, number)

    def _draw_dice_number(self, rect, number):
        cx, cy = rect.center
        r = 5
        positions = {
            1: [(cx, cy)],
            2: [(cx-15, cy-15), (cx+15, cy+15)],
            3: [(cx-15, cy-15), (cx, cy), (cx+15, cy+15)],
            4: [(cx-15, cy-15), (cx+15, cy-15), (cx-15, cy+15), (cx+15, cy+15)],
            5: [(cx-15, cy-15), (cx+15, cy-15), (cx, cy), (cx-15, cy+15), (cx+15, cy+15)],
            6: [(cx-15, cy-15), (cx+15, cy-15), (cx-15, cy), (cx+15, cy),
                (cx-15, cy+15), (cx+15, cy+15)]
        }
        for x, y in positions[number]:
            pygame.draw.circle(self.screen, COLORS['border'], (x, y), r)

    def check_click(self, pos):
        for color, (dx, dy) in self.positions.items():
            rect = pygame.Rect(dx, dy, self.dice_size, self.dice_size)
            if rect.collidepoint(pos):
                return color
        return None
