"""Bộ kiểm thử tự tạo theo 6 nhóm yêu cầu; không phải bộ kiểm thử gốc."""
import os
import subprocess
import sys
from pathlib import Path
from dat_coc import PreorderList, make_list, deposit, insert_priority, cancel, page


def check_error(kind, message, action):
    try:
        action()
    except kind as exc:
        assert str(exc) == message, str(exc)
    else:
        raise AssertionError(f"Thiếu lỗi {message}")


def invariant(line, values):
    current = line.head
    for expected in values:
        assert current is not None and current.value == expected
        current = current.next
    assert current is None
    assert line.count() == len(values)
    if values:
        assert line.head.value == values[0]
        assert line.tail.value == values[-1]
        assert line.tail.next is None
    else:
        assert line.head is None and line.tail is None
    assert line.to_text() == " -> ".join((*values, "None"))


def check_get_and_append():
    line = make_list()
    invariant(line, ("KH101", "KH102", "KH103", "KH104", "KH105"))
    assert line.get(0) == "KH101"
    assert line.get(4) == "KH105"
    check_error(IndexError, "Vị trí không hợp lệ", lambda: line.get(5))
    line.add_last("KH106")
    invariant(line, ("KH101", "KH102", "KH103", "KH104", "KH105", "KH106"))


def check_insert():
    line = PreorderList()
    line.insert_at(0, "B")
    invariant(line, ("B",))
    assert line.head is line.tail
    line.insert_at(0, "A")
    line.insert_at(1, "X")
    line.insert_at(3, "C")
    invariant(line, ("A", "X", "B", "C"))
    line.add_last("D")
    invariant(line, ("A", "X", "B", "C", "D"))
    check_error(IndexError, "Vị trí không hợp lệ", lambda: line.insert_at(7, "Z"))


def check_remove():
    line = PreorderList()
    for code in ("A", "B", "C", "D"):
        line.add_last(code)
    assert line.remove_at(0) == "A"
    assert line.remove_at(1) == "C"
    assert line.remove_at(1) == "D"
    invariant(line, ("B",))
    line.add_last("E")
    invariant(line, ("B", "E"))
    assert line.remove_at(1) == "E"
    assert line.remove_at(0) == "B"
    invariant(line, ())
    check_error(IndexError, "Danh sách rỗng", lambda: line.remove_at(0))
    line.add_last("F")
    invariant(line, ("F",))


def check_page():
    line = make_list()
    assert page(line, "1") == ((1, "KH101"), (2, "KH102"), (3, "KH103"))
    assert page(line, "4") == ((4, "KH104"), (5, "KH105"))
    assert page(line, "5") == ((5, "KH105"),)
    check_error(ValueError, "Vị trí phải từ 1 đến 5", lambda: page(line, "0"))
    check_error(ValueError, "Vị trí phải từ 1 đến 5", lambda: page(line, "6"))
    check_error(ValueError, "Vị trí phải là số nguyên", lambda: page(line, "x"))


def check_business():
    line = make_list()
    assert deposit(line, " kh106 ") == ("KH106", 6)
    check_error(ValueError, "Mã khách phải có dạng KH và 3 chữ số",
                lambda: insert_priority(line, "invalid", "x"))
    check_error(ValueError, "Mã khách KH101 đã có trong danh sách",
                lambda: insert_priority(line, "kh101", "0"))
    check_error(ValueError, "Vị trí phải từ 1 đến 7",
                lambda: insert_priority(line, "KH107", "8"))
    assert insert_priority(line, "KH107", "7") == ("KH107", 7)
    assert cancel(line, "7") == "KH107"
    assert deposit(line, "KH108") == ("KH108", 7)
    assert insert_priority(line, "KH100", "1") == ("KH100", 1)
    check_error(ValueError, "Vị trí phải từ 1 đến 8", lambda: cancel(line, "9"))
    while line.count():
        cancel(line, 1)
    invariant(line, ())
    check_error(ValueError, "Danh sách trống", lambda: cancel(line, "1"))
    assert insert_priority(line, "KH999", "1") == ("KH999", 1)
    invariant(line, ("KH999",))


def check_cli():
    keys = ["1", "1", "1", "2", "4", "1", "x",
            "2", "kh106", "3", "KH101", "0",
            "3", "KH107", "7", "4", "7",
            "2", "KH108", "1", "1", "4", "x",
            "3", "KH109", "9", "x", "5"]
    result = subprocess.run(
        [sys.executable, "main.py"], cwd=Path(__file__).resolve().parent,
        input="\n".join(keys) + "\n", capture_output=True,
        text=True, encoding="utf-8", timeout=10,
        env=dict(os.environ, PYTHONIOENCODING="utf-8"),
    )
    assert result.returncode == 0, result.stderr
    fragments = [
        "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None",
        "Tổng: 5 khách", "4. KH104", "5. KH105",
        "Lựa chọn không hợp lệ.", "Đã nhận cọc của KH106, vị trí 6.",
        "Lỗi: Mã khách KH101 đã có trong danh sách",
        "Đã chèn khách KH107 vào vị trí 7.",
        "Đã hủy suất của KH107.",
        "Đã nhận cọc của KH108, vị trí 7.",
        "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> KH106 -> KH108 -> None",
        "Lỗi: Vị trí phải là số nguyên",
        "Lỗi: Vị trí phải từ 1 đến 8",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Hẹn gặp lại!",
    ]
    start = 0
    for fragment in fragments:
        index = result.stdout.find(fragment, start)
        assert index >= 0, f"Thiếu thông báo: {fragment}"
        start = index + len(fragment)


if __name__ == "__main__":
    checks = [
        ("Khởi tạo, get và thêm cuối", check_get_and_append),
        ("Chèn đầu, giữa, cuối và rỗng", check_insert),
        ("Hủy đầu, giữa, cuối và rỗng", check_remove),
        ("Phân trang và vị trí sai", check_page),
        ("Nghiệp vụ và các trường hợp biên", check_business),
        ("Chạy menu CLI", check_cli),
    ]
    passed = 0
    for name, check in checks:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except Exception as exc:
            print("CHƯA ĐẠT |", name, "-", type(exc).__name__, exc)
    print(f"Kết quả: {passed}/{len(checks)} mục đạt (bộ kiểm thử tự tạo)")
    sys.exit(0 if passed == len(checks) else 1)
