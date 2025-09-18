def is_valid_move(current_pos, dice_roll):
    """
    Kiểm tra xem một bước di chuyển có hợp lệ hay không.
    Logic đơn giản: kiểm tra nếu vị trí mới không vượt quá giới hạn.
    """
    new_pos = current_pos + dice_roll
    return new_pos <= BOARD_SIZE