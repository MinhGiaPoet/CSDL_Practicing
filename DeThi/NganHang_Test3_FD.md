# Ngân hàng đề Test 3: "FD - ATTT" (16/10/2026, 96 câu)

Mã bài trên DB-Lab `a64d861a`, thi 10:00–11:00 ngày 16/10/2026, 96 câu.
Chép từ 18 ảnh chụp màn hình trong `AnhGoc/Test3_FD_2026-10-16.7z` (trước đây là thư mục `DeThi/test8/`), đối chiếu với
bản chép chữ trong file tổng hợp Gemini/DeepSeek (05/12/2026). Mới có **18/96 câu**. Ảnh trong kho nén đặt tên theo số câu
(`Cau01.webp`…); ba ảnh bị cắt mất số câu đặt là `Cau05-09a/b/c` vì được chụp giữa câu 4 và câu 10.

Đáp án do Claude tự giải, đã đối chiếu với đáp án hệ thống trong `DapAnChinhThuc/Test3_FD.md` (05/12/2026): khớp
16/17 câu, riêng câu 12 hệ thống chấm B; câu 41 điền đủ F nhờ file đó. File đó có đủ 66 nội dung câu của đề.
Dòng **Ảnh tích** ghi phương án đang được chọn trong ảnh chụp lúc làm bài, để bạn so lại.
Ký hiệu: `X+` là bao đóng của X; "suy ra được" nghĩa là thuộc F+.

## Nhận xét cách ra đề

- Toàn bộ là câu tính nhanh trên lược đồ trừu tượng R(A,B,C,D,E) hoặc R(A,B,C,D,E,F), F có 3–5 FD. Không có câu chữ dài.
- Một số câu lặp lại gần y nguyên, chỉ xếp phương án khác (câu 10 và câu 5–9 (c) cùng F = {A→BC, C→D, E→F}).
- Nhãn câu giống hai đề trước: "Câu hỏi N · Một đáp án", cuối trang ghi "N / 96".

| Dạng câu | Các câu đã thấy | Bẫy hay gặp ở đáp án nhiễu |
|---|---|---|
| Tính bao đóng X+ | 1, 2, 4, 5–9 (b), 71, 77 | Dừng sớm, quên áp dụng FD có vế trái nhiều thuộc tính (AC→D sau khi đã có C); thêm thuộc tính mà vế trái chưa đủ (BE→C khi chưa có B) |
| Khóa ứng viên | 3, 31 | Siêu khóa không tối thiểu (ABD, ABC); tập thiếu thuộc tính không xuất hiện ở vế phải |
| FD nào suy ra được | 5–9 (a), 5–9 (c), 10, 39, 41 | FD đảo chiều (D→A thay A→D); FD có vế trái thiếu thuộc tính cần để kích hoạt (C→E khi cần AD) |
| FD dư thừa | 20, 54 | Chọn FD đứng đầu một chuỗi (A→B) thay vì FD suy được từ chuỗi (A→C) |
| Thuộc tính thừa ở vế trái | 47 | Chọn nhầm thuộc tính cần thiết |
| Phủ tối thiểu | 12 | Hệ thống chấm dạng gộp vế phải (A→BC), không phải dạng tách từng thuộc tính như slide (xem câu 12) |
| So sánh hai tập F | 91 | A→BC và cặp A→B, A→C là như nhau (luật hợp, luật tách) |

Cách làm chung cho mọi dạng: tính bao đóng. Kiểm tra X→Y bằng cách xem Y ⊆ X+; khóa là tập có bao đóng bằng R và không bỏ được
thuộc tính nào; FD dư thừa là FD vẫn suy ra được khi bỏ nó khỏi F.

---

**1.** Cho R(A,B,C,D,E), F = {A→B, B→C, AC→D, D→E}. Bao đóng A+ là:
A. {A, B, C} · B. {A, B, C, E} · C. {A, B, C, D} · D. {A, B, C, D, E}
**Đáp án: D.** A→B, B→C; có cả A và C nên AC→D; D→E. Ảnh tích D ✓.

**2.** Cho R(A,B,C,D,E), F = {C→A, A→D, D→A, BE→C}. Bao đóng C+ là:
A. {C, D} · B. {A, C} · C. {A, B, C, D} · D. {A, C, D}
**Đáp án: D.** C→A, A→D. BE→C không dùng được vì chưa có B, E. Ảnh tích D ✓.

**3.** Cho R(A,B,C,D,E,F), F = {A→B, B→C, CD→E, E→F}. Khóa ứng viên (khoá dự bị) của R là:
A. BD · B. AC · C. ABD · D. AD
**Đáp án: D.** A và D không xuất hiện ở vế phải nên có mặt trong mọi khóa; (AD)+ = ABCDEF nên AD là khóa duy nhất.
ABD là siêu khóa nhưng không tối thiểu; BD và AC thiếu A hoặc D. Ảnh chưa tích.

**4.** Cho R(A,B,C,D,E), F = {AB→C, C→D, D→B, A→E}. Bao đóng (AB)+ là:
A. {A, B, C, D, E} · B. {A, B, C, D} · C. {A, B, D, E} · D. {A, B, C}
**Đáp án: A.** AB→C, C→D, A→E. Ảnh tích A ✓.

**5–9 (a).** *(số câu bị cắt)* Cho R(A,B,C,D,E), F = {A→B, B→C, CD→E}. Phụ thuộc hàm nào suy ra được?
A. AD→E · B. D→E · C. A→E · D. AB→E
**Đáp án: A.** (AD)+ = ABCDE. D+ = D; A+ = (AB)+ = ABC, thiếu D nên CD→E không dùng được. Ảnh chưa tích.

**5–9 (b).** *(số câu bị cắt)* Cho R(A,B,C,D,E,F), F = {A→BC, C→D, BD→E, E→F}. Bao đóng A+ là:
A. {A, B, C, D, E} · B. {A, B, C, D, F} · C. {A, B, C, D, E, F} · D. {A, B, C, D}
**Đáp án: C.** A→BC, C→D, có B và D nên BD→E, E→F. Ảnh tích C ✓.

**5–9 (c).** *(số câu bị cắt)* Cho R(A,B,C,D,E,F), F = {A→BC, C→D, E→F}. Phụ thuộc hàm nào suy ra được?
A. A→D · B. D→A · C. C→B · D. A→F
**Đáp án: A.** A+ = ABCD, không có E nên không tới được F. Ảnh tích D ✗ (F ∉ A+).

**10.** R(A,B,C,D,E,F), F = {A→BC, C→D, E→F}. FD nào suy ra được?
A. A→F · B. A→D · C. D→A · D. C→B
**Đáp án: B.** Giống câu 5–9 (c), chỉ đổi vị trí phương án. Ảnh tích B ✓.

**12.** Cho R(A,B,C,D), F = {A→B, AB→C, C→D}. Phủ tối thiểu (canonical cover) tương đương với F là:
A. {A→BC, A→D} · B. {A→BC, C→D} · C. {A→B, AB→C, C→D} · D. {A→B, A→C, C→D}
**Đáp án hệ thống: B.** (Trước đây ghi "D theo slide; B cũng tương đương F".) Trong AB→C, B thừa vì A+ = ABCD đã chứa C, nên thay bằng A→C.
Không FD nào dư thừa, được {A→B, A→C, C→D}: đúng phương án D, và đúng định nghĩa phủ tối thiểu ở slide 08 trang 39
(mỗi FD có vế phải một thuộc tính). Phương án B là cùng tập đó nhưng gộp hai FD cùng vế trái thành A→BC, đúng định nghĩa
"canonical cover" của sách Silberschatz, mà đề lại ghi chữ này trong ngoặc. A sai vì mất C→D (C+ = C); C còn thuộc tính thừa.
Hệ thống chấm **B**: với chữ "canonical cover", đề theo định nghĩa gộp các FD cùng vế trái. Gặp câu phủ tối thiểu có cả hai
dạng thì chọn dạng gộp nếu đề ghi "canonical cover". 13/35 lượt làm chọn D. Ảnh chưa tích.

**20.** Cho R(A,B,C,D,E), F = {A→B, B→C, A→C, C→D, D→E}. Phụ thuộc hàm nào dư thừa?
A. B→C · B. A→C · C. C→D · D. A→B
**Đáp án: B.** Bỏ A→C vẫn có A→B→C. Bỏ B→C thì B+ = B; bỏ A→B thì A+ = ACDE; bỏ C→D thì mất D. Ảnh tích B ✓.

**31.** Cho R(A,B,C,D,E,F), F = {AB→C, AC→D, D→E, E→F}. Khóa ứng viên (khoá dự bị) của R là:
A. ABC · B. AD · C. AB · D. AC
**Đáp án: C.** A, B không xuất hiện ở vế phải; (AB)+ = ABCDEF. ABC là siêu khóa không tối thiểu;
(AD)+ = ADEF và (AC)+ = ACDEF đều thiếu B. Ảnh tích C ✓.

**39.** Cho R(A,B,C,D,E), F = {A→B, B→C, C→D, AD→E}. Phụ thuộc hàm nào suy ra được?
A. C→E · B. D→E · C. B→E · D. A→E
**Đáp án: D.** A+ = ABCDE. C+ = CD, D+ = D, B+ = BCD: đều thiếu A nên không dùng được AD→E. Ảnh tích D ✓.

**41.** Cho R(A,B,C,D,E), F = {A→BC, B→D, CD→E}. Phụ thuộc hàm không tầm thường nào suy ra được?
A. A→E · B. D→E · C. E→A · D. B→E
**Đáp án: A.** A+ = ABC, B→D thêm D, CD→E thêm E, nên A→E. D+ = D, B+ = BD, E+ = E nên ba phương án kia sai.
(Ảnh bị vệt đèn che giữa F; F đầy đủ lấy từ đáp án hệ thống.) Ảnh tích A ✓.

**47.** Cho R(A,B,C,D,E), F = {ABD→C, AB→C, C→E}. Thuộc tính nào thừa ở vế trái của ABD→C?
A. D · B. Không có thuộc tính thừa · C. B · D. A
**Đáp án: A** (thuộc tính D). Bỏ D thì được AB→C, có sẵn trong F. Bỏ A: (BD)+ = BD, không ra C. Bỏ B: (AD)+ = AD.
Ảnh tích D (thuộc tính A) ✗.

**54.** Cho R(A,B,C,D,E), F = {AB→C, A→C, C→D, D→E}. Phụ thuộc hàm nào dư thừa?
A. AB→C · B. D→E · C. C→D · D. A→C
**Đáp án: A.** AB→C suy ra từ A→C (thêm B vào vế trái). Ngược lại bỏ A→C thì A+ = A, vì AB→C còn cần B. Ảnh chưa tích.

**71.** Cho R(A,B,C,D,E), F = {A→C, C→E, BE→D}. Bao đóng A+ là:
A. {A, E} · B. {A, C} · C. {A, B, C, D, E} · D. {A, C, E}
**Đáp án: D.** A→C, C→E; BE→D cần B. Ảnh tích D ✓.

**77.** R(A,B,C,D,E), F = {AB→C, C→A, A→D, D→E}. Bao đóng C+ là:
A. {A, C, D, E} · B. {A, C} · C. {A, B, C, D, E} · D. {C, D, E}
**Đáp án: A.** C→A, A→D, D→E; không có B nên AB→C không thêm gì. Ảnh tích A ✓.

**91.** Cho R(A,B,C,D,E). F1 = {A→B, A→C, C→D, D→E} và F2 = {A→BC, C→D, D→E}. Khẳng định đúng là:
A. F2 ⇒ F1 nhưng F1 ⇏ F2 · B. F1 ⇒ F2 nhưng F2 ⇏ F1 · C. Không tập nào suy ra tập nào · D. F1 ≡ F2
**Đáp án: D.** A→BC tương đương cặp A→B, A→C (luật hợp và luật tách); hai FD còn lại giống nhau. Ảnh tích A ✗.

---

## Bảng đáp án

| Câu | 1 | 2 | 3 | 4 | 5–9 (a) | 5–9 (b) | 5–9 (c) | 10 | 12 | 20 | 31 | 39 | 41 | 47 | 54 | 71 | 77 | 91 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đáp án | D | D | D | A | A | C | A | B | B | B | C | D | A | A | A | D | A | D |
| Ảnh tích | D | D | – | A | – | C | D ✗ | B | – | B | C | D | A | D ✗ | – | D | A | A ✗ |

Cả 18 câu đều khớp đáp án hệ thống. Trong 14 câu có tích, ảnh tích sai 3 câu: 5–9 (c), 47 và 91.
