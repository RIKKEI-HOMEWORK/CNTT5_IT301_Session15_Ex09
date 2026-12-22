# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `add` | `code: str`, `rating: float/int` | `Đã thêm {code}: {rating} sao` | Mã sai: `Mã không hợp lệ: {code}`; điểm ngoài `[0, 5]`: `Điểm không hợp lệ: {rating}`; trùng mã (sau `normalize`): `Shop đã có: {code}` |
| `update` | `code: str`, `rating: float/int` | `Đã cập nhật {code}: {old} -> {new} sao` | Điểm ngoài `[0, 5]`: `Điểm không hợp lệ: {rating}`; không có shop: `Không có shop {code}` |
| `top` | `k: int` | List tối đa `k` chuỗi dạng `1. SL102 4.9 sao` | `k <= 0`: `[]`; `k > n`: trả về cả bảng `n` dòng |
| `rank_of` | `code: str` | `{code} đứng thứ {hang}/{n}` | Không có shop: `Không có shop {code}` |

## 2. Thiết kế dữ liệu và hàm so sánh

* Lưu hai thuộc tính:
  * `_board`: `list` các cặp `(rating, code)` luôn giữ ở trạng thái đã xếp.
  * `_ratings`: `dict` ánh xạ `code -> rating` để kiểm tra "shop đã có" và lấy điểm cũ trong O(1).
* Hàm so sánh "cặp `a` đứng trước cặp `b`":
  * Bằng lời: nếu điểm khác nhau thì cặp có điểm cao hơn đứng trước; nếu cùng điểm thì cặp có mã nhỏ hơn (so sánh chuỗi) đứng trước.
  * Mã giả:

```text
ham comes_before(a, b):
    neu a.rating != b.rating:
        tra ve a.rating > b.rating
    tra ve a.code < b.code
```

## 3. Giải thuật update từng bước và lưu đồ

* B1: Chuẩn hóa `code` bằng `normalize(code)`.
* B2: Kiểm tra `0 <= rating <= 5`. Nếu sai, trả về `Điểm không hợp lệ: {rating}`.
* B3: Kiểm tra `code` có trong `_ratings` không. Nếu không, trả về `Không có shop {code}`.
* B4: Lưu `old_rating = _ratings[code]` và cập nhật `_ratings[code] = rating`.
* B5: Tìm vị trí của `code` trong `_board` và xóa phần tử cũ bằng `pop(idx)`.
* B6: Chèn `(rating, code)` vào đúng vị trí mới trong `_board` bằng một lượt Insertion sort.
* B7: Trả về `Đã cập nhật {code}: {old_rating} -> {rating} sao`.

Lưu đồ:

```text
[Bắt đầu]
   |
   v
[normalize(code)]
   |
   v
<0 <= rating <= 5?> --Không--> [Trả về "Điểm không hợp lệ: ..."]
   | Có
   v
<code có trong _ratings?> --Không--> [Trả về "Không có shop ..."]
   | Có
   v
[Lưu old_rating, cập nhật _ratings[code] = rating]
   |
   v
[Tìm và pop(idx) shop cũ khỏi _board]
   |
   v
[Chèn (rating, code) vào _board (1 lượt Insertion sort)]
   |
   v
[Trả về "Đã cập nhật ..."]
```

Vì sao phải bỏ shop khỏi bảng trước khi chèn lại: nếu không xóa bản cũ thì shop sẽ xuất hiện hai lần trong `_board` và làm sai số lượng shop cũng như hạng của các shop phía sau.

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
| --- | --- | --- |
| `add("SL101", 4.6)` | `Đã thêm SL101: 4.6 sao` | `[(4.6, 'SL101')]` |
| `add("SL102", 4.9)` | `Đã thêm SL102: 4.9 sao` | `[(4.9, 'SL102'), (4.6, 'SL101')]` |
| `add(" sl103 ", 4.6)` | `Đã thêm SL103: 4.6 sao` | `[(4.9, 'SL102'), (4.6, 'SL101'), (4.6, 'SL103')]` |
| `add("SL1A4", 4.0)` | `Mã không hợp lệ: SL1A4` | Không đổi |
| `add("SL104", 5.3)` | `Điểm không hợp lệ: 5.3` | Không đổi |
| `add("SL101", 3.0)` | `Shop đã có: SL101` | Không đổi |
| `add("SL105", 3.8)` | `Đã thêm SL105: 3.8 sao` | `[(4.9, 'SL102'), (4.6, 'SL101'), (4.6, 'SL103'), (3.8, 'SL105')]` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
| --- | --- | --- |
| `add(" sl103 ", 4.6)` (Bẫy 1) | `Đã thêm SL103: 4.6 sao` | `Đã thêm SL103: 4.6 sao` |
| `add("SL1A4", 4.0)` (Bẫy 1) | `Mã không hợp lệ: SL1A4` | `Mã không hợp lệ: SL1A4` |
| Thêm `SL109`, `SL101`, `SL105` cùng `4.6` (Bẫy 2) | `SL101`, `SL105`, `SL109` | `SL101`, `SL105`, `SL109` |
| `add("SL104", 5.3)`, `update("SL101", 7)` (Bẫy 3) | `Điểm không hợp lệ: 5.3`, `Điểm không hợp lệ: 7` | `Điểm không hợp lệ: 5.3`, `Điểm không hợp lệ: 7` |
| `update("SL105", 4.95)` từ cuối lên đầu (Bẫy 4) | `SL105 đứng thứ 1/4`, bảng vẫn có `4` shop | `SL105 đứng thứ 1/4`, bảng vẫn có `4` shop |
| `1000` shop và `2000` lần `update` (Bẫy 5) | Xong trong `< 3` giây, đúng thứ tự | Đạt trong `pytest -q` |

## 6. Độ phức tạp

| Phương thức | Thời gian | Bộ nhớ phụ |
| --- | --- | --- |
| `add` | O(n) — kiểm tra trùng O(1) nhờ `dict`, chèn 1 lượt vào `_board` O(n) | O(1) |
| `update` | O(n) — tra `dict` O(1), tìm và xóa phần tử cũ O(n), chèn lại 1 lượt O(n) | O(1) |
| `top(k)` | O(min(k, n)) — duyệt tối đa `k` phần tử đầu bảng | O(min(k, n)) cho list kết quả |
| `rank_of` | O(n) — kiểm tra tồn tại O(1) nhờ `dict`, duyệt `_board` tìm chỉ số O(n) | O(1) |

So với việc xếp lại cả bảng bằng Insertion sort sau mỗi lần cập nhật: xếp lại cả bảng tốn O(n^2) ở trường hợp xấu, còn chỉ xóa và chèn một lượt vào bảng đã xếp chỉ tốn O(n).