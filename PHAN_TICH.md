# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô voucher | Menu phụ: `1` (toàn bộ) hoặc `2` (k gần nhất); nếu chọn `2` nhập `k` (str -> int dương) | Chọn `1`: danh sách `<i>. <MÃ> \| <giá>k` và `Tổng: <n> voucher, giá trị <tổng>k`.<br>Chọn `2`: `k` voucher mới nhất trước. | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Lô rỗng: `Lô voucher đang trống.`<br>`k` không nguyên dương: `Lỗi: Số voucher phải là số nguyên dương` |
| 2. Phát thêm voucher | `code_text` (str), `value_text` (str) | `Đã phát <MÃ> trị giá <giá>k. Lô có <n> voucher.` (mã trùng vẫn phát được) | Mã sai dạng: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`<br>Giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` |
| 3. Kiểm tra mã trùng | Menu phụ: `1` (Giải pháp 1) hoặc `2` (Giải pháp 2) | `Mã trùng: <mã> (<k> lần), ...` xếp tăng dần theo mã; không làm đổi lô | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Lô rỗng / 1 voucher / không có mã trùng: `Không có mã trùng.` |
| 4. Đo so sánh hai giải pháp | Không có (chọn `4`) | Bảng thời gian (ms) và tỉ lệ tăng của giải pháp 1 và 2 với `n = 1000, 2000, 4000` | Không có bẫy nhập liệu. |
| 5. Thoát | Chọn `5` | `Đã khóa lô voucher. Tạm biệt!` và kết thúc | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo vouchers = make_vouchers()
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice
    Nếu choice == "1":
        In menu phụ (1: Toàn bộ, 2: k voucher gần nhất)
        Nếu chọn 1: nếu rỗng in "Lô voucher đang trống.", ngược lại in toàn bộ + tổng giá trị
        Nếu chọn 2: đọc k, kiểm tra nguyên dương; nếu rỗng in "Lô voucher đang trống.", ngược lại in k phần tử cuối theo thứ tự ngược
        Ngược lại: in "Lựa chọn không hợp lệ."
    Ngược lại nếu choice == "2":
        Đọc mã voucher và giá trị
        Gọi issue(vouchers, code, value) trong try/except ValueError:
            Thành công -> in "Đã phát <MÃ> trị giá <giá>k. Lô có <n> voucher."
            Lỗi -> in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "3":
        In menu phụ chọn giải pháp (1 hoặc 2)
        Gọi find_duplicates_v1 hoặc find_duplicates_v2
        Nếu kết quả rỗng -> in "Không có mã trùng.", ngược lại in "Mã trùng: ..."
    Ngược lại nếu choice == "4":
        Gọi benchmark((1000, 2000, 4000)) và in bảng so sánh
    Ngược lại nếu choice == "5":
        In "Đã khóa lô voucher. Tạm biệt!" và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1: Dò lồng nhau trực tiếp trên lô (`find_duplicates_v1`)

- **Ý tưởng:** Với mỗi voucher ở vị trí `i`, kiểm tra xem mã đó đã từng xuất hiện ở đoạn `0..i-1` chưa (nếu rồi thì bỏ qua để mỗi mã trùng chỉ báo một lần). Nếu chưa, duyệt tiếp từ `i+1..n-1` để đếm số lần xuất hiện; nếu `count >= 2` thì thêm `(code, count)` vào kết quả. Cuối cùng sắp xếp kết quả tăng dần theo mã.
- **Minh họa trên lô mẫu:** `LZ8K2Q1A, LZ3M9P0B, LZ8K2Q1A, LZ7T4R2C, LZ3M9P0B, LZ1X5W6D, LZ8K2Q1A`
  - `i = 0 (LZ8K2Q1A)`: chưa gặp trước đó -> đếm phía sau thấy thêm 2 lần -> tổng `3` -> lưu `("LZ8K2Q1A", 3)`.
  - `i = 1 (LZ3M9P0B)`: chưa gặp -> đếm phía sau thấy thêm 1 lần -> tổng `2` -> lưu `("LZ3M9P0B", 2)`.
  - `i = 2 (LZ8K2Q1A)`: đã gặp ở `i = 0` -> bỏ qua.
  - `i = 3 (LZ7T4R2C)`: đếm = 1 -> không trùng.
  - `i = 4 (LZ3M9P0B)`: đã gặp ở `i = 1` -> bỏ qua.
  - `i = 5 (LZ1X5W6D)`: đếm = 1 -> không trùng.
  - `i = 6 (LZ8K2Q1A)`: đã gặp ở `i = 0` -> bỏ qua.
  - Sắp xếp theo mã -> `[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`.
- **Mã giả:**
```text
duplicates = []
Với i từ 0 đến n - 1:
    code = vouchers[i][0]
    Nếu code đã xuất hiện trong vouchers[0..i-1]:
        tiếp tục vòng lặp
    count = 1
    Với j từ i + 1 đến n - 1:
        Nếu vouchers[j][0] == code:
            count += 1
    Nếu count >= 2:
        thêm (code, count) vào duplicates
Sắp xếp duplicates tăng dần theo mã
Trả về duplicates
```

### Giải pháp 2: Đếm tần suất bằng bảng băm / Dictionary (`find_duplicates_v2`)

- **Ý tưởng:** Duyệt lô voucher đúng một lượt, dùng `dict` (`counts`) lưu `mã -> số lần xuất hiện`. Sau đó lọc các cặp `(code, count)` có `count >= 2` rồi sắp xếp theo mã tăng dần.
- **Minh họa trên lô mẫu:**
  - Sau 1 lượt duyệt: `counts = {"LZ8K2Q1A": 3, "LZ3M9P0B": 2, "LZ7T4R2C": 1, "LZ1X5W6D": 1}`.
  - Lọc `count >= 2`: `[("LZ8K2Q1A", 3), ("LZ3M9P0B", 2)]`.
  - Sắp xếp theo mã: `[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]`.
- **Mã giả:**
```text
counts = {}
Với mỗi (code, _) trong vouchers:
    counts[code] = counts.get(code, 0) + 1
duplicates = [(code, count) với (code, count) trong counts nếu count >= 2]
Sắp xếp duplicates tăng dần theo mã
Trả về duplicates
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 (`find_duplicates_v1`) | Giải pháp 2 (`find_duplicates_v2`) |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$. Với $n = 4.000$ mất `452.7 ms`, tăng ~x4 khi $n$ gấp đôi. | $O(n + d \log d)$ (với $d$ là số mã trùng; khi $d \ll n$ gần như $O(n)$). Với $n = 4.000$ chỉ mất `0.7 ms`. |
| Bộ nhớ phụ | $O(d)$ chỉ lưu các mã trùng. | $O(u)$ với $u \le n$ là số mã phân biệt lưu trong `dict`. |
| Độ dễ đọc | Dài hơn do hai vòng lặp kiểm tra trước/sau. | Rất ngắn gọn (chỉ vài dòng), đọc là hiểu ngay. |
| Dễ bảo trì | Trung bình, dễ sai sót ở điều kiện tránh đếm lặp. | Rất dễ bảo trì, dễ mở rộng thêm thống kê (ví dụ tổng giá trị bị trùng). |
| Phù hợp lô 200.000 mã | **Không phù hợp**: với 200.000 mã sẽ mất hàng chục phút, không kịp giờ mở bán 11.11. | **Rất phù hợp**: 200.000 voucher chạy xong trong chưa tới 0.05 giây (dưới giới hạn 2 giây). |

Phiên bản Python, máy đo: Python 3.14.6 trên Windows.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 25.9 | 0.1 |
| 2.000 | 129.9 (x5.0) | 0.2 (x1.9) |
| 4.000 | 452.7 (x3.5) | 0.7 (x3.1) |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`find_duplicates_v2`)** cho lô 200.000 mã đợt 11.11. Nhờ bảng băm `dict`, mỗi thao tác kiểm tra/cộng dồn tốn $O(1)$ trung bình nên toàn bộ quá trình chỉ tốn $O(n)$, nhanh hơn Giải pháp 1 ($O(n^2)$) hàng trăm đến hàng nghìn lần, đảm bảo phát hiện mã trùng tức thì trước giờ mở bán.
