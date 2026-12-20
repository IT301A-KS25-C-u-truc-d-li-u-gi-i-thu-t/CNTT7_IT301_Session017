# PHÂN TÍCH – LAZADA ĐIỀU PHỐI ĐƠN HÀNG

## 1. Input/Output

- `priority_rank(label: str) -> int`: bỏ khoảng trắng hai đầu, chuẩn hóa chữ hoa/thường; Hỏa tốc = 0, Nhanh = 1, Tiêu chuẩn = 2; nhãn lạ hoặc rỗng = -1.
- `time_to_minutes(text: str) -> int`: đúng 5 ký tự HH:MM, bốn chữ số ASCII, giờ 0–23, phút 0–59; trả giờ × 60 + phút; sai định dạng hoặc phạm vi trả -1.
- `dispatch_order(orders: list[tuple[str,str,str]]) -> list[str]`: đơn hợp lệ in theo thứ tự khóa, nhãn chuẩn; đơn sai in thông báo theo thứ tự nhận, ưu tiên kiểm tra nhãn trước giờ. Rỗng trả `["Không có đơn"]`. Không sửa đầu vào. Mã phân xử khi trùng mức và giờ. Với 5003 đơn gần xếp xong, dùng Insertion sort để tránh duyệt toàn bộ các cặp.

## 2. Thiết kế khóa và mã giả

Mỗi đơn hợp lệ được lưu thành cặp `(key, line)` với `key = (rank, minutes, code)` và `line` là chuỗi hiển thị. Python so sánh tuple từ trái sang phải: chỉ khi hạng bằng nhau mới xét phút, rồi mã. Một phép so sánh khóa đủ cả ba quy tắc.

```text
Nếu orders rỗng: trả ["Không có đơn"]
valid = []; errors = []
Với mỗi (code, label, clock) trong orders:
    rank = priority_rank(label)
    Nếu rank = -1: ghi lỗi nhãn; tiếp tục
    minutes = time_to_minutes(clock)
    Nếu minutes = -1: ghi lỗi giờ; tiếp tục
    Thêm ((rank, minutes, code), dòng chuẩn) vào valid
Với i từ 1 đến len(valid)-1:
    current = valid[i]; j = i-1
    Trong khi j >= 0 và valid[j].key > current.key:
        valid[j+1] = valid[j]; j = j-1
    valid[j+1] = current
Trả các dòng trong valid nối với errors
```

## 3. Lựa chọn thuật toán

Giả sử 5000 đơn đầu đã tăng dần, ba đơn nhỏ nhất ở cuối cũng tăng dần như test. n = 5003. Chỉ đếm phép so sánh khóa, không đếm kiểm tra chỉ số.

- Selection sort chuẩn: n(n−1)/2 = 12.512.503 phép so sánh, không tận dụng dữ liệu gần xếp.
- Bubble sort chuẩn (duyệt trái sang phải, thu hẹp biên): 12.512.503 phép. Có cờ dừng sớm vẫn cần 5000 lượt có đổi chỗ và một lượt xác nhận (nếu còn cặp), vì mỗi đơn nhỏ chỉ tiến sang trái tối đa một vị trí mỗi lượt. Số phép là tổng từ 5002 xuống 2 = 12.512.502, gần như không tiết kiệm. Biến thể duyệt ngược có thể tốt hơn trên dữ liệu này, nhưng không phải chiều duyệt chuẩn đang xét.
- Insertion sort: 4999 phép cho đoạn đã xếp, 5000 cho đơn Hỏa tốc đầu, 5001 cho mỗi đơn Hỏa tốc tiếp theo (5000 lần dịch và một lần dừng). Tổng 20.001 phép. Có 15.000 nghịch thế. Chọn Insertion sort vì chi phí O(m + I), với I là số nghịch thế và m là số đơn hợp lệ.

## 4. Các bước và lưu đồ

B1. Nếu danh sách rỗng, trả thông báo. B2. Tạo hai danh sách mới. B3. Duyệt đơn theo thứ tự nhận, kiểm tra nhãn rồi giờ; lưu lỗi hoặc khóa và dòng chuẩn. B4. Chạy Insertion sort trên danh sách hợp lệ: giữ phần tử hiện tại, dịch các khóa lớn hơn sang phải, chèn vào vị trí đúng. B5. Nối các dòng hợp lệ với thông báo lỗi và trả về.

```mermaid
flowchart TD
 A([Bắt đầu]) --> B{Rỗng?}
 B -- Có --> C[Trả Không có đơn]
 B -- Không --> D[Tạo valid và errors]
 D --> E{Còn đơn?}
 E -- Có --> F{Nhãn hợp lệ?}
 F -- Không --> G[Ghi lỗi nhãn]
 F -- Có --> H{Giờ hợp lệ?}
 H -- Không --> J[Ghi lỗi giờ]
 H -- Có --> K[Lưu khóa và dòng chuẩn]
 G --> E
 J --> E
 K --> E
 E -- Không --> L[Insertion sort theo khóa]
 L --> M[Nối dòng hợp lệ và lỗi]
 M --> N([Trả kết quả])
 C --> N
```

## 5. Chạy tay kịch bản

Viết tắt mã bằng bốn chữ số cuối. Sau lọc, 1005 sai nhãn, 1007 sai giờ; giữ lỗi theo thứ tự này.

| Lượt | Danh sách hợp lệ |
|---|---|
| Ban đầu | 1001, 1002, 1003, 1004, 1006, 0999 |
| i=1 | 1002, 1001, 1003, 1004, 1006, 0999 |
| i=2 | 1003, 1002, 1001, 1004, 1006, 0999 |
| i=3 | 1003, 1004, 1002, 1001, 1006, 0999 |
| i=4 | 1003, 1006, 1004, 1002, 1001, 0999 |
| i=5 | 0999, 1003, 1006, 1004, 1002, 1001 |

Cuối cùng nối hai dòng lỗi.

## 6. Kiểm thử thực tế

| Ca | Đầu vào | Mong đợi | Thực tế |
|---|---|---|---|
| Rỗng | [] | ['Không có đơn'] | ['Không có đơn']; nguồn không đổi |
| Chuẩn hóa | [('A', ' hỏa tốc ', '08:40'), ('B', 'NHANH', '08:00')] | ['A \| Hỏa tốc \| 08:40', 'B \| Nhanh \| 08:00'] | ['A \| Hỏa tốc \| 08:40', 'B \| Nhanh \| 08:00']; nguồn không đổi |
| Sai nhãn và giờ | [('A', 'Siêu tốc', '25:10'), ('B', '', '08:00'), ('C', 'Nhanh', '24:00'), ('D', 'Nhanh', '8:05'), ('E', 'Nhanh', '07:60'), ('F', 'Nhanh', 'ab:cd'), ('G', 'Nhanh', '08:00')] | ['G \| Nhanh \| 08:00', "Bỏ qua A: mức ưu tiên 'Siêu tốc' không hợp lệ", "Bỏ qua B: mức ưu tiên '' không hợp lệ", "Bỏ qua C: giờ '24:00' không hợp lệ", "Bỏ qua D: giờ '8:05' không hợp lệ", "Bỏ qua E: giờ '07:60' không hợp lệ", "Bỏ qua F: giờ 'ab:cd' không hợp lệ"] | ['G \| Nhanh \| 08:00', "Bỏ qua A: mức ưu tiên 'Siêu tốc' không hợp lệ", "Bỏ qua B: mức ưu tiên '' không hợp lệ", "Bỏ qua C: giờ '24:00' không hợp lệ", "Bỏ qua D: giờ '8:05' không hợp lệ", "Bỏ qua E: giờ '07:60' không hợp lệ", "Bỏ qua F: giờ 'ab:cd' không hợp lệ"]; nguồn không đổi |
| Trùng mức và giờ | [('C', 'Hỏa tốc', '08:40'), ('A', 'Hỏa tốc', '08:40'), ('B', 'Hỏa tốc', '08:40')] | ['A \| Hỏa tốc \| 08:40', 'B \| Hỏa tốc \| 08:40', 'C \| Hỏa tốc \| 08:40'] | ['A \| Hỏa tốc \| 08:40', 'B \| Hỏa tốc \| 08:40', 'C \| Hỏa tốc \| 08:40']; nguồn không đổi |
| Giữ nguồn | [('B', 'Nhanh', '09:00'), ('A', 'Nhanh', '08:00')] | ['A \| Nhanh \| 08:00', 'B \| Nhanh \| 09:00'] | ['A \| Nhanh \| 08:00', 'B \| Nhanh \| 09:00']; nguồn không đổi |
| 5003 đơn | 5000 đơn Tiêu chuẩn 08:00 mã LZ00000–LZ04999, thêm LZ90000–LZ90002 Hỏa tốc 23:59 | 3 Hỏa tốc theo mã, sau đó 5000 Tiêu chuẩn theo mã; 5003 dòng | Khớp toàn bộ 5003 dòng; 0.013112 giây |

Bộ pytest theo đề: 5 passed in 0.08s.

## 7. Độ phức tạp

Với n đơn đầu vào, m đơn hợp lệ, giả sử độ dài chuỗi bị chặn: lọc và tạo kết quả O(n), Insertion sort O(m + I). Tốt nhất O(n) khi đã xếp hoặc không có đơn hợp lệ; xấu nhất O(n²) khi tất cả hợp lệ và thứ tự ngược. Bộ nhớ phụ O(n) cho danh sách hợp lệ, lỗi và kết quả; riêng thao tác chèn O(1). Không sửa danh sách nguồn.
