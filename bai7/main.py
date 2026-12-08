
"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def format_id(user_id):
    """Định dạng mã người dùng đủ 6 chữ số."""
    return str(user_id).zfill(6)


def read_id():
    """Nhập và kiểm tra mã người dùng."""
    return input("Mã người dùng: ")


def main():
    """Vòng lặp menu chính."""
    turns = make_turns()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            text = read_id()

            try:
                user_id = add_turn(turns, text)
                print(
                    f"Đã ghi lượt của {format_id(user_id)}. "
                    f"Tổng {len(turns)} lượt."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            solution = input("Chọn giải pháp: ").strip()

            if solution == "1":
                players = unique_v1(turns)
            elif solution == "2":
                players = unique_v2(turns)
            else:
                print("Lựa chọn không hợp lệ.")
                continue

            first_players = ", ".join(
                format_id(user_id) for user_id in players[:10]
            )

            print(f"{len(players)} người chơi: {first_players}")

        elif choice == "3":
            text = read_id()

            try:
                user_id = add_id_for_count(text)
                total = count_turns(turns, user_id)
                print(f"{format_id(user_id)} đã lắc {total} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

            rows = benchmark(SIZES)

            for n, time_v1, time_v2 in rows:
                print(
                    f"{n} | {time_v1:.1f} | {time_v2:.1f}"
                )

        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break

        else:
            if not choice.isdigit():
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )
            elif not 1 <= int(choice) <= 5:
                print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ.")


def add_id_for_count(text):
    """Kiểm tra mã nhập vào mà không thêm lượt mới."""
    from lac_xu import MAX_ID

    try:
        value = str(text).strip()

        if not value or not value.isdigit():
            raise ValueError

        user_id = int(value)

        if not 0 <= user_id <= MAX_ID:
            raise ValueError

        return user_id

    except (ValueError, TypeError):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")


if __name__ == "__main__":
    main()
