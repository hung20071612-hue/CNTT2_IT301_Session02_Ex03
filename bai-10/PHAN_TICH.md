# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | `k` (`int > 0`) | `<hạng>. <tên> - <điểm> điểm` | `Lỗi: Số người phải là số nguyên dương` |
| 2 | `name` (`str`), `delta_text` (`int` trong `-100..100`) | `<tên> có <điểm mới> điểm, hạng <h>/<n>.` | `Lỗi: Không có người chơi <tên>`<br>`Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` |
| 3 | `name` (`str`) | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | `Không có người chơi <tên>` |
| 4 | Không nhập | Bảng `n | bản cũ (ms) | bản mới (ms)` | Không có |
| Menu chính | `choice` (`str`) | `1`..`5` (`5`: `Đã khóa bảng xếp hạng. GG!`) | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

*Luồng chương trình:* Khởi tạo `players = make_players()` -> lặp in menu, nhận `choice` (`1-5`) -> gọi chức năng tương ứng, bắt `ValueError` khi nhập sai -> chọn `5` thì thoát.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Sao chép list; lặp `min(k, n)` lần tìm `max` và `pop` | $\approx 2kn - k^2$ ($n^2$ khi $k=n$) | $O(n \cdot k)$ (tệ nhất $O(n^2)$) |
| rank_slow | Gọi `top_slow(players, n)` rồi duyệt tìm tên | $n^2 + n$ | $O(n^2)$ |

*Lý do tra hạng 1 người tốn như dựng cả bảng:* Vì `rank_slow` gọi `top_slow(players, len(players))` phải sắp xếp toàn bộ $n$ người chỉ để đếm số người đứng trước.

## 3. Thiết kế bản mới; bằng điểm

- **`top_fast(players, k)`:** Sao chép `[p[:] for p in players]`, dùng `sorted(..., key=lambda p: p[1], reverse=True)[:k]`. Nhờ Timsort có tính **ổn định**, người bằng điểm giữ nguyên thứ tự đăng ký trước/sau.
- **`rank_fast(players, name)`:** Duyệt 1 lượt tìm vị trí `target_idx` và điểm `target_score`; duyệt 1 lượt nữa đếm người có điểm cao hơn hoặc bằng điểm nhưng `idx < target_idx` ($O(n)$, không sắp xếp).

## 4. Big-O và số đo

Phiên bản Python, máy đo: Python 3.10

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 30.15 | 0.335 |
| 1.000 | 119.29 | 0.534 |
| 2.000 | 469.24 | 1.248 |

*Big-O:* `top_fast` đạt $O(n \log n)$ (so với $O(n^2)$); `rank_fast` đạt $O(n)$ (so với $O(n^2)$).

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 71.91 |
| Đã xếp | 4.49 |
| Xếp ngược | 3.81 |
| Đã xếp, đảo 1% | 6.17 |

Tính ổn định và Timsort:
- **Tính ổn định:** Giữ nguyên thứ tự tương đối ban đầu của các phần tử bằng khóa, giúp `top_fast` tự động xếp người đăng ký trước đứng trên khi bằng điểm.
- **Tốc độ Timsort:** Tự nhận diện các đoạn con đã sắp xếp sẵn (*natural runs*). Dữ liệu đã xếp hoặc xếp ngược chỉ tạo 1 *run* nên chạy trong $O(n)$; dữ liệu đảo 1% có các *run* dài nên chèn bù rất nhanh.

Nguồn đã đọc:
1. Python Docs — *Sorting HOW TO*: https://docs.python.org/3/howto/sorting.html
2. Tim Peters — *CPython `listsort.txt`*: https://github.com/python/cpython/blob/main/Objects/listsort.txt