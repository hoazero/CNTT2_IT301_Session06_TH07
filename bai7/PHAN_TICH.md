# PHÂN TÍCH VÀ THIẾT KẾ: MINIGAME SHOPEE

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt tham gia | Mã người dùng (chuỗi số hoặc số nguyên), từ 0 đến 999999 | `Đã ghi lượt của 000999. Tổng 9 lượt.` | Mã trống: `Mã người dùng không được để trống.`; chứa chữ hoặc ký tự không hợp lệ: `Mã người dùng không hợp lệ.`; mã âm hoặc lớn hơn 999999: `Mã người dùng phải từ 0 đến 999999.` |
| 2. Danh sách người chơi | Lựa chọn giải pháp 1 hoặc 2 (số nguyên) | `5 người chơi: 100245, 532001, 777777, 000003, 888120` | Danh sách rỗng: `0 người chơi: `; lựa chọn khác 1 hoặc 2: `Lựa chọn không hợp lệ.` |
| 3. Số lượt của một người | Mã người dùng từ 0 đến 999999 | In số lần mã người dùng xuất hiện trong danh sách lượt lắc | Mã trống: `Mã người dùng không được để trống.`; mã sai định dạng: `Mã người dùng không hợp lệ.`; mã ngoài phạm vi: `Mã người dùng phải từ 0 đến 999999.` |
| 4. Đo so sánh hai giải pháp | Không cần nhập dữ liệu | Bảng thời gian chạy hai giải pháp với n = 2000, 4000, 8000 | Nếu có lỗi đo, chương trình phải xử lý và không bị dừng đột ngột. |
| 5. Thoát | Lựa chọn 5 | `Đã thoát chương trình.` | Không có. |
| Menu chính | Lựa chọn từ 1 đến 5 | Thực hiện chức năng tương ứng | Nhập chữ, để trống hoặc số ngoài phạm vi: `Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.` |

**Lưu ý:** Mã người dùng được xử lý như số nguyên khi tính toán và so sánh. Khi hiển thị, mã được định dạng đủ 6 chữ số bằng `zfill(6)`. Vì vậy, `000003` và `3` được xem là cùng một người chơi.

## 2. Luồng chương trình

1. Khởi tạo danh sách lượt lắc bằng hàm `make_turns()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhận lựa chọn của người dùng và kiểm tra dữ liệu nhập.
4. Thực hiện chức năng tương ứng:
   - Chức năng 1: Nhập mã người dùng, kiểm tra tính hợp lệ rồi thêm vào danh sách lượt lắc.
   - Chức năng 2: Hiển thị menu phụ, cho phép chọn một trong hai giải pháp loại bỏ mã trùng. In tổng số người chơi và tối đa 10 mã đầu tiên.
   - Chức năng 3: Nhập mã người dùng, đếm số lần mã đó xuất hiện trong danh sách lượt lắc.
   - Chức năng 4: Tạo dữ liệu với các kích thước 2.000, 4.000 và 8.000 lượt, đo thời gian thực thi hai giải pháp và in bảng so sánh.
   - Chức năng 5: Thông báo thoát và kết thúc chương trình.
5. Nếu dữ liệu nhập không hợp lệ, thông báo lỗi và quay lại menu tương ứng.
6. Lặp lại cho đến khi người dùng chọn chức năng 5.

## 3. Hai giải pháp

### Giải pháp 1: Sử dụng list và kiểm tra phần tử trùng lặp

**Ý tưởng:**

Tạo một danh sách kết quả rỗng. Duyệt lần lượt từng mã người dùng trong danh sách lượt lắc. Nếu mã chưa xuất hiện trong danh sách kết quả thì thêm mã đó vào. Nếu đã xuất hiện thì bỏ qua.

**Minh họa với 8 lượt mẫu:**

| Lượt | Mã người dùng | Kết quả |
|---|---|---|
| 1 | 100245 | Thêm 100245 |
| 2 | 532001 | Thêm 532001 |
| 3 | 777777 | Thêm 777777 |
| 4 | 000003 | Thêm 3 |
| 5 | 100245 | Bỏ qua |
| 6 | 888120 | Thêm 888120 |
| 7 | 100245 | Bỏ qua |
| 8 | 532001 | Bỏ qua |

Kết quả: `[100245, 532001, 777777, 3, 888120]`.

**Mã giả:**

```text
Hàm unique_v1(turns):
    result = danh sách rỗng

    Với mỗi user_id trong turns:
        Nếu user_id chưa có trong result:
            Thêm user_id vào result

    Trả về result
```

**Độ phức tạp:**

- Thời gian: O(n²) trong trường hợp xấu nhất.
- Bộ nhớ phụ: O(n) cho danh sách kết quả.
- Trường hợp xấu nhất xảy ra khi tất cả mã người dùng đều khác nhau. Khi đó, thuật toán phải kiểm tra tổng cộng n(n-1)/2 phần tử trong danh sách kết quả.

### Giải pháp 2: Sử dụng list đánh dấu theo mã người dùng

**Ý tưởng:**

Mã người dùng chỉ nằm trong khoảng từ 0 đến 999999. Vì vậy, tạo một danh sách `seen` gồm 1.000.000 phần tử, ban đầu đều là `False`.

Mỗi mã người dùng tương ứng với một vị trí trong danh sách `seen`.

- Nếu `seen[user_id]` là `False`, mã chưa xuất hiện. Đánh dấu thành `True` và thêm mã vào kết quả.
- Nếu `seen[user_id]` là `True`, mã đã xuất hiện nên bỏ qua.

Cách này tận dụng đặc điểm mã người dùng có giới hạn và cho phép kiểm tra sự xuất hiện trong thời gian O(1).

**Minh họa với 8 lượt mẫu:**

| Lượt | Mã người dùng | Trạng thái đánh dấu | Kết quả |
|---|---|---|---|
| 1 | 100245 | False → True | Thêm 100245 |
| 2 | 532001 | False → True | Thêm 532001 |
| 3 | 777777 | False → True | Thêm 777777 |
| 4 | 3 | False → True | Thêm 3 |
| 5 | 100245 | Đã True | Bỏ qua |
| 6 | 888120 | False → True | Thêm 888120 |
| 7 | 100245 | Đã True | Bỏ qua |
| 8 | 532001 | Đã True | Bỏ qua |

Kết quả: `[100245, 532001, 777777, 3, 888120]`.

**Mã giả:**

```text
Hàm unique_v2(turns):
    seen = danh sách 1.000.000 phần tử False
    result = danh sách rỗng

    Với mỗi user_id trong turns:
        Nếu seen[user_id] là False:
            seen[user_id] = True
            Thêm user_id vào result

    Trả về result
```

**Độ phức tạp:**

- Thời gian: O(n + 1.000.000), tương đương O(n) khi miền mã cố định.
- Bộ nhớ phụ: O(1.000.000) cho danh sách đánh dấu, chưa tính danh sách kết quả.
- Không làm thay đổi danh sách lượt lắc ban đầu.
- Không sử dụng `dict` hoặc `set`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²), chậm khi dữ liệu lớn do phải dò danh sách kết quả nhiều lần. | O(n), kiểm tra đánh dấu trực tiếp theo mã, xử lý dữ liệu lớn nhanh hơn. |
| Bộ nhớ phụ (getsizeof) | O(n), chỉ cần danh sách kết quả. | O(1.000.000), cần danh sách đánh dấu một triệu phần tử. |
| Độ dễ đọc | Dễ hiểu, sử dụng phép kiểm tra `in` quen thuộc. | Cần hiểu cách đánh dấu và liên hệ mã với chỉ số list. |
| Dễ bảo trì | Dễ sửa đổi, không phụ thuộc vào giới hạn mã cụ thể. | Cần điều chỉnh kích thước list nếu giới hạn mã thay đổi. |
| Phù hợp đợt 12.12 | Không phù hợp vì tốc độ giảm mạnh khi có hàng trăm nghìn lượt. | Phù hợp vì thời gian xử lý gần tuyến tính, đáp ứng dữ liệu lớn. |

**Ước lượng bộ nhớ bằng `sys.getsizeof`:**

```python
import sys

seen = [False] * 1000000

print(sys.getsizeof(seen))
```

Trên CPython 64-bit, list đánh dấu có kích thước khoảng 8.000.056 byte (xấp xỉ 7,63 MiB). Đây là kích thước của list và các tham chiếu, chưa tính các đối tượng kết quả.

### Kết quả đo thời gian

Phiên bản Python: Python 3.x (ghi phiên bản thực tế khi chạy).

Máy đo: Ghi cấu hình CPU và RAM của máy thực hiện.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 2.000 | Điền kết quả thực tế | Điền kết quả thực tế |
| 4.000 | Điền kết quả thực tế | Điền kết quả thực tế |
| 8.000 | Điền kết quả thực tế | Điền kết quả thực tế |

### Lựa chọn và lý do

Chọn **giải pháp 2 – Sử dụng list đánh dấu theo mã người dùng**.

Lý do:

- Tận dụng được đặc điểm mã người dùng nằm trong khoảng cố định từ 0 đến 999999.
- Thời gian kiểm tra một mã không phụ thuộc vào số lượng người chơi đã xuất hiện.
- Giữ nguyên thứ tự xuất hiện đầu tiên của người chơi.
- Không sử dụng `dict` hoặc `set`, đáp ứng yêu cầu của đề bài.
- Phù hợp với dữ liệu lớn hàng trăm nghìn lượt trong đợt khuyến mãi 12.12.

Mặc dù cần sử dụng thêm bộ nhớ để tạo danh sách đánh dấu một triệu phần tử, chi phí này có thể chấp nhận được so với lợi ích về tốc độ xử lý. Giải pháp 2 là lựa chọn phù hợp hơn cho hệ thống Shopee Shake Players CLI.