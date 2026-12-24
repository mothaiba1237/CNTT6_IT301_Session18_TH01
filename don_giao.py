"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [("07:45", "LC1002"), ("09:30", "LC1004"), ("10:00", "LC1005"), ("13:20", "LC1007")]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    normalized_code = code.strip().upper()
    if (len(normalized_code) != 6 or normalized_code[:2] != "LC"
            or not normalized_code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")
    return normalized_code


def add_order(store, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.

    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    normalized_code = check_code(code)
    normalized_time = check_time(time_text)

    # Không cho phép mã đơn đã tồn tại ở bất kỳ kho nào.
    for order_time, order_code in store:
        if order_code.upper() == normalized_code:
            raise ValueError("Mã đơn đã có: " + normalized_code)
    for order_time, order_code in other:
        if order_code.upper() == normalized_code:
            raise ValueError("Mã đơn đã có: " + normalized_code)

    # Chỉ thêm vào cuối để giữ nguyên thứ tự đã xếp của kho.
    if store and normalized_time < store[-1][0]:
        raise ValueError(
            "Giờ giao không được sớm hơn đơn cuối của kho (" + store[-1][0] + ")"
        )

    store.append((normalized_time, normalized_code))
    return normalized_code


def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    merged = []
    i = 0
    j = 0
    comparisons = 0

    # So sánh hai phần tử đầu chưa được lấy của hai kho.
    while i < len(store_a) and j < len(store_b):
        comparisons += 1
        if store_a[i][0] <= store_b[j][0]:
            merged.append(store_a[i])
            i += 1
        else:
            merged.append(store_b[j])
            j += 1

    # Chép phần còn lại; các phần tử này đã có thứ tự.
    while i < len(store_a):
        merged.append(store_a[i])
        i += 1

    while j < len(store_b):
        merged.append(store_b[j])
        j += 1

    return merged, comparisons


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    total_orders = len(store_a) + len(store_b)
    try:
        k = int(k_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Số đơn phải từ 1 đến " + str(total_orders))

    if k < 1 or k > total_orders:
        raise ValueError("Số đơn phải từ 1 đến " + str(total_orders))

    merged, comparisons = merge_orders(store_a, store_b)
    return merged[:k]
