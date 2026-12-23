"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""
import re

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]

# Mã vé: chữ VJ (không phân biệt hoa thường) và đúng 4 chữ số.
TICKET_PATTERN = re.compile(r"VJ\d{4}")
# Ghế: 1 đến 2 chữ số hàng, rồi 1 chữ A-F (không phân biệt hoa thường).
SEAT_PATTERN = re.compile(r"(\d{1,2})([A-Fa-f])")


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat_text = str(text).strip()
    match = SEAT_PATTERN.fullmatch(seat_text)
    if match is None:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(match.group(1))
    letter = match.group(2).upper()
    # Hàng phải nằm trong khoảng 1 đến 40.
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    group_text = str(name).strip().lower()
    # So sánh không phân biệt hoa thường với từng nhóm chuẩn.
    for rank, group_name in enumerate(GROUPS):
        if group_text == group_name.lower():
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    # Chuẩn hóa và kiểm tra mã vé.
    ticket_text = str(ticket).strip().upper()
    if TICKET_PATTERN.fullmatch(ticket_text) is None:
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    # Kiểm tra nhóm (lỗi nhóm in đúng thông báo của đề).
    rank = group_rank(group)
    # Kiểm tra ghế và tạo dạng chuẩn, ví dụ "25D".
    row, letter = parse_seat(seat)
    seat_text = f"{row}{letter}"
    # Kiểm tra trùng mã vé đã check-in.
    for passenger in passengers:
        if passenger[0].upper() == ticket_text:
            raise ValueError(f"Hành khách đã check-in: {ticket_text}")
    # Kiểm tra trùng ghế (so theo giá trị đã chuẩn hóa).
    for passenger in passengers:
        if parse_seat(passenger[2]) == (row, letter):
            raise ValueError(f"Ghế {seat_text} đã có người")
    # Lưu hành khách với dữ liệu chuẩn.
    passengers.append([ticket_text, GROUPS[rank], seat_text])
    return ticket_text


def boarding_key(passenger):
    """Khóa so sánh ba tiêu chí: nhóm tăng dần, hàng giảm dần, chữ ghế tăng dần."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    # Hàng đổi dấu để hàng lớn (cuối máy bay) lên trước.
    return rank, -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Chép danh sách để không đụng vào danh sách check-in gốc.
    ordered = [passenger[:] for passenger in passengers]
    # Insertion sort: chèn từng phần tử vào đúng vị trí trong đoạn đã xếp.
    for i in range(1, len(ordered)):
        current = ordered[i]
        current_key = boarding_key(current)
        j = i - 1
        # Dời các khách đứng trước mà phải lên sau khách current sang phải.
        while j >= 0 and boarding_key(ordered[j]) > current_key:
            ordered[j + 1] = ordered[j]
            j -= 1
        ordered[j + 1] = current
    return ordered


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    so_khach = len(passengers)
    text = str(k_text).strip()
    # k phải là số nguyên từ 1 đến số khách đang chờ.
    if not text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {so_khach}")
    k = int(text)
    if k < 1 or k > so_khach:
        raise ValueError(f"Số khách phải từ 1 đến {so_khach}")
    # Lấy k khách đầu theo thứ tự lên máy bay.
    invited = boarding_order(passengers)[:k]
    invited_tickets = [passenger[0] for passenger in invited]
    # Xóa đúng những khách được mời khỏi danh sách chờ (sửa tại chỗ).
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in invited_tickets]
    return invited_tickets
