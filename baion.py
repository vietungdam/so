class Product:
    def __init__(self, product_id, name, import_price, quantity, storage_fee):
        self.__id = product_id
        self.__name = name
        self.__import_price = import_price
        self.__quantity = quantity
        self.__storage_fee = storage_fee
        self.__total_value = 0
        self.__stock_status = ""
        
        # Tự động tính toán khi khởi tạo
        self.calculate_total_value()
        self.classify_stock_status()

    # --- Properties cho ID ---
    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, value):
        self.__id = value

    # --- Properties cho Tên ---
    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    # --- Properties cho Giá nhập ---
    @property
    def import_price(self):
        return self.__import_price

    @import_price.setter
    def import_price(self, value):
        self.__import_price = value

    # --- Properties cho Số lượng ---
    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value

    # --- Properties cho Chi phí kho ---
    @property
    def storage_fee(self):
        return self.__storage_fee

    @storage_fee.setter
    def storage_fee(self, value):
        self.__storage_fee = value

    # --- Properties cho Thuộc tính tự động (Chỉ có getter) ---
    @property
    def total_value(self):
        return self.__total_value

    @property
    def stock_status(self):
        return self.__stock_status

    # --- Các phương thức xử lý ---
    def calculate_total_value(self):
        self.__total_value = (self.__import_price * self.__quantity) + self.__storage_fee

    def classify_stock_status(self):
        if self.__total_value < 9000000:
            self.__stock_status = "Thấp (An toàn)"
        elif 9000000 <= self.__total_value < 15000000:
            self.__stock_status = "Trung bình"
        elif 15000000 <= self.__total_value < 30000000:
            self.__stock_status = "Cao (Cần chú ý)"
        else:
            self.__stock_status = "Rất cao (Rủi ro ứ đọng vốn)"


class ProductManager:
    def __init__(self):
        self.products = []

    def show_all(self):
        if not self.products:
            print("Kho hàng hiện đang trống!")
            return
            
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<20} | {'Giá nhập':<15} | {'Số lượng':<10} | {'Chi phí kho':<15} | {'Tổng giá trị':<15} | {'Trạng thái tồn'}")
        print("-" * 115)
        for p in self.products:
            print(f"{p.id:<10} | {p.name:<20} | {p.import_price:<15.0f} | {p.quantity:<10} | {p.storage_fee:<15.0f} | {p.total_value:<15.0f} | {p.stock_status}")

    def add_product(self):
        print("\n--- Nhập sản phẩm mới ---")
        while True:
            pid = input("Nhập Mã SP: ").strip()
            if not pid:
                print("Lỗi: Mã SP không được để rỗng.")
                continue
            
            # SỬ DỤNG FOR...ELSE ĐỂ KIỂM TRA TRÙNG LẶP
            for p in self.products:
                if p.id == pid:
                    print("Lỗi: Mã SP đã tồn tại trong kho.")
                    break  # Nếu tìm thấy trùng, thoát vòng lặp for (không chạy vào else)
            else:
                # Nếu vòng lặp for chạy hết mà KHÔNG gặp lệnh break (không trùng ID)
                break  # Thoát vòng lặp while True để chuyển sang nhập Tên sản phẩm

        while True:
            name = input("Nhập Tên sản phẩm: ").strip()
            if not name:
                print("Lỗi: Tên sản phẩm không được để rỗng.")
                continue
            break

        while True:
            try:
                price = float(input("Nhập Giá nhập: "))
                if price <= 0:
                    print("Lỗi: Giá nhập phải lớn hơn 0.")
                    continue
                break
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")

        while True:
            try:
                quantity = int(input("Nhập Số lượng tồn kho (0-1000): "))
                if not (0 <= quantity <= 1000):
                    print("Lỗi: Số lượng phải là số nguyên từ 0 đến 1000.")
                    continue
                break
            except ValueError:
                print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

        while True:
            try:
                fee = float(input("Nhập Chi phí kho: "))
                if fee <= 0:
                    print("Lỗi: Chi phí kho phải lớn hơn 0.")
                    continue
                break
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")

        product = Product(pid, name, price, quantity, fee)
        self.products.append(product)
        print("=> Đã thêm sản phẩm thành công và hệ thống đã tự động phân loại.")

    def update_product(self):
        print("\n--- Cập nhật thông tin ---")
        pid = input("Nhập Mã SP cần cập nhật: ").strip()
        
        # SỬ DỤNG FOR...ELSE ĐỂ TÌM SẢN PHẨM
        product = None
        for p in self.products:
            if p.id == pid:
                product = p
                break  # Tìm thấy thì lưu lại và thoát vòng for
        else:
            # Nếu chạy hết danh sách mà không gặp break (không tìm thấy ID)
            print("Lỗi: Không tìm thấy sản phẩm có mã này.")
            return

        print("Nhập thông tin mới (nhấn Enter nếu muốn giữ nguyên giá trị cũ):")
        
        try:
            price_str = input(f"Giá nhập ({product.import_price}): ")
            if price_str.strip():
                price = float(price_str)
                if price > 0:
                    product.import_price = price
                else:
                    print("Giá nhập <= 0, bỏ qua cập nhật giá.")
        except ValueError:
            print("Nhập sai định dạng, bỏ qua cập nhật giá.")

        try:
            qty_str = input(f"Số lượng ({product.quantity}): ")
            if qty_str.strip():
                qty = int(qty_str)
                if 0 <= qty <= 1000:
                    product.quantity = qty
                else:
                    print("Số lượng không hợp lệ, bỏ qua cập nhật số lượng.")
        except ValueError:
            print("Nhập sai định dạng, bỏ qua cập nhật số lượng.")

        try:
            fee_str = input(f"Chi phí kho ({product.storage_fee}): ")
            if fee_str.strip():
                fee = float(fee_str)
                if fee > 0:
                    product.storage_fee = fee
                else:
                    print("Chi phí <= 0, bỏ qua cập nhật chi phí.")
        except ValueError:
            print("Nhập sai định dạng, bỏ qua cập nhật chi phí.")
        
        # Tự động tính toán lại
        product.calculate_total_value()
        product.classify_stock_status()
        print("=> Cập nhật thành công! Tổng giá trị và trạng thái đã được tính lại.")

    def delete_product(self):
        print("\n--- Xóa sản phẩm ---")
        pid = input("Nhập Mã SP cần xóa: ").strip()
        
        # SỬ DỤNG FOR...ELSE ĐỂ TÌM SẢN PHẨM
        product = None
        for p in self.products:
            if p.id == pid:
                product = p
                break
        else:
            print("Lỗi: Không tìm thấy sản phẩm có mã này.")
            return
            
        confirm = input("Bạn có chắc muốn xóa sản phẩm này khỏi hệ thống không? (Y/N): ").strip().lower()
        if confirm == 'y':
            self.products.remove(product)
            print("=> Đã xóa sản phẩm khỏi kho.")
        else:
            print("=> Hủy bỏ thao tác xóa.")

    def search_product(self):
        print("\n--- Tìm kiếm sản phẩm ---")
        keyword = input("Nhập tên sản phẩm cần tìm: ").strip().lower()
        
        results = []
        for p in self.products:
            if keyword in p.name.lower():
                results.append(p)
        
        if not results:
            print("Không tìm thấy sản phẩm nào khớp với từ khóa.")
            return
            
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<20} | {'Giá nhập':<15} | {'Số lượng':<10} | {'Chi phí kho':<15} | {'Tổng giá trị':<15} | {'Trạng thái tồn'}")
        print("-" * 115)
        for p in results:
            print(f"{p.id:<10} | {p.name:<20} | {p.import_price:<15.0f} | {p.quantity:<10} | {p.storage_fee:<15.0f} | {p.total_value:<15.0f} | {p.stock_status}")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm trong kho")
    print("2. Nhập sản phẩm mới vào kho")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm khỏi kho")
    print("5. Tìm kiếm sản phẩm theo tên")
    print("6. Thoát")
    print("=====================================")


def run_program():
    manager = ProductManager()
    
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        # Sử dụng Match...Case để điều hướng menu
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_product()
            case '3':
                manager.update_product()
            case '4':
                manager.delete_product()
            case '5':
                manager.search_product()
            case '6':
                print("Chương trình kết thúc. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")

if __name__ == "__main__":
    run_program()