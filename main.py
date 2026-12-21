
"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                print("\n--- CHỌN CÁCH SẮP XẾP ---")
                print("1. Theo giờ chiếu tăng dần")
                print("2. Theo ghế trống giảm dần")

                sub_choice = input("Lựa chọn: ").strip()

                if sub_choice == "1":
                    sorted_shows, count = sort_shows(shows, "gio")
                elif sub_choice == "2":
                    sorted_shows, count = sort_shows(shows, "ghe")
                else:
                    print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                    continue

                print("\nMÃ SUẤT | TÊN PHIM | GIỜ CHIẾU | GHẾ TRỐNG")
                print("-" * 55)

                for show in sorted_shows:
                    seats = "Hết vé" if show[3] == 0 else show[3]
                    print(f"{show[0]:<8} | {show[1]:<20} | {show[2]:<10} | {seats}")

                print(f"(xếp xong sau {count} lượt)")

            elif choice == "2":
                code = input("Nhập mã suất: ")
                film = input("Nhập tên phim: ")
                time_text = input("Nhập giờ chiếu (HH:MM): ")
                seats_text = input("Nhập số ghế trống: ")

                new_code = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {new_code} thành công!")

            elif choice == "3":
                code = input("Nhập mã suất cần đặt: ")
                qty_text = input("Nhập số vé cần đặt (1-10): ")

                remaining = book(shows, code, qty_text)
                print(f"Đặt vé thành công! Suất {code.upper()} còn {remaining} ghế.")

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
