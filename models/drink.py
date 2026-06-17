"""
models/drink.py
---------------
Class Drink đại diện cho một món đồ uống trong thực đơn Rikkei Coffee.
"""


class Drink:
    def __init__(self, code: str, name: str, price: float):
        """
        Khởi tạo một món đồ uống mới.

        Args:
            code  (str)  : Mã món, ví dụ "CF01"
            name  (str)  : Tên món, ví dụ "Cà phê sữa"
            price (float): Giá bán, phải > 0
        """
        self.code = code
        self.name = name
        self.__price = price          # private – không truy cập trực tiếp từ ngoài
        self.is_available = True      # mặc định đang bán khi mới tạo

    # ─── Property ────────────────────────────────────────────────────────────

    @property
    def price(self) -> float:
        """Trả về giá bán (read-only từ bên ngoài)."""
        return self.__price

    # ─── Instance Methods ─────────────────────────────────────────────────────

    def toggle_available(self) -> None:
        """Đảo trạng thái kinh doanh: Đang bán ↔ Ngừng bán."""
        self.is_available = not self.is_available

    def status_label(self) -> str:
        """Trả về nhãn trạng thái tiếng Việt."""
        return "Đang bán" if self.is_available else "Ngừng bán"

    def __repr__(self) -> str:
        return (
            f"Drink(code={self.code!r}, name={self.name!r}, "
            f"price={self.__price}, available={self.is_available})"
        )
