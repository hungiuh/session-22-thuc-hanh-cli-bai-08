"""Chương trình menu dòng lệnh tìm kỳ dòng tiền thấp nhất Techcombank. Chạy: python main.py"""
from dong_tien import make_flows, check_days, choose, scan_many, benchmark
from dong_tien import worst_period_v1, worst_period_v2


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - KỲ DÒNG TIỀN THẤP NHẤT =====")
    print("1. Xem dòng tiền từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm kỳ thấp nhất")
    print("4. Tìm cho nhiều độ dài kỳ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_period(k, start, total):
    """Có sẵn. In một kỳ: "Kỳ 3 ngày: ngày 6 đến 8, dòng tiền ròng -41 triệu"."""
    print("Kỳ %d ngày: ngày %d đến %d, dòng tiền ròng %+d triệu" % (k, start, start + k - 1, total))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    flows = make_flows()
    finder = worst_period_v2

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("Dòng tiền ròng (triệu đồng): " + ", ".join(
                ("%+d" % value) for value in flows
            ))
            print("Có %d ngày" % len(flows))
        elif choice == "2":
            try:
                finder = choose(input("Giải pháp: "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            print("Đang dùng giải pháp %d" % (1 if finder is worst_period_v1 else 2))
        elif choice == "3":
            try:
                k = check_days(input("Số ngày của kỳ: "), len(flows))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            start, total = finder(flows, k)
            show_period(k, start, total)
        elif choice == "4":
            try:
                results = scan_many(finder, flows, input("Các độ dài kỳ: "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            for k, start, total in results:
                show_period(k, start, total)
        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, time_v1, time_v2 in benchmark():
                print("n=%d | %.1f | %.1f" % (size, time_v1, time_v2))
        elif choice == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
