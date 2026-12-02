import random
import timeit

n = 200000
rng = random.Random(42)

ds_ngau_nhien = [rng.randint(0, 1000000) for _ in range(n)]
ds_da_xep = list(range(n))
ds_xep_nguoc = list(range(n, 0, -1))
ds_dao_1_phan_tram = list(range(n))

for _ in range(1000):
    i = rng.randrange(n)
    j = rng.randrange(n)
    ds_dao_1_phan_tram[i], ds_dao_1_phan_tram[j] = ds_dao_1_phan_tram[j], ds_dao_1_phan_tram[i]

cac_truong_hop = [
    ("Ngẫu nhiên", ds_ngau_nhien),
    ("Đã xếp", ds_da_xep),
    ("Xếp ngược", ds_xep_nguoc),
    ("Đã xếp, đảo 1%", ds_dao_1_phan_tram),
]

for ten, du_lieu in cac_truong_hop:
    ms = timeit.timeit(lambda: sorted(du_lieu), number=5) / 5 * 1000
    print(f"{ten}: {ms:.2f} ms")

nguoi_choi = [["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350], ["Zed99", 1980]]
ket_qua = sorted(nguoi_choi, key=lambda p: p[1], reverse=True)
print("Minh họa tính ổn định:", ket_qua)