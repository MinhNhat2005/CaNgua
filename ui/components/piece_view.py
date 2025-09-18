import pygame
from ui.colors import COLORS

class PieceView:
    def __init__(self, screen, board_view):
        self.screen = screen
        self.board_view = board_view

    # ==========================================================
    # VẼ QUÂN CỜ
    # ==========================================================
    def draw_piece(self, x, y, color_name, selected=False):
        """Vẽ quân cờ cá ngựa kiểu 3D"""
        base_color = COLORS.get(color_name, (255, 0, 0))
        radius = 20

        # --- Bóng đổ ---
        pygame.draw.circle(self.screen, (40, 40, 40), (int(x + 4), int(y + 4)), radius)

        # --- Thân cờ ---
        pygame.draw.circle(self.screen, base_color, (int(x), int(y)), radius)

        # --- Hiệu ứng sáng dần (gradient giả) ---
        for i in range(6):
            shade = tuple(min(255, int(c + i * 15)) for c in base_color)
            pygame.draw.circle(self.screen, shade, (int(x), int(y)), radius - i)

        # --- Viền ngoài ---
        pygame.draw.circle(self.screen, COLORS['piece_border'], (int(x), int(y)), radius, 3)

        # --- Nắp quân cờ ---
        pygame.draw.circle(self.screen, (230, 230, 230), (int(x), int(y)), radius // 2)
        pygame.draw.circle(self.screen, COLORS['piece_border'], (int(x), int(y)), radius // 2, 2)

        # --- Highlight ---
        pygame.draw.circle(self.screen, (255, 255, 255),
                           (int(x - radius // 3), int(y - radius // 3)), radius // 4)

        # --- Nếu quân được chọn ---
        if selected:
            pygame.draw.circle(self.screen, (255, 215, 0), (int(x), int(y)), radius + 4, 4)

    # ==========================================================
    # VẼ QUÂN CỜ TRONG 4 CHUỒNG
    # ==========================================================
    def draw_stables(self, players):
        """Vẽ tất cả quân cờ trong 4 chuồng""" 
        for player in players:
            for piece in player.pieces:
                if piece.is_in_stable():
                    x, y = self.board_view.get_stable_cell(piece.color, piece.id)
                    self.draw_piece(x, y, piece.color)

    # ==========================================================
    # VẼ QUÂN CỜ TRÊN ĐƯỜNG ĐI
    # ==========================================================
    def draw_board_pieces(self, players):
        """Vẽ tất cả quân cờ đang chạy trên bàn"""
        for player in players:
            for piece in player.pieces:
                if not piece.is_in_stable() and not piece.finished:
                    x, y = self.board_view.get_board_cell(piece.color, piece.position)
                    self.draw_piece(x, y, piece.color, selected=piece.selected)

    # ==========================================================
    # VẼ QUÂN CỜ ĐÃ VỀ ĐÍCH
    # ==========================================================
    def draw_home_pieces(self, players):
        """Vẽ quân đã về đích (home path)"""
        for player in players:
            for piece in player.pieces:
                if piece.finished:
                    x, y = self.board_view.get_home_cell(piece.color, piece.id)
                    self.draw_piece(x, y, piece.color)

    # ==========================================================
    # LẤY TOẠ ĐỘ QUÂN CỜ TRONG CHUỒNG
    # ==========================================================
    def get_stable_pos(self, color, piece_id):
        """Trả về tọa độ (x, y) của quân cờ trong chuồng theo màu và id"""
        return self.board_view.get_stable_cell(color, piece_id)
