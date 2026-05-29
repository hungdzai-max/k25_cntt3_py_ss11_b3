"""
================================================================================
=====               PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP HỆ THỐNG YODY             =====
================================================================================

1. PHÂN TÍCH INPUT / OUTPUT (I/O):
   - Trạng thái hệ thống: Biến `product_list` lưu trữ danh sách các dictionary.
   - Nhập lựa chọn menu: Input: chuỗi (str) -> Output: Thực hiện hàm tương ứng.
   - Chức năng 1 (Hiển thị): Input: Không có -> Output: Chuỗi danh sách SP hoặc thông báo trống.
   - Chức năng 2 (Thêm): Input: mã, tên, giá, số lượng (str) -> Output: Dict mới trong list hoặc báo lỗi.
   - Chức năng 3 (Cập nhật): Input: mã SP cần sửa, các thông tin mới -> Output: Thay đổi thông tin dict.
   - Chức năng 4 (Xóa): Input: mã SP cần xóa -> Output: Loại bỏ dict khỏi list.
   - Chức năng 5 (Thoát): Dừng vòng lặp True.

2. CHIẾN LƯỢC XỬ LÝ EDGE CASES (BẪY DỮ LIỆU):
   - Bẫy 1 (Khoảng trắng/Chữ thường): Dùng `.strip().upper()` để chuẩn hóa mã sản phẩm trước khi xử lý.
   - Bẫy 2 (Trùng mã): Duyệt qua list, nếu mã chuẩn hóa trùng với mã đã có -> Báo lỗi "Mã sản phẩm bị trùng".
   - Bẫy 3 (Mã không tồn tại): Gắn cờ tìm kiếm (found_product = None), nếu sau khi duyệt vẫn là None -> Báo lỗi.
   - Bẫy 4 (Giá/Số lượng lỗi): Dùng `.isdigit()` check chuỗi số nguyên, sau đó ép kiểu int và check > 0.
   - Bẫy 5 (Sai menu): Dùng nhánh `else` cuối cùng trong cấu trúc if-elif-else để bắt các lựa chọn ngoài 1-5.

3. THIẾT KẾ THUẬT TOÁN (PSEUDOCODE):
   Khởi tạo product_list
   Vòng lặp Vô hạn (while True):
        Hiển thị menu -> Nhập choice
        Nếu choice == "1": Duyệt list và in định dạng. Nếu rỗng báo rỗng.
        Nếu choice == "2": Nhập thông tin -> Chuẩn hóa mã -> Check trùng -> Check số dương -> Append.
        Nếu choice == "3": Nhập mã -> Chuẩn hóa -> Tìm kiếm -> Nếu thấy thì nhập mới -> Check số -> Cập nhật.
        Nếu choice == "4": Nhập mã -> Chuẩn hóa -> Tìm kiếm -> Nếu thấy thì xóa (remove).
        Nếu choice == "5": In "Thoát chương trình" -> Break.
        Khác: In "Lựa chọn không hợp lệ, vui lòng nhập lại!".
================================================================================
"""

# Khởi tạo danh sách sản phẩm ban đầu của Yody
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

# Vòng lặp chính duy trì giao diện menu tương tác liên tục
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    # Nhập lựa chọn và xóa khoảng trắng thừa
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    # --- CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH SẢN PHẨM ---
    if choice == "1":
        # Kiểm tra danh sách trống hay không
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            # Duyệt qua từng sản phẩm và đánh số thứ tự từ 1 (start=1)
            for index, product in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {product['product_id']} | "
                      f"Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | "
                      f"Số lượng: {product['quantity']}")
                      
    # --- CHỨC NĂNG 2: THÊM SẢN PHẨM MỚI ---
    elif choice == "2":
        input_id = input("Nhập mã sản phẩm: ")
        # [Xử lý Bẫy 1]: Loại bỏ khoảng trắng ở hai đầu và chuyển sang chữ in hoa
        clean_id = input_id.strip().upper()
        
        # [Xử lý Bẫy 2]: Thuật toán kiểm tra trùng mã sản phẩm bằng vòng lặp
        is_duplicate = False
        for product in product_list:
            if product["product_id"] == clean_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue  # Kết thúc lượt này, quay lại menu ngay lập tức
            
        name = input("Nhập tên sản phẩm: ").strip()
        price_str = input("Nhập giá sản phẩm: ").strip()
        quantity_str = input("Nhập số lượng sản phẩm: ").strip()
        
        # [Xử lý Bẫy 4]: Kiểm tra định dạng số nguyên và điều kiện số dương (> 0)
        if not (price_str.isdigit() and quantity_str.isdigit()):
            print("Giá/Số lượng không hợp lệ")
            continue
            
        price = int(price_str)
        quantity = int(quantity_str)
        
        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue
            
        # Thêm sản phẩm mới vào danh sách khi các điều kiện đã thỏa mãn
        new_product = {
            "product_id": clean_id,
            "product_name": name,
            "price": price,
            "quantity": quantity
        }
        product_list.append(new_product)
        print("Thêm sản phẩm thành công")
        
    # --- CHỨC NĂNG 3: CẬP NHẬT THÔNG TIN SẢN PHẨM ---
    elif choice == "3":
        input_id = input("Nhập mã sản phẩm cần cập nhật: ")
        # [Xử lý Bẫy 1]: Chuẩn hóa mã nhập vào để tìm kiếm chính xác
        clean_id = input_id.strip().upper()
        
        # Thao tác tìm kiếm sản phẩm theo mã định danh (ID)
        found_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                found_product = product
                break
                
        # [Xử lý Bẫy 3]: Báo lỗi nếu không tìm thấy phần tử cần sửa
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            new_name = input("Nhập tên sản phẩm mới: ").strip()
            new_price_str = input("Nhập giá sản phẩm mới: ").strip()
            new_quantity_str = input("Nhập số lượng mới: ").strip()
            
            # [Xử lý Bẫy 4]: Kiểm tra tính hợp lệ của dữ liệu số mới cập nhật
            if not (new_price_str.isdigit() and new_quantity_str.isdigit()):
                print("Giá/Số lượng không hợp lệ")
                continue
                
            new_price = int(new_price_str)
            new_quantity = int(new_quantity_str)
            
            if new_price <= 0 or new_quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue
                
            # Ghi đè cập nhật giá trị mới vào dictionary nằm trong danh sách
            found_product["product_name"] = new_name
            found_product["price"] = new_price
            found_product["quantity"] = new_quantity
            print("Cập nhật sản phẩm thành công")
            
    # --- CHỨC NĂNG 4: XÓA SẢN PHẨM THEO MÃ ---
    elif choice == "4":
        input_id = input("Nhập mã sản phẩm cần xóa: ")
        # [Xử lý Bẫy 1]: Chuẩn hóa chuỗi nhập từ người dùng
        clean_id = input_id.strip().upper()
        
        # Tìm kiếm sản phẩm cần xóa trong danh sách
        found_product = None
        for product in product_list:
            if product["product_id"] == clean_id:
                found_product = product
                break
                
        # [Xử lý Bẫy 3]: Báo lỗi nếu mã sản phẩm không tồn tại trong hệ thống
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            # Dùng phương thức remove() để xóa phần tử dictionary khỏi danh sách
            product_list.remove(found_product)
            print("Xóa sản phẩm thành công!")
            
    # --- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---
    elif choice == "5":
        print("Thoát chương trình.")
        break  # Bẻ gãy vòng lặp while True để kết thúc ứng dụng
        
    # --- [XỬ LÝ BẪY 5]: NGƯỜI DÙNG NHẬP SAI LỰA CHỌN MENU ---
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
