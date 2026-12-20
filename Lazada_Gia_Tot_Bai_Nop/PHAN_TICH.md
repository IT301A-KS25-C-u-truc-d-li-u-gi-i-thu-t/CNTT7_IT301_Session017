# PHÂN TÍCH LỖI – LAZADA DẢI GIÁ TỐT

## 1. Chạy tay mã hiện tại với k = 3

- Ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`.
- Lượt 1 (i = 0): min_index = 7, đổi 259 với 75: `[75, 99, 149, 389, 129, 99, 459, 259, 199]`.
- Lượt 2 (i = 1): min_index = 1, không đổi giá trị: `[75, 99, 149, 389, 129, 99, 459, 259, 199]`.
- Lượt 3 (i = 2): min_index = 5, đổi 149 với 99: `[75, 99, 99, 389, 129, 149, 459, 259, 199]`.

Kết quả `[75, 99, 99]` đúng vì sau mỗi lượt Selection sort đặt giá nhỏ nhất còn lại vào đầu phần chưa xếp. Tuy nhiên, hàm xếp trực tiếp trên list gốc nên thứ tự đăng bán bị thay đổi.

## 2. Dòng gây thay đổi list gốc

`prices[i], prices[min_index] = prices[min_index], prices[i]` hoán đổi phần tử ngay trên list được truyền vào. Sửa bằng `a = prices.copy()` rồi thực hiện Selection sort trên a và trả về `a[:k]`.

## 3. Trường hợp k âm và k = 0

Với k = -2, `range(-2)` chạy 0 lượt. Sau lần gọi k = 3 trong kịch bản cũ, `prices[:-2]` trả về `[75, 99, 99, 389, 129, 149, 459]` vì lát cắt bỏ hai phần tử cuối. Với k = 0, vòng lặp cũng chạy 0 lượt và `prices[:0]` tình cờ trả về list rỗng đúng yêu cầu. Cần kiểm tra `if k <= 0: return []` trước khi xử lý.

## 4. Trường hợp k lớn hơn số món

List 4 món chỉ có chỉ số 0 đến 3. Ở lượt thứ 5 (i = 4), min_index = 4, vòng trong không chạy. Dòng hoán đổi `prices[i], prices[min_index] = prices[min_index], prices[i]` truy cập chỉ số 4 không tồn tại, gây IndexError. Sửa bằng `k = min(k, len(a))` sau khi kiểm tra k không dương.

## 5. Số phép so sánh và độ phức tạp

Đặt m = min(max(k, 0), n). Số phép so sánh là:

C = (n - 1) + (n - 2) + ... + (n - m) = m(2n - m - 1)/2.

Với n = 2000, k = 5:

- Xếp 5 lượt: 1999 + 1998 + 1997 + 1996 + 1995 = 9985 phép so sánh.
- Xếp toàn bộ: 2000 × 1999 / 2 = 1999000 phép so sánh.
- Xếp toàn bộ cần khoảng 200,2 lần số phép so sánh của 5 lượt.

Thời gian với k dương là O(n + nm), gồm sao chép list và các lượt Selection sort; với 1 <= m <= n thì là O(nm). Khi k <= 0, thời gian O(1).

## 6. Khi nào nên xếp k lượt?

Nên dùng khi chỉ cần vài giá nhỏ nhất và k nhỏ hơn nhiều so với n. Khi k >= n - 1 (với n >= 1), số phép so sánh bằng xếp toàn bộ vì lượt cuối không cần so sánh. Với list rỗng cả hai đều không cần so sánh. Khi k gần n, lợi ích giảm.

## 7. Bộ nhớ phụ

Bản sao a cần O(n) bộ nhớ; list kết quả cần O(m). Tổng bộ nhớ bổ sung là O(n) trong trường hợp k dương, còn k <= 0 chỉ cần O(1). Có thể giữ một max-heap chứa tối đa m giá nhỏ nhất khi duyệt list, sau đó lấy các giá theo thứ tự tăng dần. Cách này không cần chép toàn bộ list và dùng O(m) bộ nhớ. Đây chỉ là phương án tham khảo, không thay thế Selection sort trong bài nộp.

## 8. Năm bộ dữ liệu thử

Các kết quả thực tế dưới đây được lấy từ việc chạy hàm đã sửa.

| Trường hợp | prices | k | Mong đợi | Thực tế | Kết luận |
|---|---|---:|---|---|---|
| List rỗng | [] | 3 | [] | [] | ĐẠT |
| Tắt dải | [3, 1, 2] | 0 | [] | [] | ĐẠT |
| k âm | [3, 1, 2] | -2 | [] | [] | ĐẠT |
| k lớn hơn số món | [120, 80, 95, 60] | 10 | [60, 80, 95, 120] | [60, 80, 95, 120] | ĐẠT |
| Giá trùng | [99, 75, 99, 149] | 3 | [75, 99, 99] | [75, 99, 99] | ĐẠT |

## 9. Kiểm chứng chương trình

Kết quả `python gia_tot.py`:

```text
Dải Giá tốt (3 món): [75, 99, 99]
Trang gốc vẫn theo thứ tự đăng bán: [259, 99, 149, 389, 129, 99, 459, 75, 199]
Tắt dải Giá tốt (k = 0): []
k = -2 do lỗi cấu hình: []
Shop chỉ có 4 món, xin 10: [60, 80, 95, 120]
```

Kết quả chạy `python -m pytest -q`:

```text
.....                                                                    [100%]
5 passed in 0.09s
```
