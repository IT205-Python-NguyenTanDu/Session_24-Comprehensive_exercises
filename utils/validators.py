"""
utils/validators.py
-------------------
Các hàm kiểm tra / validate dữ liệu đầu vào.
"""


def is_valid_price(value: str) -> bool:
    """
    Kiểm tra chuỗi nhập vào có phải giá hợp lệ (số > 0) không.

    Args:
        value (str): Chuỗi giá người dùng nhập vào.

    Returns:
        bool: True nếu hợp lệ, False nếu không.
    """
    try:
        price = float(value)
        return price > 0
    except ValueError:
        return False


def is_duplicate_code(menu: list, code: str) -> bool:
    """
    Kiểm tra mã món có bị trùng trong danh sách menu không.

    Args:
        menu (list[Drink]): Danh sách đồ uống hiện tại.
        code (str)        : Mã món cần kiểm tra.

    Returns:
        bool: True nếu đã tồn tại, False nếu chưa có.
    """
    return any(drink.code == code for drink in menu)


def find_drink_by_code(menu: list, code: str):
    """
    Tìm một Drink trong danh sách theo mã món.

    Args:
        menu (list[Drink]): Danh sách đồ uống hiện tại.
        code (str)        : Mã món cần tìm.

    Returns:
        Drink | None: Object Drink nếu tìm thấy, None nếu không.
    """
    for drink in menu:
        if drink.code == code:
            return drink
    return None
