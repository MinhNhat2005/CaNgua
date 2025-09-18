import pygame
import math
from ui.colors import COLORS

class BoardView:
    def __init__(self, screen, game_manager, tile_size=40):
        self.screen = screen
        self.game_manager = game_manager
        self.tile_size = tile_size
        self.board_dim = 15  # 15x15
        self.offset_x = (self.screen.get_width() - self.board_dim * self.tile_size) // 2
        self.offset_y = (self.screen.get_height() - self.board_dim * self.tile_size) // 2

    def draw(self):
        self.screen.fill((255, 255, 255))

        stable_size = 6 * self.tile_size
        stables = {
            "blue":  (self.offset_x, self.offset_y),
            "green": (self.offset_x + 9*self.tile_size, self.offset_y),
            "yellow": (self.offset_x, self.offset_y + 9*self.tile_size),
            "red":   (self.offset_x + 9*self.tile_size, self.offset_y + 9*self.tile_size),
        }

        # --- Vẽ 4 chuồng ---
        for color, (sx, sy) in stables.items():
            rect = pygame.Rect(sx, sy, stable_size, stable_size)
            pygame.draw.rect(self.screen, COLORS[color], rect)
            pygame.draw.rect(self.screen, COLORS['border'], rect, 4)
            self._draw_stable_slots(sx, sy, stable_size)

        # --- Vẽ đường đi ---
        for gx in range(self.board_dim):
            for gy in range(self.board_dim):
                if (gx < 6 and gy < 6) or (gx >= 9 and gy < 6) or \
                   (gx < 6 and gy >= 9) or (gx >= 9 and gy >= 9):
                    continue
                x = self.offset_x + gx * self.tile_size
                y = self.offset_y + gy * self.tile_size
                rect = pygame.Rect(x, y, self.tile_size, self.tile_size)
                color = self._get_tile_color(gx, gy)
                if color:
                    pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, COLORS['border'], rect, 1)

        # --- Trung tâm ---
        self._draw_center()
        # --- Xuất phát ---
        self._draw_start_positions()
        # --- Ngôi sao ---
        self._draw_star_cells()

    # =============================
    def _get_tile_color(self, gx, gy):
        if gx == 7 and 1 <= gy < 6:
            return COLORS['blue']
        if gx == 7 and 9 <= gy <= 13:
            return COLORS['yellow']
        if gy == 7 and 1 <= gx < 6:
            return COLORS['green']
        if gy == 7 and 9 <= gx <= 13:
            return COLORS['red']
        if gx == 6 or gx == 8 or gy == 6 or gy == 8:
            return COLORS['path']
        return None

    def get_cell_pos(self, gx, gy):
        x = self.offset_x + gx * self.tile_size
        y = self.offset_y + gy * self.tile_size
        return x, y

    def get_stable_cell(self, color, piece_id):
        stable_size = 6 * self.tile_size
        if color == "blue":
            base_x, base_y = self.offset_x, self.offset_y
        elif color == "green":
            base_x, base_y = self.offset_x + 9*self.tile_size, self.offset_y
        elif color == "yellow":
            base_x, base_y = self.offset_x, self.offset_y + 9*self.tile_size
        elif color == "red":
            base_x, base_y = self.offset_x + 9*self.tile_size, self.offset_y + 9*self.tile_size
        else:
            raise ValueError(f"Unknown color: {color}")

        row = piece_id // 2
        col = piece_id % 2
        x = base_x + stable_size//4 + col * stable_size//2
        y = base_y + stable_size//4 + row * stable_size//2
        return x, y

    def _draw_center(self):
        cx = self.offset_x + 6 * self.tile_size
        cy = self.offset_y + 6 * self.tile_size
        size = self.tile_size * 3

        pygame.draw.polygon(self.screen, COLORS['blue'],
                            [(cx, cy), (cx+size, cy), (cx+size//2, cy+size//2)])
        pygame.draw.polygon(self.screen, COLORS['green'],
                            [(cx, cy), (cx, cy+size), (cx+size//2, cy+size//2)])
        pygame.draw.polygon(self.screen, COLORS['yellow'],
                            [(cx, cy+size), (cx+size, cy+size), (cx+size//2, cy+size//2)])
        pygame.draw.polygon(self.screen, COLORS['red'],
                            [(cx+size, cy), (cx+size, cy+size), (cx+size//2, cy+size//2)])

    def _draw_stable_slots(self, base_x, base_y, stable_size):
        r = self.tile_size // 2
        positions = [
            (base_x + stable_size//4, base_y + stable_size//4),
            (base_x + 3*stable_size//4, base_y + stable_size//4),
            (base_x + stable_size//4, base_y + 3*stable_size//4),
            (base_x + 3*stable_size//4, base_y + 3*stable_size//4),
        ]
        for (x, y) in positions:
            pygame.draw.circle(self.screen, (255, 255, 255), (x, y), r)
            pygame.draw.circle(self.screen, COLORS['border'], (x, y), r, 2)

    def _draw_start_positions(self):
        r = self.tile_size // 2
        starts = {
            "blue":   (7, 1),
            "green":  (1, 7),
            "yellow": (7, 13),
            "red":    (13, 7),
        }
        for color, (gx, gy) in starts.items():
            x, y = self.get_cell_pos(gx, gy)
            cx, cy = x + self.tile_size//2, y + self.tile_size//2
            pygame.draw.circle(self.screen, COLORS[color], (cx, cy), r)
            pygame.draw.circle(self.screen, COLORS['border'], (cx, cy), r, 2)

    # ====================================================
    # Vẽ ô ngôi sao ⭐
    # ====================================================
    def _draw_star_cells(self):
        stars = [(1,6),(6,3),(8,1),(11,6),
                 (13,8),(8,11),(6,13),(3,8)]
        for gx, gy in stars:
            x, y = self.get_cell_pos(gx, gy)
            cx, cy = x + self.tile_size//2, y + self.tile_size//2
            self._draw_star(cx, cy, self.tile_size//2 - 4, COLORS['star'])

    def _draw_star(self, cx, cy, r, color):
        points = []
        for i in range(10):
            angle = i * math.pi/5 - math.pi/2
            radius = r if i % 2 == 0 else r/2
            px = cx + radius * math.cos(angle)
            py = cy + radius * math.sin(angle)
            points.append((px, py))
        pygame.draw.polygon(self.screen, color, points)
        pygame.draw.polygon(self.screen, COLORS['border'], points, 2)


        def get_board_cell(self, color, step_index):
            """
            Trả về tọa độ pixel của quân cờ theo số bước đi (step_index).
            step_index = 0 là ô xuất phát, các step sau đi theo đường vòng.
            """
            # Định nghĩa đường đi (theo grid 15x15)
            path = [
                (7,0),(7,1),(7,2),(7,3),(7,4),(7,5),
                (6,6),(5,6),(4,6),(3,6),(2,6),(1,6),(0,7),
                (1,8),(2,8),(3,8),(4,8),(5,8),(6,8),
                (7,9),(7,10),(7,11),(7,12),(7,13),(7,14),
                (8,13),(8,12),(8,11),(8,10),(8,9),
                (9,8),(10,8),(11,8),(12,8),(13,8),(14,7),
                (13,6),(12,6),(11,6),(10,6),(9,6),(8,6),
                (7,5)  # quay về gần xuất phát
            ]
            # path trên là cho 1 màu (blue). Các màu khác xoay path.
            color_order = ["blue","green","yellow","red"]
            idx = color_order.index(color)

            # xoay path theo màu
            rotated_path = path[idx*14:] + path[:idx*14]

            # nếu step_index vượt quá → cho về đích
            if step_index < len(rotated_path):
                gx, gy = rotated_path[step_index]
            else:
                # ô về đích riêng theo màu
                home_paths = {
                    "blue":   [(7,1),(7,2),(7,3),(7,4),(7,5),(7,6)],
                    "green":  [(1,7),(2,7),(3,7),(4,7),(5,7),(6,7)],
                    "yellow": [(7,13),(7,12),(7,11),(7,10),(7,9),(7,8)],
                    "red":    [(13,7),(12,7),(11,7),(10,7),(9,7),(8,7)],
                }
                gx, gy = home_paths[color][step_index - len(rotated_path)]

            # đổi sang pixel
            x, y = self.get_cell_pos(gx, gy)
            return x + self.tile_size//2, y + self.tile_size//2
