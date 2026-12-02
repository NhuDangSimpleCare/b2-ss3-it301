"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for idx, (code, val) in enumerate(vouchers, start=1):
            print(f"{idx}. {code} | {val}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        k_text = input("Số voucher muốn xem: ").strip()
        try:
            k = int(k_text)
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if k <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        recent = list(reversed(vouchers[-k:]))
        for idx, (code, val) in enumerate(recent, start=1):
            print(f"{idx}. {code} | {val}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
    else:
        summary_text = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
        print(f"Mã trùng: {summary_text}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    prev_v1 = None
    prev_v2 = None
    for n, ms_v1, ms_v2 in rows:
        if prev_v1 is None:
            col_v1 = f"{ms_v1:.1f}"
            col_v2 = f"{ms_v2:.1f}"
        else:
            col_v1 = f"{ms_v1:.1f} (x{ms_v1 / prev_v1:.1f})"
            col_v2 = f"{ms_v2:.1f} (x{ms_v2 / prev_v2:.1f})"
        print(f"{n} | {col_v1} | {col_v2}")
        prev_v1, prev_v2 = ms_v1, ms_v2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code_text, value_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã phát {voucher[0]} trị giá {voucher[1]}k. Lô có {len(vouchers)} voucher.")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
