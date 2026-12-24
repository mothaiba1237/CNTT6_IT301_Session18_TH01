# Phân tích và thiết kế: lịch giao đơn Long Châu

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem đơn hai kho | Không có | In toàn bộ đơn kho A (Quận 1), sau đó kho B (Thủ Đức), giữ thứ tự từng kho | Kho rỗng thì chỉ in tiêu đề kho, không có dòng đơn |
| 2. Thêm đơn | Kho A/B, mã đơn, giờ `HH:MM` | Chuẩn hóa mã thành chữ hoa, thêm cặp `(giờ, mã)` vào cuối kho; in `Đã thêm <mã> vào kho <A/B>` | Kho khác A/B: `Kho phải là A hoặc B`; mã sai: `Mã đơn phải có dạng LC và 4 chữ số`; mã trùng ở một trong hai kho: `Mã đơn đã có: <mã>`; giờ sai: `Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00`; giờ sớm hơn đơn cuối kho: `Giờ giao không được sớm hơn đơn cuối của kho (<giờ>)` |
| 3. Xem lịch chung | Không có | Trộn hai kho thành list mới, in theo giờ; in `Tổng <n> đơn, <c> phép so sánh` | Một kho rỗng: kết quả là bản sao list kho còn lại, 0 phép so sánh; hai kho rỗng: list rỗng, 0 phép so sánh; giờ trùng thì kho A trước; hai kho gốc không đổi |
| 4. Xem k đơn sớm nhất | Chuỗi biểu diễn số nguyên `k` | In `k` đơn đầu của lịch chung | `k` không phải số nguyên, nhỏ hơn 1 hoặc lớn hơn tổng đơn `n`: `Số đơn phải từ 1 đến <n>` |
| 5. Thoát | Lựa chọn `5` | In `Đang có <n> đơn. Tạm biệt!` và kết thúc vòng lặp | Lựa chọn menu khác `1` đến `5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; quay lại menu, không làm chương trình dừng |

### Dữ liệu và quy tắc kiểm tra

- Mỗi đơn là tuple `(giờ_giao, mã_đơn)`.
- Mã đơn được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa trước khi kiểm tra. Mã hợp lệ có đúng 6 ký tự: `LC` và 4 chữ số.
- Giờ được kiểm tra theo định dạng `HH:MM`, phút từ `00` đến `59`, nằm trong khoảng `06:00` đến `22:00`.
- Mã đơn phải duy nhất trên cả hai kho.
- Đơn mới không được có giờ sớm hơn giờ của đơn cuối trong kho được chọn. Giờ bằng giờ đơn cuối vẫn được chấp nhận.
- Các hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả / ném `ValueError`; việc nhập và in thuộc `main.py`.

## 2. Luồng chương trình

1. Gọi `make_sources()` để tạo hai list kho A và kho B.
2. Hiển thị menu trong vòng lặp.
3. Đọc lựa chọn:
   - `1`: in từng kho bằng `show_rows`.
   - `2`: đọc kho. Nếu kho không phải A/B thì báo lỗi và quay lại menu. Nếu hợp lệ, đọc mã và giờ, gọi `add_order`; bắt `ValueError` để in `Lỗi: ...`.
   - `3`: gọi `merge_orders`, in lịch mới và số đơn / số phép so sánh.
   - `4`: đọc `k`, gọi `earliest`, in kết quả; nếu `k` sai thì in lỗi.
   - `5`: in tổng số đơn hiện có và `break`.
   - Giá trị khác: in thông báo lựa chọn không hợp lệ và tiếp tục vòng lặp.
4. Mỗi lỗi dữ liệu chỉ kết thúc thao tác hiện tại, không kết thúc chương trình.

### Mã giả phép trộn

```text
MERGE(A, B):
    result = []
    i = 0
    j = 0
    comparisons = 0

    WHILE i < length(A) AND j < length(B):
        comparisons = comparisons + 1
        IF A[i].time <= B[j].time:
            thêm A[i] vào result
            i = i + 1
        ELSE:
            thêm B[j] vào result
            j = j + 1

    WHILE i < length(A):
        thêm A[i] vào result
        i = i + 1

    WHILE j < length(B):
        thêm B[j] vào result
        j = j + 1

    RETURN result, comparisons
```

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["result = []; i = 0; j = 0; count = 0"]
    B --> C{"i < n và j < m?"}
    C -- Không --> H["Nối phần còn lại của A và B"]
    C -- Có --> D["count = count + 1"]
    D --> E{"A[i].time <= B[j].time?"}
    E -- Có --> F["Thêm A[i]; i = i + 1"]
    E -- Không --> G["Thêm B[j]; j = j + 1"]
    F --> C
    G --> C
    H --> I["Trả về result và count"]
    I --> J([Kết thúc])
```

## 3. Phép trộn: chạy tay trên dữ liệu mẫu

Dữ liệu ban đầu:

- Kho A: `08:00 LC1001`, `09:30 LC1003`, `11:15 LC1006`.
- Kho B: `07:45 LC1002`, `09:30 LC1004`, `10:00 LC1005`, `13:20 LC1007`.

`i` và `j` là chỉ số bắt đầu từ 0. Mỗi dòng trong bảng là một lần so sánh giờ của hai đơn đang được trỏ tới.

| Bước | i trước | j trước | So sánh | Đơn được lấy | i sau | j sau | Số phép so sánh |
|---:|---:|---:|---|---|---:|---:|---:|
| 1 | 0 | 0 | `08:00 <= 07:45` (sai) | B: `07:45 LC1002` | 0 | 1 | 1 |
| 2 | 0 | 1 | `08:00 <= 09:30` (đúng) | A: `08:00 LC1001` | 1 | 1 | 2 |
| 3 | 1 | 1 | `09:30 <= 09:30` (đúng) | A: `09:30 LC1003` | 2 | 1 | 3 |
| 4 | 2 | 1 | `11:15 <= 09:30` (sai) | B: `09:30 LC1004` | 2 | 2 | 4 |
| 5 | 2 | 2 | `11:15 <= 10:00` (sai) | B: `10:00 LC1005` | 2 | 3 | 5 |
| 6 | 2 | 3 | `11:15 <= 13:20` (đúng) | A: `11:15 LC1006` | 3 | 3 | 6 |

Sau bước 6, kho A đã hết đơn. Nối phần còn lại của kho B là `13:20 LC1007`; thao tác nối đuôi không tính phép so sánh.

Kết quả:

```text
1. 07:45 | LC1002
2. 08:00 | LC1001
3. 09:30 | LC1003
4. 09:30 | LC1004
5. 10:00 | LC1005
6. 11:15 | LC1006
7. 13:20 | LC1007
Tổng 7 đơn, 6 phép so sánh
```

## 4. Số phép so sánh và Big-O

Gọi `n` là số đơn kho A, `m` là số đơn kho B.

- **Ít nhất:** `min(n, m)` phép so sánh khi `n > 0` và `m > 0`, ví dụ mọi đơn của kho A đều sớm hơn kho B (hoặc ngược lại). Khi đó kho ngắn hơn được lấy hết sau `min(n, m)` lần so sánh, phần còn lại được nối đuôi.
- **Nhiều nhất:** `n + m - 1` phép so sánh khi cả hai kho đều có đơn và các phần tử đan xen cho đến khi chỉ còn một phần tử ở một kho. Lần so sánh cuối cùng lấy hết một kho; phần còn lại được nối đuôi.
- Nếu `n = 0` hoặc `m = 0`, số phép so sánh bằng `0`. Nếu cả hai kho rỗng, kết quả cũng là list rỗng và `0` phép so sánh.
- **Thời gian:** `O(n + m)`. Mỗi đơn được thêm vào kết quả đúng một lần; hai chỉ số chỉ tăng, không quay lại.
- **Bộ nhớ phụ:** `O(n + m)` cho list kết quả mới. Không sửa list đầu vào.
- Không dùng `sort()` hoặc `sorted()`. Vì thế thuật toán phù hợp với hai kho đã được xếp sẵn, kể cả trường hợp 100.000 đơn mỗi kho.

## 5. Vì sao dùng `<=`

Điều kiện là:

```python
if store_a[i][0] <= store_b[j][0]:
```

Khi hai giờ bằng nhau, ví dụ `09:30` ở cả hai kho, biểu thức `09:30 <= 09:30` là đúng. Vì vậy phần tử kho A được đưa vào kết quả trước, sau đó chỉ số `i` tăng. Ở lần so sánh tiếp theo, đơn `09:30` của kho B vẫn còn và được lấy sau.

Nếu dùng `<`, khi hai giờ bằng nhau điều kiện sai, chương trình sẽ lấy đơn kho B trước, trái với quy tắc nghiệp vụ. Do đó phải dùng `<=` để bảo đảm kho A đứng trước khi trùng giờ.
