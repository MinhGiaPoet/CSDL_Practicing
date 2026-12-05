# Đáp án chính thức: Test 3 "FD - ATTT" (16/10/2026)

Trích từ file kết quả thi xuất trên DB-Lab (gửi qua Google Classroom; tên file ghi ngày 16/10/2026), 36 bài làm, mỗi bài 96 câu, gồm **66 nội dung câu khác nhau**.
File gốc có họ tên, mã sinh viên, IP của cả lớp nên **không đưa lên repo**; ở đây chỉ giữ mã câu, nội dung, đáp án đúng
và số liệu gộp của cả lớp.

- **Đáp án đúng** lấy từ cột "Đáp án đúng" của hệ thống (đã kiểm: cột Đúng/Sai khớp 100% với phép so chuỗi).
- **Phương án sai** chỉ gồm những phương án có người chọn, nên danh sách phương án có thể thiếu.
- Thứ tự câu bị xáo cho từng người, nên không biết số câu (Câu 1, Câu 2…) trong đề; câu được xếp theo mã câu.
- Điểm cả lớp: trung bình 9.40, trung vị 9.58 (thang 10).

## 10 câu lớp làm sai nhiều nhất

| # | Mã câu | Tỉ lệ đúng | Đầu câu |
|---|---|---|---|
| 49 | `INT1313_DO_000015` | 19/35 (54%) | Cho R(A,B,C,D), F = {A→B, AB→C, C→D}. Phủ tối thiểu (canonical cover) tương đương với F là… |
| 66 | `INT1313_DY_000022` | 20/36 (56%) | Cho R(A,B,C,D,E), F = {AB→C, C→D, D→A}. Khóa ứng viên (khoá dự bị) của R là: |
| 47 | `INT1313_DO_000013` | 43/72 (60%) | Cho R(A,B,C,D,E), F = {AB→C, A→C, C→D, D→E}. Phụ thuộc hàm nào dư thừa? |
| 35 | `INT1313_DM_000015` | 28/36 (78%) | Cho R(A,B,C,D,E), F = {AC→D, A→D, D→E}. Thuộc tính nào thừa ở vế trái của AC→D? |
| 2 | `INT1313_DE_000005` | 29/36 (81%) | Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính E… |
| 48 | `INT1313_DO_000014` | 29/36 (81%) | Cho R(A,B,C,D,E), F = {ABD→C, AB→C, C→E}. Thuộc tính nào thừa ở vế trái của ABD→C? |
| 1 | `INT1313_DE_000003` | 31/36 (86%) | Chọn phát biểu đúng về khóa ngoại (FK): Nếu bảng CHILD chứa FK trỏ đến bảng PARENT, điều n… |
| 10 | `INT1313_DE_000013` | 32/36 (89%) | R(A,B,C,D,E), F={A→B, B→C, C→D, AD→E}. FD nào suy ra được? |
| 38 | `INT1313_DN_000021` | 32/36 (89%) | Cho R(A,B,C,D,E), F = {A→B, B→A, C→D, D→E}. Khóa ứng viên (khoá dự bị) của R là: |
| 11 | `INT1313_DE_000014` | 33/36 (92%) | R(A,B,C,D,E), F={AB→D, D→E, C→A}. FD nào suy ra được? |

## Toàn bộ câu hỏi

**1.** `INT1313_DE_000003` · đúng 31/36 (86%)

Chọn phát biểu đúng về khóa ngoại (FK): Nếu bảng CHILD chứa FK trỏ đến bảng PARENT, điều nào sau đây đúng?

- ✅ FK phải tham chiếu cột (hoặc tập cột) là PK hoặc UNIQUE của PARENT.
- ❌ FK luôn là PK của CHILD. (3 lượt chọn)
- ❌ FK không thể NULL trong mọi trường hợp. (2 lượt chọn)

**2.** `INT1313_DE_000005` · đúng 29/36 (81%)

Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính Email chứa các giá trị không trùng lặp. Phát biểu nào sau đây đúng?

- ✅ Email có thể là khóa ứng viên và cần ràng buộc UNIQUE.
- ❌ Email có thể UNIQUE nhưng không thể làm PK. (7 lượt chọn)

**3.** `INT1313_DE_000006` · đúng 36/36 (100%)

R(A,B,C,D,E), F={AB→C, C→A, A→D, D→E}. Bao đóng C+ là:

- ✅ {A, C, D, E}

**4.** `INT1313_DE_000007` · đúng 34/36 (94%)

R(A,B,C,D,E,F), F={F→A, A→B, B→C, CD→E}. Bao đóng F+ là:

- ✅ {A, B, C, F}
- ❌ {A, B, C, D, E, F} (1 lượt chọn)
- ❌ {A, C, F} (1 lượt chọn)

**5.** `INT1313_DE_000008` · đúng 35/36 (97%)

R(A,B,C,D,E,F), F={AB→C, C→D, D→E, E→A, C→F}. Bao đóng (AB)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D, E} (1 lượt chọn)

**6.** `INT1313_DE_000009` · đúng 36/36 (100%)

R(A,B,C,D,E), F={A→C, C→E, BE→D}. Bao đóng A+ là:

- ✅ {A, C, E}

**7.** `INT1313_DE_000010` · đúng 36/36 (100%)

R(A,B,C,D,E,F), F={AC→D, D→E, E→B, B→F}. Bao đóng (AC)+ là:

- ✅ {A, B, C, D, E, F}

**8.** `INT1313_DE_000011` · đúng 35/36 (97%)

R(A,B,C,D,E,F), F={A→B, B→D, CD→E, E→F}. Bao đóng (AC)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D} (1 lượt chọn)

**9.** `INT1313_DE_000012` · đúng 35/36 (97%)

R(A,B,C,D,E), F={A→BC, B→D, CD→E}. FD không tầm thường suy ra được?

- ✅ A→E
- ❌ E→A (1 lượt chọn)

**10.** `INT1313_DE_000013` · đúng 32/36 (89%)

R(A,B,C,D,E), F={A→B, B→C, C→D, AD→E}. FD nào suy ra được?

- ✅ A→E
- ❌ D→E (4 lượt chọn)

**11.** `INT1313_DE_000014` · đúng 33/36 (92%)

R(A,B,C,D,E), F={AB→D, D→E, C→A}. FD nào suy ra được?

- ✅ BC→E
- ❌ B→E (2 lượt chọn)
- ❌ AC→D (1 lượt chọn)

**12.** `INT1313_DE_000015` · đúng 35/36 (97%)

R(A,B,C,D,E,F), F={A→BC, C→D, E→F}. FD nào suy ra được?

- ✅ A→D
- ❌ A→F (1 lượt chọn)

**13.** `INT1313_DE_000021` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {CD→E, E→A, A→B}. Khóa ứng viên ( khoá dự bị) của R là:

- ✅ CD
- ❌ CE (1 lượt chọn)

**14.** `INT1313_DH_000006`, `INT1313_DN_000006` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E,F), F = {A→BC, C→D, BD→E, E→F}. Bao đóng A+ là:

- ✅ {A, B, C, D, E, F}

**15.** `INT1313_DH_000007`, `INT1313_DN_000007` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E,F), F = {AD→B, B→C, C→E, E→F}. Bao đóng (AD)+ là:

- ✅ {A, B, C, D, E, F}

**16.** `INT1313_DH_000008`, `INT1313_DN_000008` · lặp 2 lần trong đề · đúng 69/71 (97%)

Cho R(A,B,C,D,E,F), F = {B→D, D→E, AE→F, C→A}. Bao đóng (BC)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D, E} (1 lượt chọn)
- ❌ {B, C, D, E, F} (1 lượt chọn)

**17.** `INT1313_DH_000009`, `INT1313_DN_000009` · lặp 2 lần trong đề · đúng 69/72 (96%)

Cho R(A,B,C,D,E,F), F = {A→B, B→C, CD→E, E→F}. Bao đóng (AD)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D} (1 lượt chọn)
- ❌ {A, B, C, D, E} (1 lượt chọn)
- ❌ {A, C, D, E, F} (1 lượt chọn)

**18.** `INT1313_DH_000010`, `INT1313_DN_000010`, `INT1313_DS_000014` · lặp 3 lần trong đề · đúng 104/108 (96%)

Cho R(A,B,C,D,E), F = {A→C, C→E, BE→D}. Bao đóng A+ là:

- ✅ {A, C, E}
- ❌ {A, B, C, D, E} (3 lượt chọn)
- ❌ {A, C} (1 lượt chọn)

**19.** `INT1313_DH_000011`, `INT1313_DN_000011`, `INT1313_DS_000015` · lặp 3 lần trong đề · đúng 101/108 (94%)

Cho R(A,B,C,D,E), F = {A→B, B→C, C→D, AD→E}. Phụ thuộc hàm nào suy ra được?

- ✅ A→E
- ❌ D→E (5 lượt chọn)
- ❌ C→E (2 lượt chọn)

**20.** `INT1313_DH_000012`, `INT1313_DN_000012` · lặp 2 lần trong đề · đúng 68/72 (94%)

Cho R(A,B,C,D,E), F = {AB→C, C→A, A→D, D→E}. Phụ thuộc hàm nào suy ra được?

- ✅ C→E
- ❌ B→E (4 lượt chọn)

**21.** `INT1313_DH_000013`, `INT1313_DN_000013` · lặp 2 lần trong đề · đúng 69/72 (96%)

Cho R(A,B,C,D,E,F), F = {A→BC, B→D, DE→F}. Phụ thuộc hàm nào suy ra được?

- ✅ AE→F
- ❌ A→F (3 lượt chọn)

**22.** `INT1313_DH_000014`, `INT1313_DY_000014` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E), F = {A→B, B→C, A→C, AC→D}. Phụ thuộc hàm nào dư thừa?

- ✅ A→C

**23.** `INT1313_DH_000015` · đúng 34/36 (94%)

Cho R(A,B,C,D,E). F1 = {A→B, A→C, C→D, D→E} và F2 = {A→BC, C→D, D→E}. Khẳng định đúng là:

- ✅ F1 ≡ F2
- ❌ F1 ⇒ F2 nhưng F2 ⇏ F1 (1 lượt chọn)
- ❌ F2 ⇒ F1 nhưng F1 ⇏ F2 (1 lượt chọn)

**24.** `INT1313_DH_000021` · đúng 35/36 (97%)

Cho R(A,B,C,D), F = {AB→C, C→D}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AB
- ❌ ABC (1 lượt chọn)

**25.** `INT1313_DH_000022` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {AB→D, D→E, C→A}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ BC
- ❌ AC (1 lượt chọn)

**26.** `INT1313_DM_000006` · đúng 34/36 (94%)

Cho R(A,B,C,D,E), F = {AB→C, C→D, D→E, E→B}. Bao đóng (AB)+ là:

- ✅ {A, B, C, D, E}
- ❌ {A, B, D, E} (2 lượt chọn)

**27.** `INT1313_DM_000007` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {C→A, A→D, D→A, BE→C}. Bao đóng C+ là:

- ✅ {A, C, D}

**28.** `INT1313_DM_000008` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {AB→C, C→D, D→B, A→E}. Bao đóng (AB)+ là:

- ✅ {A, B, C, D, E}

**29.** `INT1313_DM_000009` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {A→B, B→A, C→D, AD→E}. Bao đóng (AC)+ là:

- ✅ {A, B, C, D, E}

**30.** `INT1313_DM_000010`, `INT1313_DN_000014` · lặp 2 lần trong đề · đúng 71/72 (99%)

Cho R(A,B,C,D,E,F), F = {AB→C, C→D, D→E, E→A, C→F}. Bao đóng (AB)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D, E} (1 lượt chọn)

**31.** `INT1313_DM_000011`, `INT1313_DN_000015` · lặp 2 lần trong đề · đúng 69/72 (96%)

Cho R(A,B,C,D,E), F = {A→BC, B→D, CD→E}. Phụ thuộc hàm không tầm thường nào suy ra được?

- ✅ A→E
- ❌ E→A (3 lượt chọn)

**32.** `INT1313_DM_000012` · đúng 33/36 (92%)

Cho R(A,B,C,D,E), F = {A→B, B→C, CD→E}. Phụ thuộc hàm nào suy ra được?

- ✅ AD→E
- ❌ A→E (3 lượt chọn)

**33.** `INT1313_DM_000013` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {A→B, BC→D, D→E}. Phụ thuộc hàm nào suy ra được?

- ✅ AC→E
- ❌ A→E (1 lượt chọn)

**34.** `INT1313_DM_000014`, `INT1313_DY_000013` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E), F = {A→B, B→C, A→C, C→D, D→E}. Phụ thuộc hàm nào dư thừa?

- ✅ A→C

**35.** `INT1313_DM_000015` · đúng 28/36 (78%)

Cho R(A,B,C,D,E), F = {AC→D, A→D, D→E}. Thuộc tính nào thừa ở vế trái của AC→D?

- ✅ C
- ❌ A (4 lượt chọn)
- ❌ Không có thuộc tính thừa (3 lượt chọn)
- ❌ E (1 lượt chọn)

**36.** `INT1313_DM_000021` · đúng 34/36 (94%)

Cho R(A,B,C,D,E), F = {A→BC, C→D, D→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ A
- ❌ AD (1 lượt chọn)
- ❌ AC (1 lượt chọn)

**37.** `INT1313_DM_000022` · đúng 34/36 (94%)

Cho R(A,B,C,D,F), F = {A→BC, B→D, D→F}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ A
- ❌ AD (2 lượt chọn)

**38.** `INT1313_DN_000021` · đúng 32/36 (89%)

Cho R(A,B,C,D,E), F = {A→B, B→A, C→D, D→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AC
- ❌ CE (2 lượt chọn)
- ❌ A (2 lượt chọn)

**39.** `INT1313_DN_000022` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {AB→C, C→D, AD→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AB

**40.** `INT1313_DO_000006`, `INT1313_DY_000006` · lặp 2 lần trong đề · đúng 71/72 (99%)

Cho R(A,B,C,D,E,F), F = {AB→C, C→A, A→D, D→E, E→F}. Bao đóng (BC)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D, E} (1 lượt chọn)

**41.** `INT1313_DO_000007`, `INT1313_DY_000007` · lặp 2 lần trong đề · đúng 66/72 (92%)

Cho R(A,B,C,D,E), F = {A→BC, C→A, B→D}. Bao đóng C+ là:

- ✅ {A, B, C, D}
- ❌ {A, B, C, D, E} (3 lượt chọn)
- ❌ {A, C} (3 lượt chọn)

**42.** `INT1313_DO_000008`, `INT1313_DY_000008` · lặp 2 lần trong đề · đúng 68/71 (96%)

Cho R(A,B,C,D,E,F), F = {AB→D, D→E, E→B, C→F}. Bao đóng (AC)+ là:

- ✅ {A, C, F}
- ❌ {A, B, C, D, F} (2 lượt chọn)
- ❌ {A, C, D, E, F} (1 lượt chọn)

**43.** `INT1313_DO_000009`, `INT1313_DY_000009` · lặp 2 lần trong đề · đúng 66/72 (92%)

Cho R(A,B,C,D,E,F), F = {F→A, A→B, B→C, CD→E}. Bao đóng F+ là:

- ✅ {A, B, C, F}
- ❌ {A, B, C, D, E, F} (5 lượt chọn)
- ❌ {A, C, F} (1 lượt chọn)

**44.** `INT1313_DO_000010`, `INT1313_DY_000010` · lặp 2 lần trong đề · đúng 70/72 (97%)

Cho R(A,B,C,D,E,F), F = {A→B, B→D, CD→E, E→F}. Bao đóng (AC)+ là:

- ✅ {A, B, C, D, E, F}
- ❌ {A, B, C, D} (2 lượt chọn)

**45.** `INT1313_DO_000011`, `INT1313_DY_000011` · lặp 2 lần trong đề · đúng 67/72 (93%)

Cho R(A,B,C,D,E,F), F = {A→BC, C→D, E→F}. Phụ thuộc hàm nào suy ra được?

- ✅ A→D
- ❌ A→F (5 lượt chọn)

**46.** `INT1313_DO_000012`, `INT1313_DY_000012` · lặp 2 lần trong đề · đúng 70/72 (97%)

Cho R(A,B,C,D,E), F = {AB→C, C→D, D→E}. Phụ thuộc hàm nào suy ra được?

- ✅ AB→E
- ❌ A→E (1 lượt chọn)
- ❌ E→A (1 lượt chọn)

**47.** `INT1313_DO_000013`, `INT1313_DY_000015` · lặp 2 lần trong đề · đúng 43/72 (60%)

Cho R(A,B,C,D,E), F = {AB→C, A→C, C→D, D→E}. Phụ thuộc hàm nào dư thừa?

- ✅ AB→C
- ❌ A→C (29 lượt chọn)

**48.** `INT1313_DO_000014` · đúng 29/36 (81%)

Cho R(A,B,C,D,E), F = {ABD→C, AB→C, C→E}. Thuộc tính nào thừa ở vế trái của ABD→C?

- ✅ D
- ❌ Không có thuộc tính thừa (5 lượt chọn)
- ❌ A (2 lượt chọn)

**49.** `INT1313_DO_000015` · đúng 19/35 (54%)

Cho R(A,B,C,D), F = {A→B, AB→C, C→D}. Phủ tối thiểu (canonical cover) tương đương với F là:

- ✅ {A→BC, C→D}
- ❌ {A→B, A→C, C→D} (13 lượt chọn)
- ❌ {A→B, AB→C, C→D} (2 lượt chọn)
- ❌ {A→BC, A→D} (1 lượt chọn)

**50.** `INT1313_DO_000021` · đúng 35/36 (97%)

Cho R(A,B,C,D,E,F), F = {AB→C, AC→D, D→E, E→F}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AB
- ❌ ABC (1 lượt chọn)

**51.** `INT1313_DO_000022` · đúng 34/36 (94%)

Cho R(A,B,C,D,E,F), F = {A→B, B→C, CD→E, E→F}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AD
- ❌ ABD (1 lượt chọn)
- ❌ AC (1 lượt chọn)

**52.** `INT1313_DS_000006`, `INT1313_DT_000006` · lặp 2 lần trong đề · đúng 70/72 (97%)

Cho R(A,B,C,D,E), F = {A→B, B→C, AC→D, D→E}. Bao đóng A+ là:

- ✅ {A, B, C, D, E}
- ❌ {A, B, C, D} (1 lượt chọn)
- ❌ {A, B, C} (1 lượt chọn)

**53.** `INT1313_DS_000007`, `INT1313_DT_000007` · lặp 2 lần trong đề · đúng 69/71 (97%)

Cho R(A,B,C,D,E,F), F = {A→B, B→C, CD→E, E→F}. Bao đóng A+ là:

- ✅ {A, B, C}
- ❌ {A, B, C, D, E, F} (2 lượt chọn)

**54.** `INT1313_DS_000008`, `INT1313_DT_000008` · lặp 2 lần trong đề · đúng 69/72 (96%)

Cho R(A,B,C,D,E,F), F = {A→D, D→E, B→C, CE→F}. Bao đóng A+ là:

- ✅ {A, D, E}
- ❌ {A, B, C, D, E, F} (2 lượt chọn)
- ❌ {A, D, E, F} (1 lượt chọn)

**55.** `INT1313_DS_000009`, `INT1313_DT_000009` · lặp 2 lần trong đề · đúng 67/72 (93%)

Cho R(A,B,C,D,E), F = {AB→C, C→A, A→D, D→E}. Bao đóng C+ là:

- ✅ {A, C, D, E}
- ❌ {A, B, C, D, E} (3 lượt chọn)
- ❌ {A, C} (1 lượt chọn)
- ❌ {C, D, E} (1 lượt chọn)

**56.** `INT1313_DS_000010`, `INT1313_DT_000010` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E,F), F = {AC→D, D→E, E→B, B→F}. Bao đóng (AC)+ là:

- ✅ {A, B, C, D, E, F}

**57.** `INT1313_DS_000011`, `INT1313_DT_000011` · lặp 2 lần trong đề · đúng 66/72 (92%)

Cho R(A,B,C,D,E), F = {AB→D, D→E, C→A}. Phụ thuộc hàm nào suy ra được?

- ✅ BC→E
- ❌ C→E (3 lượt chọn)
- ❌ B→E (2 lượt chọn)
- ❌ AC→D (1 lượt chọn)

**58.** `INT1313_DS_000012`, `INT1313_DT_000012` · lặp 2 lần trong đề · đúng 66/72 (92%)

Cho R(A,B,C,D,E), F = {A→B, B→A, AC→D, D→E}. Phụ thuộc hàm nào suy ra được?

- ✅ BC→E
- ❌ A→E (5 lượt chọn)
- ❌ C→E (1 lượt chọn)

**59.** `INT1313_DS_000013`, `INT1313_DT_000013` · lặp 2 lần trong đề · đúng 72/72 (100%)

Cho R(A,B,C,D,E), F = {A→BC, A→B, B→D, D→E}. Phụ thuộc hàm nào dư thừa?

- ✅ A→B

**60.** `INT1313_DS_000021` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {BC→A, A→B, D→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ BCD

**61.** `INT1313_DS_000022` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {A→B, B→C, C→D, D→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ A
- ❌ B (1 lượt chọn)

**62.** `INT1313_DT_000014` · đúng 36/36 (100%)

Cho R(A,B,C,D,E,F), F = {AB→D, D→E, E→F, AB→E}. Phụ thuộc hàm nào dư thừa?

- ✅ AB→E

**63.** `INT1313_DT_000021` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {B→C, C→D, DE→A}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ BE
- ❌ CE (1 lượt chọn)

**64.** `INT1313_DT_000022` · đúng 35/36 (97%)

Cho R(A,B,C,D,E), F = {A→C, C→A, BD→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ ABD
- ❌ BD (1 lượt chọn)

**65.** `INT1313_DY_000021` · đúng 36/36 (100%)

Cho R(A,B,C,D,E), F = {A→B, BC→D, D→E}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ AC

**66.** `INT1313_DY_000022` · đúng 20/36 (56%)

Cho R(A,B,C,D,E), F = {AB→C, C→D, D→A}. Khóa ứng viên (khoá dự bị) của R là:

- ✅ ABE
- ❌ AB (14 lượt chọn)
- ❌ AE (2 lượt chọn)
