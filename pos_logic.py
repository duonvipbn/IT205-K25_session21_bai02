"""pos_logic.py: Chứa dữ liệu thực đơn và logic xử lý chính của POS."""

import logging

# Cấu hình logging hiển thị trực tiếp ra Terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Thực đơn mặc định của hệ thống
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


def add_to_order(current_order: list, drink_code: str, quantity_str: str) -> None:
    """Kiểm tra tính hợp lệ của dữ liệu đầu vào và thêm món vào giỏ hàng.
    
    Sử dụng các thông điệp lỗi dạng chuỗi để phân biệt thay vì dùng Custom Class.
    """

    clean_code = drink_code.strip().upper()


    try:
        quantity = int(quantity_str)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        raise ValueError("INVALID_FORMAT")


    if clean_code not in DRINK_MENU:
        logging.warning("ItemNotFoundError - Code: %s", clean_code)
        raise ValueError(f"ITEM_NOT_FOUND:{clean_code}")


    if quantity <= 0:
        logging.warning("InvalidQuantityError - Quantity: %d", quantity)
        raise ValueError(f"INVALID_QUANTITY:{quantity}")


    logging.info("Added %d of %s to order", quantity, clean_code)
    

    for item in current_order:
        if item["code"] == clean_code:
            item["quantity"] += quantity
            return

  
    current_order.append({
        "code": clean_code,
        "name": DRINK_MENU[clean_code]["name"],
        "price": DRINK_MENU[clean_code]["price"],
        "quantity": quantity
    })


def calculate_total(current_order: list) -> int:
    """Tính tổng tiền của tất cả các món hiện có trong giỏ hàng."""
    return sum(item["price"] * item["quantity"] for item in current_order)