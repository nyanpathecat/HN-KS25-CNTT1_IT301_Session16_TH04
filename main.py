"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            # Hết dữ liệu nhập thì thoát an toàn.
            print()
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            return

        if choice == "1":
            # Chức năng 1: chỉ xem, không sửa danh sách chờ.
            ordered = boarding_order(passengers)
            if not ordered:
                print("Không còn khách chờ")
            else:
                for index, passenger in enumerate(ordered, start=1):
                    print(f"{index}. {passenger[0]} | {passenger[1]} | ghế {passenger[2]}")

        elif choice == "2":
            # Chức năng 2: check-in; vẫn hỏi đủ ba dữ liệu rồi mới kiểm tra.
            ticket = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")
            try:
                saved_ticket = check_in(passengers, ticket, group, seat)
                print(f"Đã check-in {saved_ticket}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: mời k khách đầu danh sách lên máy bay.
            k_text = input("Số khách cần mời: ")
            try:
                invited = board(passengers, k_text)
                print("Mời lên máy bay: " + ", ".join(invited))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Chức năng 4: thoát chương trình.
            if passengers:
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            else:
                print("Không còn khách chờ. Tạm biệt!")
            return

        else:
            # Lựa chọn menu không hợp lệ: báo lỗi và in lại menu.
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
