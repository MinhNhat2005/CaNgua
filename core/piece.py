class Piece:
    def __init__(self, pid, color, owner):
        self.id = pid
        self.color = color
        self.owner = owner
        self.position = -1       # -1 = trong chuồng
        self.finished = False

    def is_in_stable(self):
        """Kiểm tra xem quân cờ còn trong chuồng không"""
        return self.position == -1 and not self.finished


    def can_move(self, dice_value, board):
        if self.finished:
            return False
        if self.is_in_stable():
            return dice_value == 6
        new_pos = board.get_next_position(self.color, self.position, dice_value)
        return new_pos != self.position

    def move(self, dice_value, board):
        if not self.can_move(dice_value, board):
            return False

        if self.is_in_stable() and dice_value == 6:
            self.position = board.get_start_index(self.color)
        else:
            new_pos = board.get_next_position(self.color, self.position, dice_value)
            self.position = new_pos
            if new_pos in board.home_paths[self.color] and new_pos == board.home_paths[self.color][-1]:
                self.finished = True
        return True
