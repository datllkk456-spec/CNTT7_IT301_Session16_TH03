# Phân tích và thiết kế: Lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem suất chiếu | Lựa chọn cách xếp (chuỗi: 1 hoặc 2) | Danh sách suất chiếu đã sắp xếp và số lượt Bubble sort | `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Thêm suất chiếu | Mã suất (str), tên phim (str), giờ chiếu (str), số ghế trống (str) | Thông báo thêm suất thành công | `Lỗi: Mã suất trống hoặc đã có: <mã>` |
| Thêm suất chiếu | Tên phim (str) | — | `Lỗi: Tên phim không được để trống` |
| Thêm suất chiếu | Giờ chiếu (str, HH:MM) | — | `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` |
| Thêm suất chiếu | Số ghế trống (str) | — | `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| Đặt vé | Mã suất (str), số vé (str) | Thông báo đặt vé thành công và số ghế còn lại | `Lỗi: Không có suất <mã>` |
| Đặt vé | Số vé (str, từ 1 đến 10) | — | `Lỗi: Số vé phải từ 1 đến 10` |
| Đặt vé | Số vé lớn hơn số ghế còn lại | — | `Lỗi: Suất <mã> chỉ còn <k> ghế` |
| Thoát | Lựa chọn 4 | Thông báo thoát chương trình | Không có |

## 2. Luồng chương trình (cả menu phụ)

**Bước 1:** Khởi tạo danh sách suất chiếu bằng hàm `make_shows()`.

**Bước 2:** Hiển thị menu chính và yêu cầu người dùng nhập lựa chọn.

- Chọn 1: Hiển thị menu phụ.
  - Chọn 1: Gọi `sort_shows(shows, "gio")` để sắp xếp theo giờ chiếu tăng dần.
  - Chọn 2: Gọi `sort_shows(shows, "ghe")` để sắp xếp theo số ghế trống giảm dần.
  - Lựa chọn khác: In thông báo lỗi.
  - Sau khi sắp xếp, in danh sách suất chiếu và số lượt sắp xếp.
- Chọn 2: Nhập mã suất, tên phim, giờ chiếu và số ghế trống. Gọi `add_show()` để kiểm tra và thêm suất mới.
- Chọn 3: Nhập mã suất và số vé cần đặt. Gọi `book()` để kiểm tra và cập nhật số ghế còn lại.
- Chọn 4: Thông báo thoát và kết thúc chương trình.
- Lựa chọn khác: In thông báo lỗi.

**Bước 3:** Nếu có lỗi dữ liệu, bắt lỗi bằng `try/except ValueError` và in thông báo bắt đầu bằng `Lỗi:`.

**Bước 4:** Nếu chưa chọn thoát, quay lại menu chính.

## 3. Hàm so sánh cho hai cách xếp

Sử dụng Bubble sort để so sánh hai suất chiếu đứng cạnh nhau. Nếu hai suất không đúng thứ tự thì đổi chỗ.

### Cách 1: Xếp theo giờ chiếu tăng dần

- Khóa chính: Giờ chiếu tăng dần.
- Khóa phụ: Mã suất tăng dần, không phân biệt chữ hoa và chữ thường.

Điều kiện đổi chỗ:

```python
key_a = (a[2], a[0].lower())
key_b = (b[2], b[0].lower())

need_swap = key_a > key_b
```

Ví dụ: Suất 09:15 đứng trước suất 14:00.

### Cách 2: Xếp theo số ghế trống giảm dần

- Khóa chính: Số ghế trống giảm dần.
- Khóa phụ: Mã suất tăng dần, không phân biệt chữ hoa và chữ thường.

Điều kiện đổi chỗ:

```python
key_a = (-a[3], a[0].lower())
key_b = (-b[3], b[0].lower())

need_swap = key_a > key_b
```

Sử dụng dấu âm trước số ghế để chuyển yêu cầu giảm dần thành phép so sánh tăng dần.

Ví dụ: Suất có 120 ghế đứng trước suất có 42 ghế. Nếu hai suất cùng có 42 ghế thì mã S1 đứng trước S5.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật

**Ý tưởng:** So sánh từng cặp phần tử liền kề. Nếu sai thứ tự thì đổi chỗ. Sau mỗi lượt, phần tử cần thiết sẽ dần chuyển về đúng vị trí.

Các bước thực hiện:

1. Tạo danh sách mới bằng cách sao chép danh sách ban đầu.
2. Khởi tạo biến `passes = 0`.
3. Duyệt danh sách bằng vòng lặp ngoài.
4. Mỗi lượt, đặt `swapped = False` và tăng `passes` lên 1.
5. Dùng vòng lặp trong để so sánh các cặp phần tử liền kề.
6. Nếu sai thứ tự thì đổi chỗ và đặt `swapped = True`.
7. Sau mỗi lượt, nếu `swapped == False` thì dừng thuật toán.
8. Trả về danh sách mới và số lượt đã thực hiện.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách, passes = 0]
    B --> C[Đặt swapped = False, tăng passes]
    C --> D[So sánh hai phần tử liền kề]
    D --> E{Sai thứ tự?}
    E -- Có --> F[Đổi chỗ, swapped = True]
    E -- Không --> G{Còn cặp cần so sánh?}
    F --> G
    G -- Có --> D
    G -- Không --> H{swapped = False?}
    H -- Có --> I[Trả về danh sách và passes]
    H -- Không --> K{Đã hết lượt?}
    K -- Chưa --> C
    K -- Rồi --> I
    I --> L([Kết thúc])
```

### 4.3. Chạy tay Bubble sort theo giờ chiếu

**Danh sách ban đầu:**

| Mã suất | Giờ chiếu |
|---|---|
| S1 | 19:30 |
| S2 | 09:15 |
| S3 | 14:00 |
| S4 | 10:45 |
| S5 | 21:50 |

Yêu cầu: Sắp xếp giờ chiếu tăng dần.

**Lượt 1:**

- So sánh S1 (19:30) và S2 (09:15): đổi chỗ.
- So sánh S1 (19:30) và S3 (14:00): đổi chỗ.
- So sánh S1 (19:30) và S4 (10:45): đổi chỗ.
- So sánh S1 (19:30) và S5 (21:50): không đổi.

Danh sách sau lượt 1:

`S2 → S3 → S4 → S1 → S5`

Cờ `swapped = True`.

**Lượt 2:**

- So sánh S2 (09:15) và S3 (14:00): không đổi.
- So sánh S3 (14:00) và S4 (10:45): đổi chỗ.
- So sánh S3 (14:00) và S1 (19:30): không đổi.

Danh sách sau lượt 2:

`S2 → S4 → S3 → S1 → S5`

Cờ `swapped = True`.

**Lượt 3:**

- So sánh S2 (09:15) và S4 (10:45): không đổi.
- So sánh S4 (10:45) và S3 (14:00): không đổi.
- So sánh S3 (14:00) và S1 (19:30): không đổi.

Danh sách sau lượt 3:

`S2 → S4 → S3 → S1 → S5`

Cờ `swapped = False`.

Vì không có cặp nào phải đổi chỗ nên thuật toán dừng.

**Kết quả cuối cùng:**

| Mã suất | Giờ chiếu |
|---|---|
| S2 | 09:15 |
| S4 | 10:45 |
| S3 | 14:00 |
| S1 | 19:30 |
| S5 | 21:50 |

Số lượt thực hiện: **3 lượt**.

### 4.4. Vì sao lượt cuối không đổi chỗ vẫn được tính?

Lượt cuối có `swapped = False` vẫn là một lượt duyệt thực tế của thuật toán.

Lượt này giúp xác nhận rằng tất cả các cặp phần tử liền kề đều đã đúng thứ tự. Nếu bỏ lượt này thì chương trình không thể biết chắc danh sách đã được sắp xếp hoàn toàn.

Vì vậy, lượt cuối không đổi chỗ vẫn được tính vào biến `passes`.

### 4.5. Ưu điểm của Bubble sort có cờ

- Dễ hiểu và dễ triển khai.
- Có thể dừng sớm khi danh sách đã được sắp xếp.
- Không cần sử dụng `sort()` hoặc `sorted()`.
- Sử dụng danh sách sao chép nên không làm thay đổi thứ tự lịch chiếu ban đầu.

Độ phức tạp thời gian:
- Trường hợp tốt nhất: O(n) khi danh sách đã có thứ tự.
- Trường hợp trung bình và xấu nhất: O(n²).

Độ phức tạp bộ nhớ phụ: O(n) do tạo danh sách sao chép.
