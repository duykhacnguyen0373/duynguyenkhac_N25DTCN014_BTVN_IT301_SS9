# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

Hàng khởi tạo bằng `make_line()` gồm VP001–VP004; `issued = 4`. `head` chỉ khách được gọi kế tiếp, `tail` chỉ khách cuối. Số đã cấp không được tái sử dụng dù khách đã rời hàng.

| Chức năng | Input | Output thường | Bẫy và output |
|---|---|---|---|
| 1. Xem hàng chờ | Chọn `1` | `VP001 -> VP002 -> VP003 -> VP004 -> None`, rồi `Đang chờ: 4 khách` | Rỗng: `None` và `Đang chờ: 0 khách`; sau khi xóa tail, số mới vẫn phải hiện. |
| 2. Lấy số | Chọn `2` | `Đã cấp số VP005. Phía trước có 3 khách.` | Hàng rỗng: `Phía trước có 0 khách.`; node mới là cả head lẫn tail; VP005 rời rồi cấp tiếp là VP006. |
| 3. Gọi khách | Chọn `3` | `Mời khách số VP001 đến quầy.` | Rỗng: `remove_first()` ném `IndexError("danh sách rỗng, không có phần tử để lấy")`; CLI in `Không còn khách trong hàng chờ.`. Gọi node cuối đưa cả head và tail về None. |
| 4. Tra vị trí | Chọn `4`, nhập số | `vp003` cho `VP003 đang ở vị trí 2, còn 1 khách phía trước.` | Sai dạng: `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`; vắng mặt: `Lỗi: Không có số VP001 trong hàng chờ`. |
| 5. Khách bỏ về | Chọn `5`, nhập số | `Khách số VP005 đã rời hàng chờ.` | Sai dạng như mục 4; vắng mặt: `Lỗi: Không có số VP009 trong hàng chờ`. Xóa head, tail hoặc node duy nhất phải cập nhật con trỏ. |
| 6. Thoát | Chọn `6` | `Bưu cục đóng cửa. Hẹn gặp lại!`; kết thúc. | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`; quay về menu. |

## 2. Luồng chương trình

1. `main()` gọi `make_line()`; bốn lần `take_ticket()` tăng `issued` và dùng `add_last()` nối node cuối.
2. Lặp in menu, đọc lựa chọn. Mục 1 duyệt từ head để hiện chuỗi và đếm khách. Mục 2 đếm **trước khi** cấp số. Mục 3 lấy head rồi dời head; nếu hàng hết thì đặt tail thành None.
3. Mục 4/5 đọc số: `normalize()` bỏ khoảng trắng hai đầu, viết hoa và đòi chính xác `VP` cùng ba chữ số ASCII. `find()` trả chỉ số từ 0 hoặc None; `position()` cộng 1; `leave()` xóa node bằng `remove()`.
4. Menu bắt `ValueError` để in `Lỗi: <thông báo>`, bắt `IndexError` khi gọi hàng rỗng, rồi tiếp tục. Lựa chọn sai báo lỗi; mục 6 thoát. Nếu stdin đóng, thoát an toàn.
5. Bất biến sau mọi lần thêm/xóa: hàng rỗng thì `head = tail = None`; hàng không rỗng thì `tail.next = None`. `issued` chỉ tăng khi cấp số, không phụ thuộc số khách còn chờ.

## 3. Sơ đồ head, tail và các node

**Ban đầu (`issued = 4`):**

```mermaid
flowchart LR
  A["VP001 · head"] --> B["VP002"] --> C["VP003"] --> D["VP004 · tail"]
  D --> N["None"]
```

**Gọi VP001 (chức năng 3):**

```mermaid
flowchart LR
  B["VP002 · head"] --> C["VP003"] --> D["VP004 · tail"]
  D --> N["None"]
```

**Cấp VP005 (chức năng 2, `issued = 5`):**

```mermaid
flowchart LR
  B["VP002 · head"] --> C["VP003"] --> D["VP004"] --> E["VP005 · tail"]
  E --> N["None"]
```

Tra `vp003` (chức năng 4) chỉ đọc: sơ đồ giữ nguyên, vị trí là 2. **VP005 bỏ về (chức năng 5):**

```mermaid
flowchart LR
  B["VP002 · head"] --> C["VP003"] --> D["VP004 · tail"]
  D --> N["None"]
```

**Cấp VP006** sau khi khách cuối bỏ về:

```mermaid
flowchart LR
  B["VP002 · head"] --> C["VP003"] --> D["VP004"] --> F["VP006 · tail"]
  F --> N["None"]
```

Nếu `tail` vẫn trỏ đến VP005 đã xóa thì VP006 sẽ không thể duyệt thấy từ `head`.

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `remove_first` | Rỗng | `head = tail = None` | Ném `IndexError(EMPTY_MESSAGE)`; con trỏ không đổi. |
| `remove_first` | Một node | `head = tail = A` | Trả A; `head = tail = None`. |
| `remove_first` | Trúng head, nhiều node | A → B → C | Trả A; head = B, tail = C. |
| `remove_first` | Trúng tail | Chỉ xảy ra khi có một node | Cùng kết quả trường hợp một node. |
| `remove_first` | Giá trị không có | Không tìm theo giá trị | Không áp dụng; luôn bỏ head nếu không rỗng. |
| `remove` | Rỗng | `head = tail = None` | Trả False, không đổi. |
| `remove` | Một node, khớp | `head = tail = A` | Trả True; `head = tail = None`. |
| `remove` | Trúng head | A → B → C | Trả True; head = B, tail = C. |
| `remove` | Trúng tail | A → B → C | Trả True; B.next = None, tail = B. |
| `remove` | Trúng node giữa | A → B → C | Trả True; A.next = C, head và tail không đổi. |
| `remove` | Không có | A → B → C | Trả False; toàn bộ con trỏ không đổi. |

`find()` trả vị trí đầu tiên khi giá trị lặp lại; `remove()` cũng chỉ xóa node khớp đầu tiên. Các phương thức hàng chờ không dùng list Python.

## 5. Big-O

Gọi n là số khách đang chờ, k là độ dài chuỗi nhập. Các phương thức hàng chờ dùng bộ nhớ phụ O(1); `to_text()` tạo chuỗi và mảng tạm O(n).

| Phương thức / hàm | Thời gian | Lý do |
|---|---|---|
| `Node(...)`, `WaitingLine()` | O(1) | Khởi tạo hằng số trường. |
| `add_last(value)`, `remove_first()` | O(1) | Nối trực tiếp ở tail hoặc bỏ trực tiếp ở head. |
| `count()`, `to_text()` | O(n) | Duyệt từ head đến cuối. |
| `find(value)`, `remove(value)` | O(n) | Có thể phải duyệt hết hàng. |
| `take_ticket(line)`, `call_next(line)` | O(1) | Cập nhật bộ đếm và nối tail hoặc bỏ head. |
| `normalize(text)` | O(k) | Cắt khoảng trắng, viết hoa và kiểm tra chuỗi nhập. |
| `position(line, text)`, `leave(line, text)` | O(n + k) | Chuẩn hóa rồi tìm hoặc xóa. |
| `make_line()` | O(1) | Cố định bốn lượt cấp số. |
