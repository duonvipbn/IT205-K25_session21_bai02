"""main.py: Giao diện điều khiển CLI tương tác với nhân viên thu ngân."""

import logging
from pos_logic import DRINK_MENU, add_to_order, calculate_total


def display_menu_cli():
    """Hiển thị bảng chức năng chính."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def show_drink_menu():
    """Chức năng 1: Hiển thị thực đơn đồ uống hiện có."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")


def handle_add_to_order(current_order):
    """Chức năng 2: Nhập liệu món ăn và bẫy lỗi dựa trên chuỗi thông điệp."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ")
    quantity_str = input("Nhập số lượng: ")

    try:
        add_to_order(current_order, drink_code, quantity_str)
        clean_code = drink_code.strip().upper()
        print(f"Đã thêm {quantity_str.strip()} x {DRINK_MENU[clean_code]['name']} vào giỏ hàng.")
    except ValueError as e:
        error_msg = str(e)
        
        # Phân tích chuỗi lỗi trả về để in thông báo tương ứng
        if error_msg == "INVALID_FORMAT":
            print("Vui lòng nhập số lượng là một số nguyên!")
        elif error_msg.startswith("ITEM_NOT_FOUND"):
            print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        elif error_msg.startswith("INVALID_QUANTITY"):
            print("Số lượng phải lớn hơn 0!")


def show_current_order(current_order):
    """Chức năng 3: Hiển thị giỏ hàng hiện tại (Đã sửa lỗi format số lượng lớn)."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return False

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<10} | {'Số lượng':<8} | Thành tiền")
    print("-" * 68)
    
    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        
        price_str = f"{item['price']:,}"
        subtotal_str = f"{subtotal:,}"
        
        print(f"{item['code']:<6} | {item['name']:<20} | {price_str:<10} | {item['quantity']:<8} | {subtotal_str} VNĐ")
        
    print("-" * 68)
    total_price = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_price:,} VNĐ")
    return True


def handle_checkout(current_order):
    """Chức năng 4: Xác nhận thanh toán và làm rỗng giỏ hàng giải phóng RAM."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- THANH TOÁN ---")
    total_price = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_price:,} VNĐ")
    
    confirm = input(f"Xác nhận thanh toán {total_price:,} VNĐ? (y/n): ").strip().lower()
    
    if confirm == 'y':
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        current_order.clear()  # Làm trống giỏ hàng trong RAM
        print("Giỏ hàng đã được làm trống.")
    elif confirm == 'n':
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    """Vòng lặp chạy chương trình chính."""
    current_order = []
    while True:
        display_menu_cli()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_drink_menu()
        elif choice == "2":
            handle_add_to_order(current_order)
        elif choice == "3":
            show_current_order(current_order)
        elif choice == "4":
            handle_checkout(current_order)
        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn từ 1 đến 5!")


if __name__ == "__main__":
    main()