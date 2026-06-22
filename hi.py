import abc
import logging

# Cấu hình logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

# ==========================================
# 1. THIẾT KẾ LỚP (CLASS DESIGN)
# ==========================================
class BaseDevice(abc.ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    def __init__(self, device_code, device_name):
        if not self.validate_device_code(device_code):
            raise ValueError("[Lỗi] (ERR-IOT-01): Mã thiết bị không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng tiền tố quy định.")
        self.device_code = device_code
        self._device_name = ""
        self.device_name = device_name
        self.__operating_hours = 0

    @property
    def device_name(self):
        return self._device_name

    @device_name.setter
    def device_name(self, value):
        self._device_name = " ".join(value.split()).upper()

    @property
    def operating_hours(self):
        return self.__operating_hours
    
    def add_operating_hours(self, hours):
        if not isinstance(hours, (int, float)) or hours <= 0:
            raise ValueError("[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")
        self.__operating_hours += hours

    @abc.abstractmethod
    def track_performance(self): pass

    @abc.abstractmethod
    def run_diagnostic(self): pass

    def __add__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError("[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống.")
        return self.operating_hours + other.operating_hours

    def __lt__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError("[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống.")
        return self.operating_hours < other.operating_hours

    @staticmethod
    def validate_device_code(device_code):
        return len(device_code) == 10 and device_code[0].isalpha()

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost


class ProductionRobot(BaseDevice):
    def __init__(self, device_code, device_name):
        super().__init__(device_code, device_name)
        self.completed_products = 0

    def add_products(self, amount):
        if not isinstance(amount, (int, float)) or amount < 0:
            raise ValueError("[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")
        self.completed_products += amount

    def track_performance(self):
        oee = (self.completed_products / (self.operating_hours * 100)) * 100 if self.operating_hours > 0 else 0.0
        logger.info(f"Tổng số giờ chạy tích lũy: {self.operating_hours} giờ.")
        logger.info(f"Chỉ số hiệu suất thiết bị tổng thể (OEE): {oee:.1f}%")

    def run_diagnostic(self):
        if self.completed_products > 10000:
            logger.warning("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")
            logger.warning(f"Kết quả chẩn đoán: Cảnh báo bảo dưỡng! Sản lượng {self.completed_products} vượt 10,000.")
            logger.warning(f"Định mức chi phí bảo trì hệ thống dự kiến: {self.base_maintenance_cost:,} VND")
        else:
            logger.info("Thiết bị hoạt động bình thường.")


class ThermalSensor(BaseDevice):
    def __init__(self, device_code, device_name):
        super().__init__(device_code, device_name)
        self.current_temperature = 25.0
        self.safety_threshold = 80.0

    def update_temperature(self, temp):
        try:
            temp = float(temp)
        except ValueError:
             raise ValueError("[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số.")
        self.current_temperature = temp

    def track_performance(self):
        logger.info(f"Tổng số giờ chạy tích lũy: {self.operating_hours} giờ.")
        logger.info(f"Nhiệt độ hiện tại: {self.current_temperature} độ C")

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            logger.warning("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")
            logger.warning(f"Kết quả chẩn đoán: Nguy hiểm: Vượt ngưỡng nhiệt! (Nhiệt độ hiện tại: {self.current_temperature} độ C / Ngưỡng an toàn: {self.safety_threshold} độ C)")
            logger.warning(f"Định mức chi phí bảo trì hệ thống dự kiến: {self.base_maintenance_cost:,} VND")
        else:
            logger.info("Nhiệt độ ổn định.")


class HybridSmartActuator(ProductionRobot, ThermalSensor):
    def __init__(self, device_code, device_name):
        BaseDevice.__init__(self, device_code, device_name)
        self.completed_products = 0
        self.current_temperature = 25.0
        self.safety_threshold = 80.0

    def track_performance(self):
        ProductionRobot.track_performance(self)
        logger.info(f"Nhiệt độ hiện tại: {self.current_temperature} độ C")

    def run_diagnostic(self):
        ProductionRobot.run_diagnostic(self)
        if self.current_temperature > self.safety_threshold:
            ThermalSensor.run_diagnostic(self)


# ==========================================
# 2. DUCK TYPING & CỔNG NGOẠI VI
# ==========================================
class MQTTEngineGateway:
    def process_stream(self, device):
        logger.info("[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        logger.info("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        logger.info(f"Dữ liệu của thiết bị {device.device_code} đã được đóng gói và xuất chuỗi luồng thành công.")

class ERPReportGateway:
    def process_stream(self, device):
        logger.info("[Hệ thống ERP]: Đang kết nối phân hệ quản trị...")
        logger.info("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        logger.info(f"Dữ liệu của thiết bị {device.device_code} đã được đồng bộ vào ERP.")

class InvalidGateway:
    pass

def export_telemetry_data(data_gateway, device_object):
    if not hasattr(data_gateway, 'process_stream') or not callable(getattr(data_gateway, 'process_stream')):
        logger.error("[Lỗi] (ERR-IOT-05): Xung đột kiến trúc! Không thể xuất dữ liệu do cấu hình cổng ngoại vi không tương thích.")
        return
    data_gateway.process_stream(device_object)


# ==========================================
# 3. KỊCH BẢN VẬN HÀNH DÙNG MATCH...CASE
# ==========================================
def main_menu():
    devices_list = []
    current_device = None

    while True:
        print("\n--- RIKKEI SMART FACTORY IOT SIMULATOR ---")
        print("1. Đăng ký & Khởi tạo thiết bị IoT mới")
        print("2. Xem thông tin thiết bị & Thứ tự kế thừa (MRO)")
        print("3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất")
        print("4. Thực thi quy trình tự chẩn đoán kỹ thuật (Diagnostic)")
        print("5. Cộng gộp thời gian tải & So sánh hao mòn")
        print("6. Xuất dữ liệu vận hành ra Cổng ngoại vi")
        print("7. Thoát chương trình")
        
        try:
            choice = int(input("Chọn chức năng (1-7): "))
            if choice < 1 or choice > 7:
                raise ValueError
        except ValueError:
            logger.error("[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 7.")
            continue

        # Cấu trúc điều hướng chính bằng Match...Case
        match choice:
            case 1:
                print("--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---")
                print("1. Production Robot (Robot sản xuất lắp ráp)")
                print("2. Thermal Sensor (Cảm biến nhiệt độ)")
                print("3. Hybrid Smart Actuator (Thiết bị truyền động lai)")
                
                type_choice = input("Chọn phân loại thiết bị (1-3): ")
                code = input("Nhập mã thiết bị 10 ký tự: ")
                
                try:
                    name = input("Nhập tên thiết bị: ")
                    
                    # Match...Case lồng nhau để phân loại thiết bị
                    match type_choice:
                        case '1': current_device = ProductionRobot(code, name)
                        case '2': current_device = ThermalSensor(code, name)
                        case '3': current_device = HybridSmartActuator(code, name)
                        case _:
                            logger.error("Lựa chọn loại thiết bị không hợp lệ.")
                            continue # Quay lại vòng lặp nếu chọn sai
                    
                    devices_list.append(current_device)
                    logger.info(f"[Thành công]: Đăng ký {current_device.__class__.__name__} thành công!")
                    logger.info(f"Tên thiết bị: {current_device.device_name}")
                except ValueError as e:
                    logger.error(e)

            # Guard clause bằng Match: Chặn các thao tác cần có thiết bị khi chưa khởi tạo
            case 2 | 3 | 4 | 6 if current_device is None:
                logger.error("[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")

            case 2:
                print("--- THÔNG TIN THIẾT BỊ HIỆN TẠI ---")
                print(f"Loại thiết bị: {current_device.__class__.__name__}")
                print(f"Nhà máy: {current_device.factory_name}")
                print(f"Mã thiết bị: {current_device.device_code}")
                print(f"Tên thiết bị: {current_device.device_name}")
                print(f"Số giờ vận hành: {current_device.operating_hours} giờ")
                
                if hasattr(current_device, 'completed_products'):
                    print(f"Sản phẩm hoàn thành: {current_device.completed_products} sản phẩm")
                if hasattr(current_device, 'current_temperature'):
                    print(f"Nhiệt độ hiện tại: {current_device.current_temperature} độ C")
                
                mro_names = [cls.__name__ for cls in current_device.__class__.mro()]
                print(f"[Hệ thống MRO]: {' -> '.join(mro_names)}")

            case 3:
                print("--- GHI NHẬN SỐ LIỆU VẬN HÀNH ---")
                try:
                    hours = float(input("Nhập số giờ chạy mới phát sinh: "))
                    current_device.add_operating_hours(hours)
                    
                    if isinstance(current_device, ProductionRobot):
                        prods = int(input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: "))
                        current_device.add_products(prods)
                    
                    if isinstance(current_device, ThermalSensor):
                        temp = float(input("Nhập nhiệt độ hiện tại mới nhất: "))
                        current_device.update_temperature(temp)

                    logger.info("[Thành công]: Đã cập nhật số liệu vận hành.")
                    current_device.track_performance()
                except ValueError as e:
                    logger.error(e if "ERR-IOT" in str(e) else "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")

            case 4:
                print("--- QUY TRÌNH TỰ CHẨN ĐOÁN LỖI KỸ THUẬT ---")
                current_device.run_diagnostic()

            case 5:
                if len(devices_list) < 2:
                    logger.error("[Lỗi] Cần ít nhất 2 thiết bị trong hệ thống để so sánh. Hãy đăng ký thêm (Chức năng 1).")
                    continue
                
                print("--- KIỂM KÊ & SO SÁNH TẢI (OPERATOR OVERLOADING) ---")
                print(f"Thiết bị hiện tại (A): {current_device.device_code} (Số giờ chạy: {current_device.operating_hours} giờ)")
                print("Danh sách thiết bị khác:")
                for idx, dev in enumerate(devices_list):
                    if dev != current_device:
                        print(f"[{idx}] {dev.device_code} ({dev.device_name} - Số giờ chạy: {dev.operating_hours} giờ)")
                
                try:
                    b_idx = int(input("Chọn Index thiết bị đối ứng (B): "))
                    dev_b = devices_list[b_idx]
                    
                    if current_device < dev_b:
                        logger.info("[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A ÍT HƠN thiết bị B.")
                    else:
                        logger.info("[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A LỚN HƠN HOẶC BẰNG thiết bị B.")
                    
                    total_hours = current_device + dev_b
                    logger.info(f"[Kết quả Tổng hợp (__add__)]: Tổng thời gian tải vận hành của cả 2 thiết bị là: {total_hours} giờ.")
                except (ValueError, IndexError):
                    logger.error("Lựa chọn không hợp lệ.")
                except TypeError as e:
                    logger.error(e)

            case 6:
                print("--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")
                print("1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)")
                print("2. Đồng bộ số liệu vào hệ thống quản trị ERP")
                print("3. Giả lập cổng lỗi (Test Duck Typing Error)")
                
                gw_choice = input("Chọn cổng kết nối ngoại vi (1-3): ")
                
                # Áp dụng Match...Case cho Gateway
                match gw_choice:
                    case '1': export_telemetry_data(MQTTEngineGateway(), current_device)
                    case '2': export_telemetry_data(ERPReportGateway(), current_device)
                    case '3': export_telemetry_data(InvalidGateway(), current_device)
                    case _: logger.error("Lựa chọn cổng không hợp lệ.")

            case 7:
                logger.info("Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị Rikkei Smart Factory IoT Pro!")
                break

if __name__ == "__main__":
    main_menu()