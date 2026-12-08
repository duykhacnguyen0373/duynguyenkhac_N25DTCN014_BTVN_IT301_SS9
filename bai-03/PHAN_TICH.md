# Phân tích và thiết kế — CellphoneS Pre-order CLI

## 1. Input / Output

Danh sách ban đầu chứa KH101 đến KH105. Vị trí nhập từ 1, riêng chỉ số nội bộ trong PreorderList đếm từ 0. Mỗi node lưu một mã khách và next. head trỏ tới khách đầu, tail trỏ tới khách cuối, size đếm số node.

| Chức năng | Input | Output bình thường | Trường hợp biên |
|---|---|---|---|
| 1 / 1: Toàn bộ | Chọn 1 rồi 1 | Chuỗi to_text và Tổng: 5 khách | Rỗng: None và Tổng: 0 khách |
| 1 / 2: Một trang | Chọn 1 rồi 2, nhập vị trí | Tối đa 3 dòng dạng 4. KH104 | Vị trí 4 ban đầu chỉ có hai khách; vị trí sai báo lỗi; danh sách rỗng không có vị trí hợp lệ |
| 2: Đặt cọc | Mã khách | Đã nhận cọc của KH106, vị trí 6. | Chuẩn hóa chữ thường, sai dạng hoặc trùng báo lỗi; nếu rỗng thì node mới là cả head và tail |
| 3: Chèn ưu tiên | Mã và vị trí 1..n+1 | Đã chèn khách KH100 vào vị trí 1. | Kiểm tra mã trước vị trí; chèn đầu đổi head; chèn cuối đổi tail; rỗng chỉ được chèn ở vị trí 1 |
| 4: Hủy suất | Vị trí 1..n | Đã hủy suất của KH105. | Rỗng báo lỗi; hủy đầu đổi head; hủy cuối đổi tail; hủy khách duy nhất đưa cả hai về None |
| 5: Thoát | Chọn 5 | Hẹn gặp lại! | Kết thúc vòng lặp |
| Menu sai | Ký tự khác lựa chọn cho phép | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. | Menu phụ: Lựa chọn không hợp lệ. |

Các thông báo dựa trên màn hình mẫu; các câu không xuất hiện trong mẫu được quy ước:
- Mã sai: Lỗi: Mã khách phải có dạng KH và 3 chữ số
- Mã trùng: Lỗi: Mã khách KH101 đã có trong danh sách
- Vị trí không nguyên: Lỗi: Vị trí phải là số nguyên
- Vị trí ngoài khoảng: Lỗi: Vị trí phải từ 1 đến <giới hạn hiện tại>
- Hủy khi trống: Lỗi: Danh sách trống

## 2. Luồng xử lý

1. Khởi tạo make_list() với năm mã khách.
2. Lặp hiển thị menu, đọc lựa chọn.
3. Với xem danh sách: chọn toàn bộ hoặc nhập vị trí; duyệt tới vị trí đó và đọc tối đa ba node liên tiếp.
4. Với đặt cọc: chuẩn hóa mã, kiểm tra định dạng, tìm mã trùng; nối node mới vào tail.
5. Với chèn ưu tiên: kiểm tra mã trước, kiểm tra vị trí từ 1 đến n+1, đổi về chỉ số từ 0 rồi chèn.
6. Với hủy: kiểm tra rỗng, kiểm tra vị trí, tìm node liền trước (nếu có), bỏ liên kết tới node cần xóa và cập nhật head/tail.
7. Bắt lỗi dữ liệu ngay ở CLI, thông báo và trở về menu. Lựa chọn 5 hoặc EOF kết thúc.

Bất biến: size bằng số node duyệt được từ head. Nếu size = 0, head = tail = None; nếu không rỗng, tail là node cuối và tail.next = None.

## 3. Sơ đồ con trỏ

Mỗi ví dụ độc lập, bắt đầu từ A -> B -> C -> None.

### Chèn X vào đầu (k = 1)
```text
Trước: head -> A -> B -> C -> None
                          ^ tail
Sau:   head -> X -> A -> B -> C -> None
                               ^ tail
```
X.next = head cũ; head = X; tail không đổi (nếu ban đầu rỗng, tail = X).

### Chèn X vào giữa (k = 2)
```text
Trước: head -> A -> B -> C -> None
                          ^ tail
Sau:   head -> A -> X -> B -> C -> None
                               ^ tail
```
X.next = A.next (B); A.next = X; head và tail không đổi.

### Chèn X vào cuối (k = n + 1)
```text
Trước: head -> A -> B -> C -> None
                          ^ tail
Sau:   head -> A -> B -> C -> X -> None
                               ^ tail
```
C.next = X; tail = X; X.next = None. Nhờ lưu tail và size, không phải duyệt danh sách để chèn cuối.

### Hủy vị trí n
```text
Trước: head -> A -> B -> C -> None
                          ^ tail
Sau:   head -> A -> B -> None
                     ^ tail
```
Tìm B, đặt B.next = None và tail = B. Nếu chỉ có một node thì head = tail = None.

## 4. Bảng trường hợp biên

| Thao tác | Trước | Sau |
|---|---|---|
| Chèn đầu khi rỗng | head = tail = None | head = tail = X |
| Chèn đầu khi có node | A -> B | X -> A -> B |
| Chèn giữa | A -> B -> C | A -> X -> B -> C |
| Chèn cuối | A -> B | A -> B -> X, tail = X |
| Hủy đầu | A -> B | B, head = tail = B |
| Hủy giữa | A -> B -> C | A -> C |
| Hủy cuối | A -> B -> C | A -> B, tail = B |
| Hủy node duy nhất | A | head = tail = None |
| Hủy rỗng | None | Báo lỗi, không thay đổi |
| Vị trí sai hoặc trùng mã | Danh sách bất kỳ | Báo lỗi, không thay đổi |
| Trang cuối | 5 khách, từ vị trí 4 | KH104, KH105 |

## 5. Big-O

n là số khách hiện tại, k là vị trí tính từ 1, p là kích thước trang.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| count | O(1) | O(1) |
| add_last | O(1) | O(1) |
| get | O(k) | O(1) |
| find | O(n) | O(1) |
| insert_at | O(1) đầu/cuối; O(k) giữa | O(1) |
| remove_at | O(1) đầu; O(k) giữa/cuối | O(1) |
| page (phương thức generator) | O(k+p) | O(1) |
| page (hàm nghiệp vụ) | O(k+p) | O(p) lưu kết quả, p=3 cố định |
| to_text | O(n) | O(n) chuỗi và list tạm hiển thị |
| deposit | O(n) vì kiểm tra trùng | O(1) |
| insert_priority | O(n) vì kiểm tra trùng | O(1) |
| cancel | O(k) | O(1) |

get(k-1) duyệt k-1 bước next; với chèn hoặc hủy vị trí k > 1 cần tìm node vị trí k-1, tức k-2 bước next từ head (thăm k-1 node trước node cần thao tác). Chèn cuối là ngoại lệ O(1) nhờ tail và size. Xóa cuối vẫn O(n) vì danh sách liên kết đơn không có prev.

### So sánh với list Python

| Thao tác | Python list | Danh sách liên kết đơn này |
|---|---|---|
| Chèn đầu | O(n), dời n phần tử | O(1), chỉ đổi con trỏ |
| Xóa đầu | O(n) | O(1) |
| Thêm cuối | O(1) khấu hao | O(1) |
| Xóa cuối | O(1) | O(n) |
| Lấy theo chỉ số | O(1) | O(n) trường hợp xấu nhất |

Không dùng list Python để lưu khách. Danh sách tạm trong to_text chỉ phục vụ hiển thị.

## 6. Kiểm thử

Chạy python kiem_tra.py. Đây là bộ kiểm thử tự tạo dựa trên yêu cầu được cung cấp, không phải bộ kiểm thử gốc của giảng viên. Chưa có mã nguồn mẫu gốc để đối chiếu chính xác các chữ ký hàm và thông báo lỗi chưa có trong đề.
