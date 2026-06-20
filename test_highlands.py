"""test_highlands.py: Kiểm thử đơn vị sử dụng lệnh khẳng định assert thuần túy (Không dùng class)."""

from pos_logic import add_to_order, calculate_total


def test_calculate_total():
    """Kiểm thử tính chính xác của hàm tính tổng tiền."""

    mock_order = [
        {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},
        {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1}
    ]
    result = calculate_total(mock_order)
    

    assert result == 125000, f"Lỗi! Tính sai tổng tiền, tính ra: {result}"


def test_invalid_quantity():
    """Kiểm thử xem hệ thống có chặn và ném đúng mã lỗi khi nhập số lượng sai không."""
    mock_order = []
    

    try:
        add_to_order(mock_order, "T1", "-1")
        assert False, "Lỗi: Hàm không chặn được số lượng âm!"
    except ValueError as e:
      
        assert "INVALID_QUANTITY" in str(e), f"Sai thông điệp lỗi khi nhập số âm: {e}"

   
    try:
        add_to_order(mock_order, "T1", "0")
        assert False, "Lỗi: Hàm không chặn được số lượng bằng 0!"
    except ValueError as e:
  
        assert "INVALID_QUANTITY" in str(e), f"Sai thông điệp lỗi khi nhập số 0: {e}"



if __name__ == "__main__":
    print("=== ĐANG CHẠY KIỂM THỬ TỰ ĐỘNG (ASSERT THUẦN TÚY) ===")
    test_calculate_total()
    test_invalid_quantity()
    print("Chúc mừng! Tất cả các test cases đều chính xác (OK).")