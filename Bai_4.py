product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
    },
]

while True:
    print("""
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
""")
    choice = int(input("Mời nhập lựa chọn: "))
    match choice:
        case 1:
            if len(product_list) == 0:
                print("\nDanh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for i, product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(
                        f"{i}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Trạng thái: {status}"
                    )

        case 2:
            product_id = input("\nNhập mã sản phẩm khách muốn mua: ").strip().upper()
            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
            if found_product is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue

            quantity_buy = input("Nhập số lượng khách mua: ").strip()

            if not quantity_buy.isdigit():
                print("Số lượng mua không hợp lệ")
                continue
            quantity_buy = int(quantity_buy)

            if quantity_buy <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            if quantity_buy > found_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue

            found_product["quantity"] -= quantity_buy
            found_product["sold"] += quantity_buy

            total_money = quantity_buy * found_product["price"]

            print("\nBán sản phẩm thành công")
            print(f"Khách cần thanh toán: {total_money}")

        case 3:
            product_id = input("\nNhập mã sản phẩm cần nhập thêm: ").strip().upper()

            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue

            quantity_import = input("Nhập số lượng nhập thêm: ").strip()

            if not quantity_import.isdigit():
                print("Số lượng nhập kho không hợp lệ")
                continue

            quantity_import = int(quantity_import)

            if quantity_import <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            found_product["quantity"] += quantity_import

            print("Nhập kho thành công")

        case 4:
            total_revenue = 0
            max_sold = 0
            best_seller = None

            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

            for i, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]

                total_revenue += revenue

                print(
                    f"{i}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product

            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"\nTổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: " f"{best_seller['product_name']}")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
