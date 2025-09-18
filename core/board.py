class Board:
    def __init__(self, num_players=4):
        self.num_players = num_players
        self.main_path = self._generate_main_path()
        self.home_paths = self._generate_home_paths()

    def _generate_main_path(self):
        """
        Tạo đường đi chung gồm 52 ô, theo chiều kim đồng hồ.
        Đánh số từ 0 -> 51
        """
        return list(range(52))

    def _generate_home_paths(self):
        """
        Mỗi màu có 6 ô đích (home), nối sau khi đi hết vòng.
        """
        return {
            "blue":   [52, 53, 54, 55, 56, 57],
            "green":  [58, 59, 60, 61, 62, 63],
            "yellow": [64, 65, 66, 67, 68, 69],
            "red":    [70, 71, 72, 73, 74, 75]
        }

    def get_start_index(self, color):
        """Trả về index xuất phát trên vòng 52 ô"""
        start_positions = {
            "blue": 0,
            "green": 13,
            "yellow": 26,
            "red": 39
        }
        return start_positions[color]

    def get_next_position(self, color, position, steps):
        """
        Trả về vị trí mới sau khi đi 'steps' bước từ 'position'
        """
        # Nếu còn trong chuồng
        if position == -1:
            return -1  

        # Nếu đang trên đường về đích
        if position >= 52:
            path = self.home_paths[color]
            idx = path.index(position)
            new_idx = idx + steps
            if new_idx < len(path):
                return path[new_idx]
            else:
                return position  # không đi quá đích
        else:
            # Đang trên vòng 52 ô
            start_index = self.get_start_index(color)
            relative = (position - start_index) % 52
            new_relative = relative + steps
            if new_relative < 52:
                return (start_index + new_relative) % 52
            else:
                # Vào đường về đích
                new_relative -= 52
                if new_relative < 6:
                    return self.home_paths[color][new_relative]
                else:
                    return position  # không đi quá
