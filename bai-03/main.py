"""Chương trình menu đặt cọc CellphoneS. Chạy: python main.py."""
from dat_coc import make_list, deposit, insert_priority, cancel, page


def show_menu():
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_list(line):
    print("1. Toàn bộ  2. Một trang 3 khách")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print(line.to_text())
        print(f"Tổng: {line.count()} khách")
    elif choice == "2":
        position = input("Từ vị trí: ")
        for index, code in page(line, position):
            print(f"{index}. {code}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    line = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                view_list(line)
            elif choice == "2":
                code, position = deposit(line, input("Mã khách: "))
                print(f"Đã nhận cọc của {code}, vị trí {position}.")
            elif choice == "3":
                text = input("Mã khách: ")
                position = input("Vị trí: ")
                code, position = insert_priority(line, text, position)
                print(f"Đã chèn khách {code} vào vị trí {position}.")
            elif choice == "4":
                code = cancel(line, input("Vị trí: "))
                print(f"Đã hủy suất của {code}.")
            elif choice == "5":
                print("Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except (ValueError, IndexError) as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
