# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --------- | ------------------- | ------------------------ | ----------------------- |
| Xem hai quầy | Không có | In danh sách khách của quầy 1 và quầy 2 | Quầy rỗng hiển thị `None` |
| Khách vào quầy | lane_text: str | Cấp số tiếp theo, thêm khách vào cuối quầy và in số khách | `Quầy phải là 1 hoặc 2` nếu nhập sai |
| Đóng quầy 2 | choice: str | Gộp khách quầy 2 vào quầy 1 theo số thứ tự tăng dần | `Lựa chọn không hợp lệ.` nếu chọn sai; quầy 2 rỗng thì chuyển 0 khách |
| Phục vụ khách | lane_text: str | Xóa khách đầu hàng và in số khách được phục vụ | `Quầy phải là 1 hoặc 2` nếu nhập sai; `Quầy 1 không có khách` hoặc `Quầy 2 không có khách` nếu quầy rỗng |
| Đo so sánh | Không có | In thời gian chạy của hai giải pháp với n = 500, 1.000, 2.000 | Không có dữ liệu nhập |
| Thoát | Không có | In `Co.opmart cảm ơn quý khách!` và kết thúc | Không có |

## 2. Luồng chương trình
Tạo siêu thị mẫu bằng `make_store()`.
Hiển thị menu chính.
Nhận lựa chọn của người dùng.
Thực hiện chức năng tương ứng:
   - Chọn 1: Hiển thị hai quầy.
   - Chọn 2: Nhập số quầy, cấp số thứ tự và thêm khách vào cuối quầy.
   - Chọn 3: Chọn giải pháp 1 hoặc 2 để gộp quầy 2 vào quầy 1.
   - Chọn 4: Nhập số quầy và phục vụ khách đầu hàng.
   - Chọn 5: Đo thời gian hai giải pháp.
   - Chọn 6: Thoát chương trình.
Nếu dữ liệu sai, in thông báo lỗi và tiếp tục menu.
Nếu chọn thoát, kết thúc chương trình.

## 3. Hai giải pháp

### Giải pháp 1

Ý tưởng:
- Lấy node đầu tiên của quầy 2.
- Tách node đó ra khỏi quầy 2.
- Tìm vị trí phù hợp trong quầy 1.
- Nối node vào đúng vị trí để giữ thứ tự tăng dần.
- Lặp lại đến khi quầy 2 rỗng.

Ví dụ:
Ban đầu:Quầy 1: 101 -> 104 -> 109 -> None
Quầy 2: 103 -> 106 -> 108 -> None

Chuyển từng node:
Chuyển 103: 101 -> 103 -> 104 -> 109 -> None
Chuyển 106: 101 -> 103 -> 104 -> 106 -> 109 -> None
Chuyển 108: 101 -> 103 -> 104 -> 106 -> 108 -> 109 -> None

Kết quả:
Quầy 1: 101 -> 103 -> 104 -> 106 -> 108 -> 109 -> None
Quầy 2: None

Số node phải đi qua:
Gọi n là số khách ban đầu ở quầy 1, m là số khách ở quầy 2.
- Mỗi lần chuyển một node phải tìm vị trí chèn trong quầy 1.
- Trường hợp xấu nhất phải duyệt khoảng n + m node cho mỗi lần chèn.
- Tổng thời gian: O(m × (n + m)).
- Bộ nhớ phụ: O(1), không tạo danh sách mới hoặc node mới.


### Giải pháp 2
Ý tưởng:
- Dùng hai con trỏ, một con trỏ ở quầy 1 và một con trỏ ở quầy 2.
- So sánh số thứ tự của hai node hiện tại.
- Chọn node có số nhỏ hơn và nối vào danh sách kết quả.
- Di chuyển con trỏ của quầy vừa lấy node.
- Khi một quầy hết khách, nối phần còn lại của quầy kia vào cuối.
- Cập nhật head, tail và làm rỗng quầy 2.

Ví dụ:
Ban đầu:
Quầy 1: 101 -> 104 -> 109 -> None
Quầy 2: 103 -> 106 -> 108 -> None

So sánh lần lượt:
101 < 103: lấy 101
103 < 104: lấy 103
104 < 106: lấy 104
106 < 109: lấy 106
108 < 109: lấy 108
Lấy phần còn lại: 109

Kết quả:
Quầy 1: 101 -> 103 -> 104 -> 106 -> 108 -> 109 -> None
Quầy 2: None

Số node phải đi qua:
- Duyệt quầy 2 một lần để đếm số node cần chuyển.
- Duyệt hai quầy để gộp các node.
- Mỗi node chỉ được xử lý một số lần cố định.
- Tổng thời gian: O(n + m).
- Bộ nhớ phụ: O(1), chỉ dùng các biến con trỏ.


## 4. So sánh

| Tiêu chí                | Giải pháp 1 | Giải pháp 2 |
| ----------------------- | ----------- | ----------- |
| Tốc độ (Big-O) | O(m × (n + m)), chậm khi dữ liệu lớn | O(n + m), nhanh hơn |
| Bộ nhớ phụ | O(1) | O(1) |
| Độ dễ đọc | Dễ hiểu vì lấy từng node rồi tìm vị trí chèn | Cần hiểu cách di chuyển hai con trỏ |
| Dễ bảo trì | Dễ sửa từng bước chèn node | Cần chú ý cập nhật head, tail và các liên kết |
| Phù hợp ngày đông khách | Không phù hợp khi số lượng khách lớn | Phù hợp khi số lượng khách lớn |

Phiên bản Python, máy đo: Python 3.14.5, Windows 11.

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ---------------- | ---------------- |
| 500   |     42.58        |      0.28        |
| 1.000 |     107.46       |      0.48        |
| 2.000 |     234.21       |       0.50       |

Lựa chọn và lý do:
chọn giải pháp 2 vì có độ phức tạp O(n + m), chỉ cần duyệt qua các node của hai quầy và nối lại theo đúng thứ tự.
Giải pháp này sử dụng bộ nhớ phụ O(1), không tạo node mới và đáp ứng yêu cầu xử lý hai quầy có 100.000 khách mỗi quầy trong vòng 1 giây.
Giải pháp 1 dễ hiểu hơn nhưng phải tìm vị trí chèn cho từng node nên thời gian tăng nhanh khi số lượng khách lớn.