
"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()

    try:
        if len(time_text) != 5 or time_text[2] != ":":
            raise ValueError

        hour = int(time_text[:2])
        minute = int(time_text[3:])

        if not (8 <= hour <= 23 and 0 <= minute <= 59):
            raise ValueError

    except ValueError:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip()

    for show in shows:
        if show[0].lower() == code.lower():
            return show

    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    film = film.strip()

    if not code or any(show[0].lower() == code.lower() for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    if not film:
        raise ValueError("Tên phim không được để trống")

    time_text = check_time(time_text)

    try:
        seats = int(seats_text)
        if not 0 <= seats <= 200:
            raise ValueError
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])
    return code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ."""
    result = [show.copy() for show in shows]
    n = len(result)
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1

        for j in range(n - 1 - i):
            a = result[j]
            b = result[j + 1]

            if mode == "gio":
                key_a = (a[2], a[0].lower())
                key_b = (b[2], b[0].lower())
                need_swap = key_a > key_b

            elif mode == "ghe":
                key_a = (-a[3], a[0].lower())
                key_b = (-b[3], b[0].lower())
                need_swap = key_a > key_b

            else:
                raise ValueError("Chế độ sắp xếp không hợp lệ")

            if need_swap:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    try:
        qty = int(qty_text)
        if not 1 <= qty <= 10:
            raise ValueError
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
