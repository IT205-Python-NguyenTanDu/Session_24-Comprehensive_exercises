"""
features/add_drink.py
---------------------
Chức năng 2: Thêm đồ uống mới vào thực đơn.
"""

from models.drink import Drink
from utils.validators import is_valid_price, is_duplicate_code
from utils.display import print_success, print_error


def add_drink(menu: list) -> None:
    """
    Nhận input từ người dùng, validate, rồi thêm Drink mới vào menu.

    Args:
        menu (list[Drink]): Danh sách đồ uống hiện tại (được cập nhật in-place).
    """
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")

    code = input("Nhập mã món  : ").strip().upper()

    # ── Kiểm tra mã trùng ──────────────────────────────────────────────────
    if is_duplicate_code(menu, code):
        print_error("Mã món đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên món : ").strip()

    price_str = input("Nhập giá bán : ").strip()

    # ── Kiểm tra giá hợp lệ ────────────────────────────────────────────────
    if not is_valid_price(price_str):
        print_error("Giá bán không hợp lệ!")
        return

    # ── Tạo Object Drink và thêm vào danh sách ─────────────────────────────
    new_drink = Drink(code, name, float(price_str))
    menu.append(new_drink)

    print_success(f"Đã thêm món '{name}' vào thực đơn!")
