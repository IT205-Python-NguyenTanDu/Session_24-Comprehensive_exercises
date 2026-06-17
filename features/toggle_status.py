"""
features/toggle_status.py
-------------------------
Chức năng 3: Cập nhật trạng thái kinh doanh của một đồ uống.
"""

from utils.validators import find_drink_by_code
from utils.display import print_error, print_info


def toggle_status(menu: list) -> None:
    """
    Tìm một Drink theo mã món, rồi đảo trạng thái kinh doanh.

    Args:
        menu (list[Drink]): Danh sách đồ uống hiện tại.
    """
    print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")

    code = input("Nhập mã món cần cập nhật: ").strip().upper()

    drink = find_drink_by_code(menu, code)

    if drink is None:
        print_error("Không tìm thấy món có mã này!")
        return

    # Gọi Instance Method của Drink để đảo trạng thái
    drink.toggle_available()

    print_info(
        f"Đã cập nhật trạng thái món {drink.code}.\n"
        f"   Trạng thái hiện tại: {drink.status_label()}"
    )
