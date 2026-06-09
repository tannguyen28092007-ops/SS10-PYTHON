cart_items = [
        ["P001", "Dien thoai iPhone 15", 1, 25000000],
        ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    user_choice = input(
        "==========Shoppe Cart Management System==========\n"
        "1. Xem chi tiết & Tính tổng tiền\n"
        "2. Thêm sản phẩm mới & Cộng dồn số lượng\n"
        "3. Cập nhật số lượng sản phẩm\n"
        "4. Xóa sản phẩm khỏi giỏ hàng\n"
        "5. Thoát chương trình\n"
        "===============================================\n"
        "Mời bạn chọn chức năng (1-5): "
    )
    if user_choice == "5":
        print("Thoát chương trình...")
        break

    if user_choice == "1":
        print("Bạn đã chọn chức năng Xem chi tiết & Tính tổng tiền")
    elif user_choice == 2:
        print("Bạn đã chọn chức năng Thêm sản phẩm mới & Cộng dồn số lượng")
    elif user_choice == 3:
        print("Bạn đã chọn chức năng Cập nhật số lượng sản phẩm")
    elif user_choice == 4:
        print("Bạn đã chọn chức năng Xóa sản phẩm khỏi giỏ hàng")
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
    