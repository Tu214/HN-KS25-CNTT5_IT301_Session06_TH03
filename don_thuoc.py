"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _is_valid_code(code):
    return len(code) == 6 and code.startswith("PC") and code[2:].isdigit()


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    normalized_code = code.strip().upper()
    if not _is_valid_code(normalized_code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    raw_amount = amount_text.strip()
    if not raw_amount.isdigit() or int(raw_amount) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [normalized_code, "MOI", int(raw_amount)]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    target_code = code.strip().upper()
    cancelled_count = 0
    for order in orders:
        if order[0] == target_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1

    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {target_code} đang chờ")
    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    # Duyệt một lượt O(n) với hai con trỏ: ghi đơn MOI vào write_idx, giữ đơn HUY riêng để đặt về cuối
    cancelled_orders = []
    write_idx = 0
    assign_count = 0

    for read_idx in range(len(orders)):
        current_order = orders[read_idx]
        if current_order[1] == "MOI":
            orders[write_idx] = current_order
            assign_count += 1
            write_idx += 1
        else:
            cancelled_orders.append(current_order)

    kept_count = write_idx
    for cancel_order_item in cancelled_orders:
        orders[write_idx] = cancel_order_item
        assign_count += 1
        write_idx += 1

    return kept_count, assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    # Dồn các đơn MOI lên đầu trong một lượt O(n), sau đó cắt phần đuôi thừa một lần duy nhất
    write_idx = 0
    for read_idx in range(len(orders)):
        current_order = orders[read_idx]
        if current_order[1] != "HUY":
            orders[write_idx] = current_order
            write_idx += 1

    removed_count = len(orders) - write_idx
    del orders[write_idx:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if not orders:
        return 0

    # Một lượt O(n) ghi đè tại chỗ các phần tử đầu tiên khác mã liền trước, rồi cắt phần đuôi thừa
    write_idx = 1
    for read_idx in range(1, len(orders)):
        current_order = orders[read_idx]
        if current_order[0] != orders[write_idx - 1][0]:
            orders[write_idx] = current_order
            write_idx += 1

    removed_count = len(orders) - write_idx
    del orders[write_idx:]
    return removed_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left_idx = 0
    right_idx = len(orders) - 1
    while left_idx < right_idx:
        orders[left_idx], orders[right_idx] = orders[right_idx], orders[left_idx]
        left_idx += 1
        right_idx -= 1