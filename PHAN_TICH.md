# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

### 1.1. Dữ liệu và chuẩn hóa

- Mỗi hành khách lưu trong danh sách chờ là `[mã vé, nhóm, ghế]`, ví dụ `["VJ1007", "Thường", "25D"]`.
- Mã vé: `VJ` + đúng 4 chữ số, không phân biệt hoa thường, lưu dạng viết hoa (`vj1007` → `VJ1007`).
- Nhóm: `Hỗ trợ đặc biệt` (hạng 0), `SkyBoss` (hạng 1), `Thường` (hạng 2); không phân biệt hoa thường, lưu dạng chuẩn.
- Ghế: hàng 1–40 + chữ A–F; không phân biệt hoa thường, lưu dạng chuẩn không khoảng trắng (`" 25d "` → `25D`).
- Hàm nghiệp vụ (`len_may_bay.py`) không gọi `input()`, `print()`; lỗi dữ liệu báo bằng `ValueError` với đúng câu thông báo của đề. `main.py` bắt `ValueError` và in `Lỗi: <thông báo>`.

### 1.2. Bảng Input / Output từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Lựa chọn `1` (chuỗi) | Mỗi khách một dòng `i. <mã> \| <nhóm> \| ghế <ghế>` theo thứ tự lên máy bay, đánh số từ 1 | Danh sách trống: `Không còn khách chờ`. Bẫy 5: chỉ làm trên bản chép, danh sách check-in không đổi |
| 2. Check-in hành khách | `Mã vé`, `Nhóm`, `Ghế` (3 chuỗi, nhập đủ cả 3 rồi mới kiểm tra) | `Đã check-in <mã viết hoa>`, thêm khách vào cuối danh sách chờ | Bẫy 2: `vj1007`, `thường`, `25d` hợp lệ, lưu `VJ1007`, `Thường`, `25D`. Bẫy 3: `Lỗi: Hành khách đã check-in: <mã>`; `Lỗi: Ghế <ghế chuẩn> đã có người`. Sai dạng: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`; `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`; `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F` |
| 3. Mời khách lên máy bay | `Số khách` k (chuỗi) | `Mời lên máy bay: <mã>, <mã>`; xóa k khách đầu (theo thứ tự lên máy bay) khỏi danh sách chờ | Bẫy 4: k = 0, k > n, k không phải số (chữ, rỗng, số âm) → `Lỗi: Số khách phải từ 1 đến <n>` (n = số khách đang chờ). k = n: mời hết, danh sách trống |
| 4. Thoát | Lựa chọn `4` | `Còn <n> khách chờ. Tạm biệt!` (n > 0) hoặc `Không còn khách chờ. Tạm biệt!` (n = 0), kết thúc chương trình | — |
| Menu | Lựa chọn (chuỗi) | Chức năng 1–4 | Ngoài `1`–`4` (kể cả rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu, chương trình không dừng |

Thứ tự kiểm tra trong `check_in`: mã vé → nhóm → ghế → trùng mã vé → trùng ghế. Mọi lỗi đều không thêm khách và quay lại menu.

### 1.3. Kiểm chứng với kịch bản mẫu

1. `1`: in 6 khách: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001.
2. `2` + `vj1007`/`thường`/`25d`: `Đã check-in VJ1007`.
3. `2` + `VJ1008`/`Thường`/`31f`: `Lỗi: Ghế 31F đã có người`.
4. `2` + `VJ1009`/`VIP`/`3A`: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`.
5. `3` + `3`: `Mời lên máy bay: VJ1004, VJ1002, VJ1006`; còn 4 khách.
6. `1`: in 4 khách: VJ1005, VJ1007, VJ1003, VJ1001.
7. `3` + `9`: `Lỗi: Số khách phải từ 1 đến 4`.
8. `6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.
9. `4`: `Còn 4 khách chờ. Tạm biệt!`.

## 2. Luồng chương trình

Mã giả cho `main()`:

```
passengers ← make_passengers()
LẶP VÔ HẠN:
    in menu (show_menu)
    choice ← nhập "Chọn chức năng (1-4): ", bỏ khoảng trắng
    NẾU choice = "1":
        ordered ← boarding_order(passengers)      # bản chép đã xếp
        NẾU ordered rỗng: in "Không còn khách chờ"
        NGƯỢC LẠI: in từng dòng "i. mã | nhóm | ghế ghế"
    NGƯỢC LẠI NẾU choice = "2":
        nhập ticket, group, seat (đủ 3 dòng)
        THỬ: saved ← check_in(passengers, ticket, group, seat)
             in "Đã check-in " + saved
        BẮT ValueError e: in "Lỗi: " + e
    NGƯỢC LẠI NẾU choice = "3":
        nhập k_text
        THỬ: invited ← board(passengers, k_text)
             in "Mời lên máy bay: " + nối(invited, ", ")
        BẮT ValueError e: in "Lỗi: " + e
    NGƯỢC LẠI NẾU choice = "4":
        NẾU passengers khác rỗng: in "Còn n khách chờ. Tạm biệt!"
        NGƯỢC LẠI: in "Không còn khách chờ. Tạm biệt!"
        KẾT THÚC
    NGƯỢC LẠI:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Các hàm nghiệp vụ:

- `parse_seat(text)`: bỏ khoảng trắng → khớp mẫu `(\d{1,2})([A-Fa-f])` → hàng 1..40 → trả `(hàng, chữ in hoa)`; sai → `ValueError`.
- `group_rank(name)`: bỏ khoảng trắng, viết thường → tìm trong 3 nhóm chuẩn → trả 0, 1, 2; sai → `ValueError`.
- `check_in(passengers, ticket, group, seat)`: chuẩn hóa và kiểm tra mã vé, nhóm, ghế → kiểm tra trùng mã vé → kiểm tra trùng ghế → thêm `[mã, nhóm chuẩn, ghế chuẩn]` vào cuối → trả mã viết hoa.
- `boarding_order(passengers)`: chép danh sách → Insertion sort theo `boarding_key` → trả list mới.
- `board(passengers, k_text)`: đọc k, kiểm tra `1 ≤ k ≤ len(passengers)` → lấy k khách đầu của `boarding_order(passengers)` → xóa các mã đó khỏi `passengers` (sửa tại chỗ bằng `passengers[:] = ...`) → trả list mã vé.

## 3. Khóa so sánh ba tiêu chí

Gộp ba tiêu chí thành một bộ ba (tuple) Python:

```
boarding_key(p) = (group_rank(p[1]), -parse_seat(p[2])[0], parse_seat(p[2])[1])
                 = (hạng nhóm,      -hàng,                 chữ ghế)
```

- Tiêu chí 1 — nhóm tăng dần: hạng 0 (Hỗ trợ đặc biệt) < 1 (SkyBoss) < 2 (Thường).
- Tiêu chí 2 — hàng **giảm dần**: hàng lớn lên trước. Tuple chỉ so sánh tăng dần, nên lấy **số đối** `-hàng`: hàng 31 thành -31, hàng 1 thành -1; vì -31 < -1 nên hàng 31 đứng trước hàng 1.
- Tiêu chí 3 — chữ ghế tăng dần: `"A" < "B" < ... < "F"` theo bảng mã, nên 31A trước 31F.

Tuple so sánh từng phần tử từ trái sang phải, phần trước khác nhau thì dừng, nên chỉ cần một phép `>` giữa hai bộ ba là đủ ba tiêu chí. Ví dụ: SkyBoss 2A → `(1, -2, "A")`; SkyBoss 1C → `(1, -1, "C")`; `(1, -2, "A") < (1, -1, "C")` nên VJ1002 lên trước VJ1006. Thường 31A → `(2, -31, "A")`; Thường 31F → `(2, -31, "F")`; cùng hạng, cùng hàng, `"A" < "F"` nên 31A lên trước 31F. Khóa được tính lại từ dữ liệu chuẩn nên không phụ thuộc kiểu viết hoa/thường.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật từng bước

```
ordered ← bản chép của passengers
VỚI i TỪ 1 ĐẾN len(ordered) - 1:
    current ← ordered[i]
    j ← i - 1
    TRONG KHI j ≥ 0 VÀ boarding_key(ordered[j]) > boarding_key(current):
        ordered[j + 1] ← ordered[j]      # dời khách này sang phải một ô
        j ← j - 1
    ordered[j + 1] ← current             # chèn current vào đúng chỗ
TRẢ ordered
```

- Sau mỗi vòng `i`, đoạn `ordered[0..i]` đã xếp đúng.
- Khách đứng trước mà khóa lớn hơn (phải lên sau) thì bị dời sang phải nhường chỗ.
- Danh sách gần như đã xếp nên vòng `TRONG KHI` chạy ít, gần như O(n).
- Không dùng `sort()`, `sorted()`; ổn định (hai khách bằng khóa giữ thứ tự cũ).

### 4.2. Lưu đồ

```plaintext
        ┌─────────────┐
        │ Bắt đầu     │
        └──────┬──────┘
               ▼
   ┌───────────────────────────┐
   │ ordered ← chép passengers │
   │ i ← 1                      │
   └────────────┬──────────────┘
                ▼
        ╱────────────────╲   Không   ┌────────────┐
       ⟨  i < len(ordered) ⟩──────────▶│ Trả ordered│
        ╲────────────────╱            └────────────┘
                │ Có
                ▼
   ┌───────────────────────────┐
   │ current ← ordered[i]       │
   │ j ← i - 1                  │
   └────────────┬──────────────┘
                ▼
        ╱──────────────────────────────╲   Không   ┌──────────────────────┐
       ⟨ j ≥ 0 và key[ordered[j]] >      ⟩─────────▶│ ordered[j+1] ← current│
        ╲ key[current]                   ╱          └──────────┬───────────┘
                │ Có                                            │
                ▼                                               │
   ┌───────────────────────────┐                               │
   │ ordered[j+1] ← ordered[j]  │                               │
   │ j ← j - 1                  │                               │
   └────────────┬──────────────┘                               │
                └──────────────▶ (quay lại điều kiện TRONG KHI) │
                                                               ▼
                                                    ┌────────────────────┐
                                                    │ i ← i + 1          │
                                                    └─────────┬──────────┘
                                                              │
                                                              └──▶ (quay lại i < len)
```

### 4.3. Chạy tay trên 6 khách mẫu

Khóa `(hạng, -hàng, chữ)`:

| Mã | Nhóm | Ghế | Khóa |
|---|---|---|---|
| VJ1001 | Thường | 12C | (2, -12, C) |
| VJ1002 | SkyBoss | 2A | (1, -2, A) |
| VJ1003 | Thường | 31F | (2, -31, F) |
| VJ1004 | Hỗ trợ đặc biệt | 18B | (0, -18, B) |
| VJ1005 | Thường | 31A | (2, -31, A) |
| VJ1006 | SkyBoss | 1C | (1, -1, C) |

Danh sách ban đầu: `[1001, 1002, 1003, 1004, 1005, 1006]` (viết tắt 4 số cuối).

**i = 1**, current = VJ1002 (1, -2, A), j = 0:
- (2, -12, C) > (1, -2, A)? Có → dời VJ1001 sang phải; j = -1.
- Chèn VJ1002 vào ô 0: `[1002, 1001, 1003, 1004, 1005, 1006]`.

**i = 2**, current = VJ1003 (2, -31, F), j = 1:
- (2, -12, C) > (2, -31, F)? Có (-12 > -31) → dời VJ1001 sang phải; j = 0.
- (1, -2, A) > (2, -31, F)? Không (1 < 2) → dừng.
- Chèn VJ1003 vào ô 1: `[1002, 1003, 1001, 1004, 1005, 1006]`.

**i = 3**, current = VJ1004 (0, -18, B), j = 2:
- (2, -12, C) > (0, -18, B)? Có → dời VJ1001; j = 1.
- (2, -31, F) > (0, -18, B)? Có → dời VJ1003; j = 0.
- (1, -2, A) > (0, -18, B)? Có → dời VJ1002; j = -1.
- Chèn VJ1004 vào ô 0: `[1004, 1002, 1003, 1001, 1005, 1006]`.

**i = 4**, current = VJ1005 (2, -31, A), j = 3:
- (2, -12, C) > (2, -31, A)? Có → dời VJ1001; j = 2.
- (2, -31, F) > (2, -31, A)? Có (F > A) → dời VJ1003; j = 1.
- (1, -2, A) > (2, -31, A)? Không → dừng.
- Chèn VJ1005 vào ô 2: `[1004, 1002, 1005, 1003, 1001, 1006]`.

**i = 5**, current = VJ1006 (1, -1, C), j = 4:
- (2, -12, C) > (1, -1, C)? Có → dời VJ1001; j = 3.
- (2, -31, F) > (1, -1, C)? Có → dời VJ1003; j = 2.
- (2, -31, A) > (1, -1, C)? Có → dời VJ1005; j = 1.
- (1, -2, A) > (1, -1, C)? Không (-2 < -1) → dừng.
- Chèn VJ1006 vào ô 2: `[1004, 1002, 1006, 1005, 1003, 1001]`.

Kết quả:

1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C

Đúng thứ tự mẫu của đề; danh sách check-in gốc không đổi.
