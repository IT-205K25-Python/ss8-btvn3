# HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS
# Bài tập xử lý chuỗi cơ bản trong Python

# Biến lưu đơn hàng hiện tại, dùng lại cho chức năng 3 và 4
current_order = None


def is_blank(value):
    # Kiểm tra chuỗi rỗng hoặc chỉ toàn khoảng trắng
    return value.strip() == ""


def normalize_spaces(value):
    # Chuẩn hóa khoảng trắng: bỏ khoảng trắng thừa giữa các từ
    return " ".join(value.strip().split())


def normalize_name(name):
    # Chuẩn hóa tên: bỏ khoảng trắng thừa và viết hoa chữ cái đầu mỗi từ
    return normalize_spaces(name).title()


def count_words(text):
    # Đếm số từ trong chuỗi sau khi loại bỏ khoảng trắng thừa
    if is_blank(text):
        return 0

    return len(text.strip().split())


def input_required(field_name):
    # Nhập dữ liệu bắt buộc, không cho phép bỏ trống
    while True:
        value = input(f"Nhập {field_name}: ")

        if is_blank(value):
            print(f"{field_name} không được bỏ trống")
        else:
            return value


def input_order():
    # Nhập đầy đủ thông tin đơn hàng
    sender_name = input_required("tên người gửi")
    sender_phone = input_required("số điện thoại người gửi")
    pickup_address = input_required("địa chỉ lấy hàng")

    receiver_name = input_required("tên người nhận")
    receiver_phone = input_required("số điện thoại người nhận")
    delivery_address = input_required("địa chỉ giao hàng")

    note = input_required("ghi chú giao hàng")

    # Lưu dữ liệu đơn hàng vào dictionary để dùng lại
    order = {
        "sender_name": sender_name,
        "sender_phone": sender_phone,
        "pickup_address": pickup_address,
        "receiver_name": receiver_name,
        "receiver_phone": receiver_phone,
        "delivery_address": delivery_address,
        "note": note,
    }

    return order


def show_order_report(order):
    # Xử lý và in báo cáo thống kê đơn hàng
    normalized_sender_name = normalize_name(order["sender_name"])
    normalized_receiver_name = normalize_name(order["receiver_name"])

    normalized_pickup_address = normalize_spaces(order["pickup_address"])
    normalized_delivery_address = normalize_spaces(order["delivery_address"])

    normalized_note = order["note"].strip()

    print("\n========== BÁO CÁO THỐNG KÊ ĐƠN HÀNG ==========")
    print(f"Tên người gửi sau chuẩn hóa: {normalized_sender_name}")
    print(f"Tên người nhận sau chuẩn hóa: {normalized_receiver_name}")
    print(f"Địa chỉ lấy hàng sau chuẩn hóa: {normalized_pickup_address}")
    print(f"Địa chỉ giao hàng sau chuẩn hóa: {normalized_delivery_address}")
    print(f"Ghi chú sau khi loại bỏ khoảng trắng: {normalized_note}")
    print(f"Độ dài ghi chú giao hàng: {len(normalized_note)}")
    print(f"Số lượng từ trong ghi chú giao hàng: {count_words(normalized_note)}")
    print(f"Ghi chú dạng chữ thường: {normalized_note.lower()}")
    print(f"Ghi chú dạng chữ hoa: {normalized_note.upper()}")
    print("================================================\n")


def normalize_order_code():
    # Chuẩn hóa mã đơn hàng theo quy tắc của đề bài
    order_code = input_required("mã đơn hàng")

    # Bỏ khoảng trắng đầu/cuối
    normalized_code = order_code.strip()

    # Chuyển khoảng trắng ở giữa thành dấu gạch ngang
    normalized_code = "-".join(normalized_code.split())

    # Chuyển toàn bộ sang chữ hoa
    normalized_code = normalized_code.upper()

    # Nếu chưa có tiền tố GRAB- thì thêm vào đầu
    if not normalized_code.startswith("GRAB-"):
        normalized_code = "GRAB-" + normalized_code

    print("\n========== CHUẨN HÓA MÃ ĐƠN HÀNG ==========")
    print(f"Mã đơn hàng ban đầu: {order_code}")
    print(f"Mã đơn hàng sau chuẩn hóa: {normalized_code}")
    print("===========================================\n")


def is_valid_phone(phone):
    # Số điện thoại phải chỉ chứa chữ số
    if not phone.isdigit():
        print("Số điện thoại không hợp lệ")
        return False

    # Số điện thoại phải đúng 10 ký tự
    if len(phone) != 10:
        print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
        return False

    return True


def mask_phone(phone):
    # Ẩn số điện thoại: giữ 3 số đầu và 2 số cuối
    return phone[:3] + "*****" + phone[-2:]


def hide_customer_phone(order):
    # Ẩn SĐT người gửi và người nhận trong đơn hàng hiện tại
    sender_phone = order["sender_phone"].strip()
    receiver_phone = order["receiver_phone"].strip()

    print("\n========== ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG ==========")

    if is_valid_phone(sender_phone):
        print(f"SĐT người gửi: {mask_phone(sender_phone)}")

    if is_valid_phone(receiver_phone):
        print(f"SĐT người nhận: {mask_phone(receiver_phone)}")

    print("=================================================\n")


def search_and_replace_note(order):
    # Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng
    note = order["note"].strip()

    if is_blank(note):
        print("Chưa có ghi chú giao hàng để tìm kiếm")
        return

    keyword = input_required("từ khóa cần tìm")
    replacement = input_required("từ khóa thay thế")

    # Đếm số lần xuất hiện của từ khóa
    count = note.count(keyword)

    print("\n========== TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ==========")

    if count == 0:
        print("Không tìm thấy từ khóa cần tìm trong ghi chú giao hàng")
    else:
        new_note = note.replace(keyword, replacement)

        # Cập nhật lại ghi chú mới vào đơn hàng
        order["note"] = new_note

        print(f"Số lần xuất hiện của từ khóa: {count}")
        print(f"Ghi chú đơn hàng sau khi thay thế: {new_note}")

    print("==================================================\n")


def show_menu():
    # In giao diện menu chương trình
    print("+==============================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS       |")
    print("+==============================================================+")
    print("|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê             |")
    print("|  2. Chuẩn hóa mã đơn hàng                                     |")
    print("|  3. Ẩn số điện thoại khách hàng                               |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng       |")
    print("|  5. Thoát chương trình                                        |")
    print("+==============================================================+")


def input_menu_choice():
    # Nhập lựa chọn menu, bắt lỗi không phải số hoặc ngoài 1-5
    while True:
        choice = input("> Mời bạn chọn chức năng (1-5): ")

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.\n")
            continue

        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.\n")
            continue

        return choice


def main():
    # Hàm chính điều khiển toàn bộ chương trình
    global current_order

    while True:
        show_menu()
        choice = input_menu_choice()

        if choice == 1:
            current_order = input_order()
            show_order_report(current_order)

        elif choice == 2:
            normalize_order_code()

        elif choice == 3:
            if current_order is None:
                print("Chưa có dữ liệu đơn hàng. Vui lòng nhập đơn hàng trước.\n")
            else:
                hide_customer_phone(current_order)

        elif choice == 4:
            if current_order is None:
                print("Chưa có ghi chú giao hàng để tìm kiếm\n")
            else:
                search_and_replace_note(current_order)

        elif choice == 5:
            print("Thoát chương trình")
            break


# Chạy chương trình
main()
