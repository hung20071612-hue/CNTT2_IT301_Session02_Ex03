from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    nhap_k = input("Số người: ").strip()
    if not nhap_k.isdigit() or int(nhap_k) <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    ds_top = top_fast(players, int(nhap_k))
    for i in range(len(ds_top)):
        print(f"{i + 1}. {ds_top[i][0]} - {ds_top[i][1]} điểm")


def match_menu(players):
    ten = input("Tên người chơi: ")
    diem_tran = input("Điểm trận (+/-): ")
    try:
        p = apply_match(players, ten, diem_tran)
        hang = rank_fast(players, p[0])
        print(f"{p[0]} có {p[1]} điểm, hạng {hang}/{len(players)}.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def benchmark_menu():
    print("n | bản cũ (ms) | bản mới (ms)")
    cu_truoc = None
    moi_truoc = None
    for n, ms_cu, ms_moi in benchmark(SIZES):
        r_cu = f" (x{ms_cu / cu_truoc:.1f})" if cu_truoc is not None else ""
        r_moi = f" (x{ms_moi / moi_truoc:.1f})" if moi_truoc is not None else ""
        print(f"{n} | {ms_cu:.1f}{r_cu} | {ms_moi:.2f}{r_moi}")
        cu_truoc = ms_cu
        moi_truoc = ms_moi


def main():
    players = make_players()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            top_menu(players)
        elif chon == "2":
            match_menu(players)
        elif chon == "3":
            nhap_ten = input("Tên người chơi: ")
            p = find_player(players, nhap_ten)
            if p is None:
                print(f"Không có người chơi {nhap_ten.strip()}")
            else:
                hang = rank_fast(players, p[0])
                print(f"Hạng của {p[0]}: {hang}/{len(players)} ({p[1]} điểm).")
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()