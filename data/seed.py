"""
data/seed.py
------------
Dữ liệu mẫu khởi tạo ban đầu cho thực đơn Rikkei Coffee.
Trả về một List[Drink] – không phải List[dict].
"""

from models.drink import Drink


def get_initial_menu() -> list:
    """
    Trả về danh sách menu mẫu.

    Returns:
        list[Drink]: Danh sách các Object Drink ban đầu.
    """
    return [
        Drink("CF01", "Cà phê sữa",     35_000),
        Drink("TS01", "Trà sữa matcha", 45_000),
        Drink("TD01", "Trà đào cam sả", 40_000),
    ]
