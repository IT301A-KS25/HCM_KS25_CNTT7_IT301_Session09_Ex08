"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart. Chạy: python main.py"""
from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_lanes(store):
    """Hiển thị danh sách khách ở hai quầy."""
    print(f"Quầy 1: {store.lanes[0].to_text()}")
    print(f"Quầy 2: {store.lanes[1].to_text()}")


def close_lane_two(store):
    """Cho người dùng chọn cách gộp quầy."""
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")

    choice = input("Chọn giải pháp (1-2): ").strip()

    match choice:
        case "1":
            moved = merge_v1(store.lanes[0], store.lanes[1])
            print(f"Đã chuyển {moved} khách sang quầy 1.")

        case "2":
            moved = merge_v2(store.lanes[0], store.lanes[1])
            print(f"Đã chuyển {moved} khách sang quầy 1.")

        case _:
            print("Lựa chọn không hợp lệ.")

def show_benchmark():
    """Đo và hiển thị thời gian của hai giải pháp."""
    rows = benchmark(SIZES)

    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    for n, ms_v1, ms_v2 in rows:
        print(f"{n} | {ms_v1:.2f} | {ms_v2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            match choice:
                case "1":
                    show_lanes(store)

                case "2":
                    lane_text = input("Quầy: ")
                    number = join(store, lane_text)
                    print(f"Khách số {number} vào quầy {lane_text.strip()}.")

                case "3":
                    close_lane_two(store)

                case "4":
                    lane_text = input("Quầy: ")
                    number = serve(store, lane_text)
                    print(f"Quầy {lane_text.strip()} phục vụ khách số {number}.")

                case "5":
                    show_benchmark()

                case "6":
                    print("Co.opmart cảm ơn quý khách!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
