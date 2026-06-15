class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def display_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món':<10}{'Tên món':<25}{'Giá bán':<12}{'Trạng thái'}")
    print("-" * 60)

    for drink in menu:
        status = "Đang bán" if drink.is_available else "Ngừng bán"

        print(
            f"{drink.code:<10}"
            f"{drink.name:<25}"
            f"{drink.price:<12}"
            f"{status}"
        )


def add_drink():
    code = input("Nhập mã món: ").strip()

    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món: ").strip()

    try:
        price = float(input("Nhập giá bán: "))

        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    new_drink = Drink(code, name, price)
    menu.append(new_drink)

    print(f"Thành công: Đã thêm món {name} vào thực đơn!")



while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ").strip()

    match choice:
        case "1":
            display_menu()

        case "4":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ!")