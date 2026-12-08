
"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID.
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian.
Không dùng dict, set.
"""
import timeit

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def add_turn(turns, text):
    """Kiểm tra mã và thêm lượt tham gia."""
    try:
        user_id = str(text).strip()

        if not user_id or not user_id.isdigit():
            raise ValueError

        user_id = int(user_id)

        if user_id < 0 or user_id > MAX_ID:
            raise ValueError

        turns.append(user_id)
        return user_id

    except (ValueError, TypeError):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")


def unique_v1(turns):
    """Loại bỏ mã trùng bằng cách dò danh sách kết quả."""
    result = []

    for user_id in turns:
        if user_id not in result:
            result.append(user_id)

    return result


def unique_v2(turns):
    """Loại bỏ mã trùng bằng list đánh dấu theo mã người dùng."""
    seen = bytearray(MAX_ID + 1)
    result = []

    for user_id in turns:
        if not seen[user_id]:
            seen[user_id] = 1
            result.append(user_id)

    return result


def count_turns(turns, user):
    """Đếm số lượt của một người dùng."""
    return turns.count(user)


def benchmark(sizes, number=1):
    """Đo thời gian thực thi hai giải pháp bằng timeit, đơn vị ms."""
    rows = []

    for n in sizes:
        turns = make_big_turns(n)

        time_v1 = timeit.timeit(
            lambda: unique_v1(turns),
            number=number
        ) * 1000

        time_v2 = timeit.timeit(
            lambda: unique_v2(turns),
            number=number
        ) * 1000

        # Tránh thời gian bằng 0 do độ phân giải đồng hồ.
        time_v1 = max(time_v1, 0.000001)
        time_v2 = max(time_v2, 0.000001)

        rows.append((n, time_v1, time_v2))

    return rows
