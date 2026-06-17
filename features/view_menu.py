"""
features/view_menu.py
---------------------
Chức năng 1: Xem danh sách đồ uống.
"""

from utils.display import print_drink_table


def view_menu(menu: list) -> None:
    """
    Hiển thị toàn bộ danh sách đồ uống trong thực đơn.

    Args:
        menu (list[Drink]): Danh sách đồ uống hiện tại.
    """
    print_drink_table(menu)
