# ☕ Rikkei Coffee – Hệ Thống Quản Lý Thực Đơn

## 📁 Cấu trúc thư mục

```
rikkei_coffee/
├── main.py                  ← Điểm khởi chạy duy nhất
│
├── models/
│   ├── __init__.py
│   └── drink.py             ← Class Drink (toàn bộ OOP core)
│
├── data/
│   ├── __init__.py
│   └── seed.py              ← Dữ liệu mẫu ban đầu
│
├── features/
│   ├── __init__.py
│   ├── view_menu.py         ← Chức năng 1: Xem danh sách
│   ├── add_drink.py         ← Chức năng 2: Thêm đồ uống
│   └── toggle_status.py     ← Chức năng 3: Đổi trạng thái
│
└── utils/
    ├── __init__.py
    ├── display.py           ← Hàm in giao diện Terminal
    └── validators.py        ← Hàm kiểm tra & tìm kiếm
```

---

## 🚀 Cách chạy

```bash
cd rikkei_coffee
python main.py
```

---

## 🗺️ Sơ đồ luồng dữ liệu (Pageback)

Dưới đây là cách dữ liệu `menu` (List[Drink]) lưu trữ và đi xuyên qua các file:

```
main.py
  │
  ├─► data/seed.py
  │       └─ get_initial_menu()
  │              └─ trả về List[Drink]  ←──────────── lưu trữ tại đây
  │                      ↑
  │               models/drink.py
  │                  class Drink(...)
  │
  ├─► features/view_menu.py
  │       └─ view_menu(menu)
  │              └─ utils/display.py → print_drink_table(menu)
  │                       └─ drink.price       ← qua @property
  │                       └─ drink.status_label()
  │
  ├─► features/add_drink.py
  │       └─ add_drink(menu)
  │              ├─ utils/validators.py → is_duplicate_code(menu, code)
  │              ├─ utils/validators.py → is_valid_price(price_str)
  │              └─ menu.append(Drink(code, name, price))  ← cập nhật List
  │
  └─► features/toggle_status.py
          └─ toggle_status(menu)
                 ├─ utils/validators.py → find_drink_by_code(menu, code)
                 └─ drink.toggle_available()   ← gọi method trên Object
```

---

## 💾 Hướng dẫn Pageback – Lưu trữ dữ liệu

### Hiện tại: Lưu trong RAM (in-memory)

```
menu = get_initial_menu()   # List[Drink] sống trong RAM
```

Khi thoát chương trình → dữ liệu **mất hết**.

---

### Cách mở rộng: Lưu ra file JSON

Thêm 2 hàm vào `data/storage.py`:

```python
# data/storage.py
import json
from models.drink import Drink

FILE_PATH = "data/menu.json"

def save_menu(menu: list) -> None:
    """Ghi List[Drink] ra file JSON."""
    data = [
        {
            "code": d.code,
            "name": d.name,
            "price": d.price,           # lấy qua @property
            "is_available": d.is_available,
        }
        for d in menu
    ]
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_menu() -> list:
    """Đọc file JSON và trả về List[Drink]."""
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        menu = []
        for item in data:
            drink = Drink(item["code"], item["name"], item["price"])
            drink.is_available = item["is_available"]
            menu.append(drink)
        return menu
    except FileNotFoundError:
        return []          # lần đầu chạy → trả về list rỗng
```

Trong `main.py`, thay `get_initial_menu()` bằng:

```python
from data.storage import load_menu, save_menu

menu = load_menu() or get_initial_menu()   # load file, nếu rỗng dùng seed

# ... vòng lặp while True ...

# Trước khi thoát (choice == "4"):
save_menu(menu)
```

---

## 🔑 Nguyên tắc OOP được áp dụng

| Nguyên tắc       | Áp dụng ở đâu |
|-----------------|----------------|
| Encapsulation   | `__price` là private, chỉ đọc qua `@property` |
| Abstraction     | Mỗi chức năng nằm trong 1 file riêng, `main.py` chỉ gọi hàm |
| Single Responsibility | Mỗi file chỉ làm 1 việc duy nhất |
| Instance Method | `toggle_available()`, `status_label()` trên Object Drink |

---

## ✅ Luồng thực thi mẫu

```
python main.py
  → load menu (3 món mẫu)
  → hiển thị menu chính

Chọn 1 → view_menu(menu) → in bảng 3 dòng
Chọn 2 → add_drink(menu) → nhập CF02/Bạc xỉu/30000 → menu có 4 món
Chọn 3 → toggle_status(menu) → nhập CF01 → Đang bán → Ngừng bán
Chọn 4 → thoát
```
