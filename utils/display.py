"""
utils/display.py
----------------
Các hàm tiện ích hiển thị giao diện Terminal.
"""

COL_CODE  = 6
COL_NAME  = 18
COL_PRICE = 10
COL_STATE = 10
SEPARATOR = "-" * 52


def print_header() -> None:
    """In tiêu đề hệ thống."""
    print("\n" + "=" * 52)
    print("  HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE")
    print("=" * 52)


def print_menu() -> None:
    """In menu chính."""
    print("\n1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("=" * 52)


def print_drink_table(menu: list) -> None:
    """
    In bảng danh sách đồ uống.

    Args:
        menu (list[Drink]): Danh sách đồ uống cần hiển thị.
    """
    print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")

    # Tiêu đề cột
    header = (
        f"{'Mã món':<{COL_CODE}} | "
        f"{'Tên món':<{COL_NAME}} | "
        f"{'Giá bán':>{COL_PRICE}} | "
        f"{'Trạng thái':<{COL_STATE}}"
    )
    print(header)
    print(SEPARATOR)

    if not menu:
        print("  (Chưa có đồ uống nào trong thực đơn)")
        return

    for drink in menu:
        row = (
            f"{drink.code:<{COL_CODE}} | "
            f"{drink.name:<{COL_NAME}} | "
            f"{drink.price:>{COL_PRICE},} | "   # lấy qua @property
            f"{drink.status_label():<{COL_STATE}}"
        )
        print(row)


def print_success(msg: str) -> None:
    print(f"\n✅  Thành công: {msg}")


def print_error(msg: str) -> None:
    print(f"\n❌  Lỗi: {msg}")


def print_info(msg: str) -> None:
    print(f"\nℹ️   {msg}")
