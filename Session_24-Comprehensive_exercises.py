"""
main.py
-------
Điểm khởi chạy chương trình quản lý thực đơn Rikkei Coffee.

Cấu trúc project:
    rikkei_coffee/
    ├── main.py                     ← Điểm khởi chạy (file này)
    ├── models/
    │   ├── __init__.py
    │   └── drink.py                ← Class Drink (OOP core)
    ├── data/
    │   ├── __init__.py
    │   └── seed.py                 ← Dữ liệu mẫu khởi tạo
    ├── features/
    │   ├── __init__.py
    │   ├── view_menu.py            ← Chức năng 1: Xem danh sách
    │   ├── add_drink.py            ← Chức năng 2: Thêm đồ uống
    │   └── toggle_status.py        ← Chức năng 3: Cập nhật trạng thái
    └── utils/
        ├── __init__.py
        ├── display.py              ← Hàm in giao diện Terminal
        └── validators.py           ← Hàm validate & tìm kiếm
"""

from data.seed import get_initial_menu
from features import view_menu, add_drink, toggle_status
from utils.display import print_header, print_menu


def run() -> None:
    """Vòng lặp chính của chương trình."""

    # Khởi tạo menu từ dữ liệu mẫu (List[Drink])
    menu = get_initial_menu()

    print_header()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            view_menu(menu)

        elif choice == "2":
            add_drink(menu)

        elif choice == "3":
            toggle_status(menu)

        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!\n")
            break

        else:
            print("\n⚠️  Vui lòng chọn từ 1 đến 4!")


if __name__ == "__main__":
    run()
