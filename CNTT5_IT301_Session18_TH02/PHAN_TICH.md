# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **1. Xem bảng giá** | Lựa chọn `"1"` (`str`), đọc từ `items` (list các tuple `(tên, giá)`) | Danh sách đánh số từ `1` theo giá tăng dần, cùng giá theo tên (`<stt>. <tên> - <giá> đ`), không sửa `items` | Bẫy 1 (cùng giá): `Bánh quy` đứng trước `Nước mắm 500ml` (39000 đ). Bẫy 3 (1 SP): trả bản sao mới. Bẫy 4: `items` giữ nguyên thứ tự gốc. |
| **2. Thêm sản phẩm** | `name` (`str`), `price_text` (`str` / `int`) | `Đã thêm <tên đã bỏ khoảng trắng>` | `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`; `Lỗi: Sản phẩm đã có: <tên>` |
| **3. Đổi giá** | `name` (`str`), `price_text` (`str` / `int`) | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`; `Lỗi: Không có sản phẩm <tên>` |
| **4. Xem k sản phẩm rẻ nhất** | `k_text` (`str` / `int`) | `k` dòng đầu của bảng đã xếp tăng dần (`<stt>. <tên> - <giá> đ`) | `Lỗi: Số sản phẩm phải từ 1 đến <n>` (với `k <= 0`, `k > n`, số thập phân, chữ, rỗng) |
| **5. Thoát** | Lựa chọn `"5"` (`str`) | Số lượng sản phẩm hiện tại (`len(items)`) rồi thoát vòng lặp | Không có lỗi; danh sách gốc vẫn giữ nguyên trạng thái đã cập nhật hợp lệ |
| **Menu sai** | Chuỗi khác `"1"`–`"5"` | Không đổi `items` | `Lỗi: Lựa chọn không hợp lệ` |

---

## 2. Luồng chương trình

1. Khởi tạo `items = make_items()` (6 sản phẩm theo thứ tự ngành hàng gửi lên).
2. Vào vòng lặp vô hạn:
   - Gọi `show_menu()` và đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `show_rows(merge_sort_items(items))`.
   - Nếu `choice == "2"`: đọc `name`, `price_text`; gọi `add_item(items, name, price_text)`, in `Đã thêm <tên>`. Nếu `ValueError`, in `Lỗi: <err>`.
   - Nếu `choice == "3"`: đọc `name`, `price_text`; gọi `update_price(items, name, price_text)`, in `Đã đổi giá <tên>: <cũ> -> <mới>`. Nếu `ValueError`, in `Lỗi: <err>`.
   - Nếu `choice == "4"`: đọc `k_text`; gọi `cheapest(items, k_text)`, in bằng `show_rows(...)`. Nếu `ValueError`, in `Lỗi: <err>`.
   - Nếu `choice == "5"`: in `len(items)` và `break`.
   - Ngược lại: in `Lỗi: Lựa chọn không hợp lệ`.

```text
[Bắt đầu] -> items = make_items() -> show_menu() -> Nhập choice
  |-- "1" -> merge_sort_items(items) -> show_rows() --------+
  |-- "2" -> try add_item() -> in "Đã thêm..." / "Lỗi:" ---+
  |-- "3" -> try update_price() -> in "Đã đổi..." / "Lỗi:" -+--> Quay lại show_menu()
  |-- "4" -> try cheapest() -> show_rows() / "Lỗi:" -------+
  |-- "5" -> print(len(items)) -> [Kết thúc]
  +-- khác -> print("Lỗi: Lựa chọn không hợp lệ") ----------+
```

---

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Giải thuật từng bước (`merge_sort_items`)
- **B1 (Cơ sở):** Nếu `len(items) == 0` trả `[]`; nếu `len(items) == 1` trả `[items[0]]` (list mới, không trả chính `items`).
- **B2 (Chia):** Tính `mid = len(items) // 2`; tách `left = items[:mid]`, `right = items[mid:]`.
- **B3 (Đệ quy trái):** `left_sorted = merge_sort_items(left)`.
- **B4 (Đệ quy phải):** `right_sorted = merge_sort_items(right)`.
- **B5 (Trộn):** Gộp hai list đã sắp xếp thành list mới dùng `comes_first(x, y)` (giá tăng dần; bằng giá thì so sánh tên đã bỏ khoảng trắng hai đầu, không phân biệt hoa/thường).

### Cây chia trên 6 sản phẩm mẫu
Ký hiệu rút gọn: `Sữa=32k`, `Gạo=165k`, `Mắm=39k`, `Dầu=52k`, `Mì=105k`, `Bánh=39k`.

```text
                 [Sữa 32k, Gạo 165k, Mắm 39k, Dầu 52k, Mì 105k, Bánh 39k]
                       /                                       \
        [Sữa 32k, Gạo 165k, Mắm 39k]                 [Dầu 52k, Mì 105k, Bánh 39k]
             /               \                             /               \
    [Sữa 32k]          [Gạo 165k, Mắm 39k]          [Dầu 52k]         [Mì 105k, Bánh 39k]
                       /              \                               /               \
                 [Gạo 165k]        [Mắm 39k]                   [Mì 105k]         [Bánh 39k]
```

### Các lần trộn (từ dưới lên)
1. Trộn `[Gạo 165k]` + `[Mắm 39k]` -> `[Mắm 39k, Gạo 165k]`.
2. Trộn `[Sữa 32k]` + `[Mắm 39k, Gạo 165k]` -> `[Sữa 32k, Mắm 39k, Gạo 165k]`.
3. Trộn `[Mì 105k]` + `[Bánh 39k]` -> `[Bánh 39k, Mì 105k]`.
4. Trộn `[Dầu 52k]` + `[Bánh 39k, Mì 105k]` -> `[Bánh 39k, Dầu 52k, Mì 105k]`.
5. Trộn hai nửa -> `[Sữa 32k, Bánh 39k, Mắm 39k, Dầu 52k, Mì 105k, Gạo 165k]`.

---

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Trường hợp cơ sở có dừng không?** Có: `len(items) == 0` trả `[]` và `len(items) == 1` trả bản sao `[items[0]]`.
2. **Bài toán có thu nhỏ đúng không?** Có: với `n >= 2`, `mid = n // 2` chia thành hai đoạn có độ dài nhỏ hơn chặt chẽ (`mid < n` và `n - mid < n`).
3. **Kết quả đệ quy có ghép đúng điều kiện không?** Có: phép trộn dùng `comes_first(left[i], right[j])` nên giữ tính tăng dần theo giá, ổn định theo tên, và luôn tạo list mới.

**Nếu cơ sở chỉ viết `len(items) == 1`:** Khi truyền list rỗng `[]`, `mid = 0`, `items[:0]` và `items[0:]` đều rỗng nên gọi đệ quy vô hạn và gây `RecursionError`.

---

## 5. Big-O và so sánh với Selection sort

| Tiêu chí | Merge sort (tự viết) | Selection sort (bản cũ) |
| :--- | :--- | :--- |
| **Thời gian** | $O(n \log n)$ (mọi trường hợp) | $O(n^2)$ (mọi trường hợp) |
| **Bộ nhớ phụ** | $O(n)$ (tạo list mới khi chia/trộn) | $O(1)$ (đổi chỗ tại chỗ) |
| **Giữ thứ tự gốc (`items`)** | Có (trả list mới) | Không (sửa trực tiếp trên `items`) |
| **Ổn định cùng giá** | Có (nếu dùng `<=` trong `comes_first`) | Không mặc định |

- **Vì sao 50.000 sản phẩm Merge sort nhanh hơn nhiều:** Merge sort thực hiện khoảng $n \log_2 n \approx 50.000 \times 15{,}6 \approx 7{,}8 \times 10^5$ bước chia/trộn cấp cao, chạy gọn trong giới hạn 3 giây. Ngược lại, Selection sort cần $\frac{n(n-1)}{2} \approx 1{,}25 \times 10^9$ phép so sánh cặp nên quá chậm.
