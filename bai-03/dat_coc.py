"""Nghiệp vụ đặt cọc bằng danh sách liên kết đơn có head và tail."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        return self.size

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return None

    def get(self, index):
        """Lấy giá trị theo chỉ số từ 0."""
        if not isinstance(index, int) or not 0 <= index < self.size:
            raise IndexError("Vị trí không hợp lệ")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value

    def insert_at(self, index, value):
        """Chèn theo chỉ số từ 0."""
        if not isinstance(index, int) or not 0 <= index <= self.size:
            raise IndexError("Vị trí không hợp lệ")

        # Chèn cuối (kể cả danh sách rỗng).
        if index == self.size:
            self.add_last(value)
            return

        node = Node(value)
        if index == 0:
            node.next = self.head
            self.head = node
        else:
            # Tìm node ngay trước vị trí muốn chèn.
            previous = self.head
            for _ in range(index - 1):
                previous = previous.next
            node.next = previous.next
            previous.next = node
        self.size += 1

    def remove_at(self, index):
        """Xóa và trả giá trị ở chỉ số từ 0."""
        if self.head is None:
            raise IndexError("Danh sách rỗng")
        if not isinstance(index, int) or not 0 <= index < self.size:
            raise IndexError("Vị trí không hợp lệ")

        if index == 0:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                self.tail = None
        else:
            previous = self.head
            for _ in range(index - 1):
                previous = previous.next
            removed = previous.next
            previous.next = removed.next
            if removed is self.tail:
                self.tail = previous
        self.size -= 1
        return removed.value

    def page(self, start, size=3):
        """Sinh tối đa size khách, bắt đầu từ chỉ số start (0-based)."""
        if not isinstance(start, int) or not 0 <= start < self.size:
            raise IndexError("Vị trí không hợp lệ")
        if not isinstance(size, int) or size < 0:
            raise ValueError("Kích thước trang không hợp lệ")
        current = self.head
        for _ in range(start):
            current = current.next
        for _ in range(size):
            if current is None:
                break
            yield current.value
            current = current.next


def make_list():
    line = PreorderList()
    for number in range(101, 106):
        line.add_last(f"KH{number}")
    return line


def normalize(text):
    """Chuẩn hóa và kiểm tra mã khách."""
    code = str(text).strip().upper()
    if (
        len(code) != 5
        or not code.startswith("KH")
        or not code[2:].isascii()
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    return code


def validate_customer(line, text):
    code = normalize(text)
    if line.find(code) is not None:
        raise ValueError(f"Mã khách {code} đã có trong danh sách")
    return code


def validate_position(text, limit):
    if not isinstance(text, (str, int)) or isinstance(text, bool):
        raise ValueError("Vị trí phải là số nguyên")
    try:
        position = int(text)
    except (ValueError, TypeError):
        raise ValueError("Vị trí phải là số nguyên") from None
    if not 1 <= position <= limit:
        raise ValueError(f"Vị trí phải từ 1 đến {limit}")
    return position


def deposit(line, text):
    code = validate_customer(line, text)
    line.add_last(code)
    return code, line.count()


def insert_priority(line, text, position):
    # Mã phải được kiểm tra trước vị trí.
    code = validate_customer(line, text)
    position = validate_position(position, line.count() + 1)
    line.insert_at(position - 1, code)
    return code, position


def cancel(line, position):
    if line.count() == 0:
        raise ValueError("Danh sách trống")
    position = validate_position(position, line.count())
    return line.remove_at(position - 1)


def page(line, position):
    position = validate_position(position, line.count())
    return tuple(enumerate(line.page(position - 1, 3), start=position))
