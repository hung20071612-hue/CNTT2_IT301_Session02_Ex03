import timeit

SAMPLE_PLAYERS = [
    ["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350],
    ["MèoMun", 1520], ["Tí Nị", 2100], ["Zed99", 1980],
]


def make_players():
    return [p[:] for p in SAMPLE_PLAYERS]


def make_big_players(n):
    return [[f"P{k:06d}", 1000 + (k * 7919) % 1500] for k in range(n)]


def top_slow(players, k):
    pool = players[:]
    result = []
    while pool and len(result) < k:
        best = 0
        for i in range(1, len(pool)):
            if pool[i][1] > pool[best][1]:
                best = i
        result.append(pool.pop(best))
    return result


def rank_slow(players, name):
    ranked = top_slow(players, len(players))
    for i, p in enumerate(ranked):
        if p[0].lower() == name.strip().lower():
            return i + 1
    return None


def top_fast(players, k):
    if k <= 0 or len(players) == 0:
        return []
    ban_sao = [p[:] for p in players]
    ban_sao.sort(key=lambda p: p[1], reverse=True)
    return ban_sao[:k]


def rank_fast(players, name):
    ten_tim = name.strip().lower()
    vi_tri_tim = -1
    diem_tim = 0

    for i in range(len(players)):
        if players[i][0].lower() == ten_tim:
            vi_tri_tim = i
            diem_tim = players[i][1]
            break

    if vi_tri_tim == -1:
        return None

    hang = 1
    for i in range(len(players)):
        diem_hien_tai = players[i][1]
        if diem_hien_tai > diem_tim:
            hang += 1
        elif diem_hien_tai == diem_tim and i < vi_tri_tim:
            hang += 1
    return hang


def find_player(players, name):
    ten_tim = name.strip().lower()
    for p in players:
        if p[0].lower() == ten_tim:
            return p
    return None


def apply_match(players, name, delta_text):
    ten_sach = name.strip()
    nguoi_choi = find_player(players, ten_sach)
    if nguoi_choi is None:
        raise ValueError(f"Không có người chơi {ten_sach}")

    try:
        diem_tran = int(delta_text.strip())
    except ValueError:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    if diem_tran < -100 or diem_tran > 100:
        raise ValueError("Điểm trận phải là số nguyên từ -100 đến 100")

    diem_moi = nguoi_choi[1] + diem_tran
    if diem_moi < 0:
        diem_moi = 0
    nguoi_choi[1] = diem_moi
    return nguoi_choi


def benchmark(sizes, number=1):
    ket_qua = []
    for n in sizes:
        ps = make_big_players(n)
        ten_cuoi = ps[-1][0]
        ms_cu = timeit.timeit(lambda: rank_slow(ps, ten_cuoi), number=number) / number * 1000
        ms_moi = timeit.timeit(lambda: rank_fast(ps, ten_cuoi), number=number) / number * 1000
        ket_qua.append((n, ms_cu, ms_moi))
    return ket_qua