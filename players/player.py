from core.piece import Piece

class Player:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.pieces = [Piece(i, color, self) for i in range(4)]
        self.finished = False

    def all_finished(self):
        """Kiểm tra xem tất cả quân đã về đích chưa"""
        return all(piece.is_finished() for piece in self.pieces)

    def get_movable_pieces(self, dice_value, board):
        """Trả về danh sách quân có thể đi với xúc xắc dice_value"""
        return [p for p in self.pieces if p.can_move(dice_value, board)]

    def move_piece(self, piece, dice_value, board):
        """Thử di chuyển 1 quân"""
        if piece.move(dice_value, board):
            if self.all_finished():
                self.finished = True
            return True
        return False
