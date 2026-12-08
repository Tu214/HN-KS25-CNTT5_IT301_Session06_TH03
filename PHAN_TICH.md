## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (`show_orders`) | `orders` (`list`) | Từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` và `Tổng: <n> đơn` | Danh sách rỗng: `Chưa có đơn nào.` |
| 2 (`add_order`) | `code` (`str`), `amount_text` (`str`) | Thêm đơn `[<MÃ>, "MOI", <tiền>]` vào cuối danh sách | Sai dạng mã: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`<br>Tiền không nguyên dương: `Lỗi: Số tiền phải là số nguyên dương` |
| 3 (`cancel_order`) | `code` (`str`) | Chuyển trạng thái `"MOI"` -> `"HUY"` và in `Đã hủy <k> đơn.` | Không có đơn đang chờ / không tồn tại: `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4 (`clean_menu`) | Thao tác `1`/`2`/`3` (`str`) | `1`: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`<br>`2`: `Đã gộp <k> đơn trùng. Còn <n> đơn.`<br>`3`: `Đã đảo thứ tự danh sách.` | Danh sách rỗng / 1 đơn: không lỗi, giữ nguyên/trả `0`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 5 / Menu chính | Lựa chọn `1-5` (`str`) | Chọn `5` in `Đã chốt danh sách đơn. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()`, lặp in menu chính và nhận lựa chọn `1-5`.
2. Chọn `1`: gọi `show_orders(orders)` để in từng đơn kèm tổng số đơn (hoặc báo rỗng).
3. Chọn `2`: gọi `add_order(orders, code_text, amount_text)`; nếu `ValueError` thì in `Lỗi: <thông báo>` và không đổi danh sách.
4. Chọn `3`: gọi `cancel_order(orders, code_text)`; chuyển các đơn khớp mã đang `"MOI"` sang `"HUY"` và in số lượng, hoặc báo `Lỗi: Không có đơn <MÃ> đang chờ`.
5. Chọn `4`: vào menu phụ `1-3` gọi `drop_cancelled`, `merge_duplicates`, hoặc `reverse_in_place` tại chỗ; lựa chọn khác in `Lựa chọn không hợp lệ.`.
6. Chọn `5`: in `Đã chốt danh sách đơn. Tạm biệt!` và thoát; nhập sai ở menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Chạy tay compact

Trên 9 đơn mẫu (`PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)`):

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| `0` (`PC1001`, `MOI`) | `0 -> 1` | `[1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | `1` |
| `1` (`PC1002`, `HUY`) | `1` (lưu tạm) | `[1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | `1` |
| `2` (`PC1003`, `MOI`) | `1 -> 2` | `[1001, 1003, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | `2` |
| `3` (`PC1003`, `MOI`) | `2 -> 3` | `[1001, 1003, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | `3` |
| `4` (`PC1004`, `HUY`) | `3` (lưu tạm) | `[1001, 1003, 1003, 1003, 1004, 1005, 1005, 1005, 1006]` | `3` |
| `5` (`PC1005`, `MOI`) | `3 -> 4` | `[1001, 1003, 1003, 1005, 1004, 1005, 1005, 1005, 1006]` | `4` |
| `6` (`PC1005`, `MOI`) | `4 -> 5` | `[1001, 1003, 1003, 1005, 1005, 1005, 1005, 1005, 1006]` | `5` |
| `7` (`PC1005`, `MOI`) | `5 -> 6` | `[1001, 1003, 1003, 1005, 1005, 1005, 1005, 1005, 1006]` | `6` |
| `8` (`PC1006`, `MOI`) | `6 -> 7` | `[1001, 1003, 1003, 1005, 1005, 1005, 1006, 1005, 1006]` | `7` |
| Đưa 2 đơn `HUY` vào `7, 8` | `7 -> 9` | `[1001, 1003, 1003, 1005, 1005, 1005, 1006, 1002, 1004]` | `9` |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Tối đa `O(n)` mỗi lần xóa, tổng cộng `O(n^2)` | Thời gian `O(n^2)`, không gian phụ `O(1)` |
| Dồn tại chỗ | Mỗi phần tử chỉ đọc và gán tối đa 1 lần (`O(n)`) | Thời gian `O(n)`, không gian phụ `O(1)` (trong `drop_cancelled` và `merge_duplicates`) |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được:** Lệnh cắt đuôi chỉ thực hiện một lần duy nhất sau vòng lặp và xóa `m <= n` phần tử ở cuối danh sách, nên chi phí tối đa là `O(n)` — không làm tăng bậc độ phức tạp chung `O(n)` của toàn bộ thao tác dọn danh sách.