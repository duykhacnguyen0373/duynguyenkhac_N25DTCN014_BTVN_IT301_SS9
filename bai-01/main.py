"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                print(line.to_text())
                print(f"Đang chờ: {line.count()} khách")
            elif choice == "2":
                ahead = line.count()
                number = take_ticket(line)
                print(f"Đã cấp số {number}. Phía trước có {ahead} khách.")
            elif choice == "3":
                try:
                    print(f"Mời khách số {call_next(line)} đến quầy.")
                except IndexError:
                    print("Không còn khách trong hàng chờ.")
            elif choice == "4":
                number = input("Số thứ tự: ")
                rank = position(line, number)
                print(f"{number.strip().upper()} đang ở vị trí {rank}, còn {rank - 1} khách phía trước.")
            elif choice == "5":
                number = leave(line, input("Số thứ tự: "))
                print(f"Khách số {number} đã rời hàng chờ.")
            elif choice == "6":
                print("Bưu cục đóng cửa. Hẹn gặp lại!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            # Cho phép đóng stdin mà không treo vòng lặp menu.
            return


if __name__ == "__main__":
    main()
