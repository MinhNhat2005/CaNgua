"""
Luật cơ bản:
- Ra khỏi chuồng: cần gieo 6 (có thể tuỳ chỉnh).
- Đường chính: vòng 0..51, mỗi màu có start index khác nhau.
- Home stretch: mỗi màu có phần đường nội bộ (cỡ 6 ô) dẫn vào finish.
- Không cho 2 quân cùng màu chồng lên nhau (tuỳ thiết kế) -> mình sẽ cho phép,
  nhưng nếu một quân dừng ở ô có quân khác màu thì quân khác màu bị trả về chuồng.
"""
from utils.constants import COLORS, NUM_PIECES

# Thiết lập mặc định: bảng chính 0..51, home stretch 52..57 (6 ô)
MAIN_TRACK_SIZE = 52
HOME_STRETCH_LENGTH = 6  # ô dẫn vào finish cho mỗi màu
FINISH_POS_OFFSET = MAIN_TRACK_SIZE  # 52

# mỗi màu có vị trí start trên vòng ngoài (thực tế tuỳ màu)
COLOR_START_INDEX = {
    "red": 0,
    "blue": 13,
    "yellow": 26,
    "green": 39
}

def global_pos_for_steps(color, steps_from_start):
    """
    Tính vị trí global trên vòng chính (0..51) nếu bước từ ô start của color.
    steps_from_start là số bước đã đi kể từ ô start (start chưa phải là vị trí home stretch).
    """
    return (COLOR_START_INDEX[color] + steps_from_start) % MAIN_TRACK_SIZE

def steps_to_reach_home_entry(color):
    """
    Số bước từ khi ra khỏi chuồng (start) đến ô trước home stretch entry.
    Với main track 52 ô và home_stretch độ dài 6, chuẩn Ludo là 51 bước để về trước home_stretch.
    Tuy nhiên để đơn giản ta coi: cần đi MAIN_TRACK_SIZE - 1 bước để đạt ô trước home entry.
    """
    return MAIN_TRACK_SIZE - 1

def can_enter_from_nest(roll):
    """Có được ra khỏi chuồng khi gieo roll không? (thông dụng là 6)"""
    return roll == 6

def will_overshoot_finish(piece_pos, steps, color):
    """
    Kiểm tra nếu di chuyển 'steps' từ piece_pos có vượt quá finish không.
    piece_pos: hiện tại có thể là -1 (nest) hoặc trên main track hoặc trên home stretch.
    """
    if piece_pos == -1:
        # nếu ra khỏi chuồng, target là bước steps-1 từ start
        start_to_home_steps = steps_to_reach_home_entry(color) + HOME_STRETCH_LENGTH
        # Nếu steps > start_to_home_steps + 1? Tạm không cho overshoot logic phức tạp
        # Nhưng ở đây chúng ta return False (không overshoot) và cho phép kiểm tra sau.
        return False

    # Nếu đang trên home stretch (>= FINISH_POS_OFFSET)
    if piece_pos >= FINISH_POS_OFFSET:
        dist_to_finish = (FINISH_POS_OFFSET + HOME_STRETCH_LENGTH - 1) - piece_pos
        return steps > dist_to_finish

    # Nếu trên main track, tính steps từ current đến entry home
    # Tính bước còn lại để vào vị trí home entry
    # Tính khoảng cách tới home entry theo color
    # 1) Tính steps đã đi từ start: (pos - start + MAIN_TRACK_SIZE) % MAIN_TRACK_SIZE
    start_idx = COLOR_START_INDEX[color]
    steps_already = (piece_pos - start_idx + MAIN_TRACK_SIZE) % MAIN_TRACK_SIZE
    steps_to_home_entry = steps_to_reach_home_entry(color) - steps_already
    # nếu bước vượt quá steps_to_home_entry + HOME_STRETCH_LENGTH thì overshoot
    if steps > steps_to_home_entry + HOME_STRETCH_LENGTH:
        return True
    return False
