# Câu trắc nghiệm bổ sung từ hệ thống DB-Lab

Bạn chép thêm từ hệ thống db của trường (gửi 08/12/2026) qua một chat Gemini; bản chép gốc ở
`TaiLieuGoc/Gemini_GiaiDe_TracNghiem_2026-12-08.md`. Không rõ thuộc bài thi nào: đề trộn ER, RA, FD, dạng chuẩn.

Có 10 câu: **5 câu đã có** trong ngân hàng / đáp án hệ thống (ghi chỗ trùng), **5 câu mới** (đánh dấu 🆕).
Đáp án do Claude giải lại từng câu (không dựa vào lời Gemini); câu đã có đáp án hệ thống thì đã đối chiếu, đều khớp.

| # | Chủ đề | Trùng với |
|---|---|---|
| 1 | Khóa ứng viên, UNIQUE | `DapAnChinhThuc/Test3_FD.md` câu 2 (cũng có trong Test2_RA câu 13) |
| 2 🆕 | Bao đóng | |
| 3 🆕 | FD suy ra được | |
| 4 | RA: gộp hai phép chọn | `DapAnChinhThuc/Test2_RA.md` câu 73 |
| 5 | FD suy ra được | `NganHang_Test3_FD.md` câu 41 |
| 6 | Ánh xạ ER (thuộc tính đa trị, liên kết 3 ngôi) | `DapAnChinhThuc/Test1_EER.md`, đáp án MARKET_PHONE |
| 7 | Ánh xạ ER 1:1 | `NganHang_Test1_EER.md` câu 6; `DapAnChinhThuc/Test1_EER.md` câu 36 |
| 8 🆕 | Dạng chuẩn | |
| 9 🆕 | Bao đóng | |
| 10 🆕 | Khóa ứng viên | |

---

**1.** Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính Email chứa các giá trị không trùng
lặp. Phát biểu nào sau đây đúng?
A. Email có thể UNIQUE nhưng không thể làm PK · B. Email có thể là khóa ứng viên và cần ràng buộc UNIQUE ·
C. Email UNIQUE thì không cần SID nữa · D. UNIQUE và PRIMARY KEY giống hệt nhau
**Đáp án: B** (khớp đáp án hệ thống). Email không trùng nên là khóa ứng viên; nếu chọn SID làm PK thì Email cần UNIQUE.
A sai: khóa ứng viên nào cũng chọn làm PK được. D sai: mỗi bảng một PK, PK không nhận NULL.

**2.** 🆕 F = {A→B, B→C, D→E, CE→F}. Tính (AD)⁺.
A. {A,D} · B. {A,B,C,D} · C. {A,B,C,D,E,F} · D. {A,B,D,E}
**Đáp án: C.** A→B, B→C, D→E; có C và E nên CE→F.

**3.** 🆕 F = {A→B, B→D, D→E}. Kết luận nào đúng?
A. A→E · B. E→A · C. D→B · D. AB→D
**Đáp án: A**, nhưng **D cũng suy ra được**: (AB)⁺ = ABDE chứa D (từ B→D, luật tăng trưởng). Câu có hai phương án đúng;
nhiều khả năng đề muốn A (bắc cầu A→B→D→E). Chưa có đáp án hệ thống để kiểm. B sai: E⁺ = E; C sai: D⁺ = DE.

**4.** Với quan hệ E, mệnh đề tương đương nào đúng? σ_{age>30}(σ_{dept='IT'}(E)) = ?
A. π_{age,dept}(E) · B. σ_{age>30}(E) × σ_{dept='IT'}(E) · C. σ_{age>30}(E) ∪ σ_{dept='IT'}(E) · D. σ_{age>30 ∧ dept='IT'}(E)
**Đáp án: D** (khớp đáp án hệ thống). Hai phép chọn lồng nhau gộp thành một phép chọn với ∧. C là ∨, không phải ∧.

**5.** Cho R(A,B,C,D,E), F = {A→BC, B→D, CD→E}. Phụ thuộc hàm không tầm thường nào suy ra được?
A. A→E · B. D→E · C. B→E · D. E→A
**Đáp án: A** (khớp đáp án hệ thống). A⁺ = ABCDE. D⁺ = D, B⁺ = BD, E⁺ = E.

**6.** Cho lược đồ ER (hình; MARKET có thuộc tính đa trị phức hợp Phone(PhoneType, PhoneNumber); liên kết 3 ngôi SUPPLY(Price)
giữa FARMER, CROP, MARKET), ánh xạ nào phù hợp?
A. MARKET(MarketID PK, Name, Phones TEXT); FARMER(FarmerID PK); CROP(CropID PK); SUPPLY(FarmerID, CropID, MarketID, Price, PK(FarmerID))
B. MARKET(MarketID PK, Name); PHONE(PhoneType PK, PhoneNumber, MarketID FK); CROP(CropID PK, Name); SUPPLY(FarmerID FK, CropID FK, MarketID FK, Price, PK(MarketID,CropID))
C. MARKET(MarketID PK, Name); MARKET_PHONE(MarketID FK, PhoneType, PhoneNumber, PK(PhoneNumber)); FARMER(FarmerID PK, Name); CROP(CropID PK, Name); CROP(CropID PK, Name); SUPPLY(FarmerID, CropID, MarketID, Price)
D. MARKET(MarketID PK, Name); MARKET_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber)); FARMER(FarmerID PK, Name); CROP(CropID PK, Name); SUPPLY(FarmerID FK→FARMER, CropID FK→CROP, MarketID FK→MARKET, Price, PK(FarmerID, CropID, MarketID))
**Đáp án: D** (khớp đáp án hệ thống). Đa trị tách bảng riêng, PK gồm khóa chủ + giá trị; liên kết 3 ngôi lấy đủ 3 khóa làm PK.
A lưu đa trị thành TEXT; B, C thiếu FK hoặc PK sai, C còn lặp bảng CROP.

**7.** Cho ERD (Person —has— Passport, không ghi bản số). Quan hệ nào thể hiện ERD trên?
A. PERSON(PassID UNIQUE/FK→PASSPORT) · B. PERSON và PASSPORT không ràng buộc · C. PASSPORT(PID UNIQUE/FK→PERSON) · D. PERSON_PASS(PID,PassID)
**Đáp án: C** (khớp đáp án hệ thống; 9/36 lượt làm chọn A). 1:1, FK `UNIQUE` đặt ở bên hộ chiếu (bên phụ thuộc).

**8.** 🆕 R(A,B,C), F = {AB→C, C→A}. Dạng chuẩn cao nhất của R là?
A. 1NF · B. 2NF nhưng không 3NF · C. 3NF nhưng không BCNF · D. BCNF
**Đáp án: C.** Khóa: AB và BC (B không ở vế phải nên có trong mọi khóa; (BC)⁺ = ABC). Cả ba thuộc tính đều là thuộc tính khóa,
nên đạt 3NF. C→A có C không phải siêu khóa, nên vi phạm BCNF. Đây là ví dụ kinh điển "3NF nhưng không BCNF" (file 10, slide 46–47).

**9.** 🆕 F = {A→B, C→D}. Tính (AC)⁺.
A. {A,C} · B. {A,C,D} · C. {A,B,C,D} · D. {B,C}
**Đáp án: C.**

**10.** 🆕 Cho R(A,B,C,D), F = {A↔B, C→D} (tức A→B và B→A). Khóa ứng viên là?
A. {AC, BC} · B. {AB} · C. {C} · D. {A}
**Đáp án: A.** C không ở vế phải nên có trong mọi khóa; C⁺ = CD thiếu A, B. (AC)⁺ = (BC)⁺ = ABCD, và A, B thay thế được
cho nhau nên có hai khóa AC và BC. Cùng dạng với `DapAnChinhThuc/Test3_FD.md` câu 38.
