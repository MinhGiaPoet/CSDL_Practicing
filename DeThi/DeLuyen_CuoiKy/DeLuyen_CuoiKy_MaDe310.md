# Đề luyện cuối kỳ CSDL — Mã đề 310

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 310).

Số câu theo giai đoạn (CT1): A 4 · B 4 · C 5 · D 5 · E 4 · F 4 · G 5 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Cho các bảng:

**PhongBan**

| MaPB | TenPB |
|---|---|
| P1 | Kỹ thuật |
| P2 | Kinh doanh |
| P3 | Nhân sự |
| P4 | Pháp chế |

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Câu nào liệt kê HoTen và TenPB của **mọi** nhân viên, kể cả nhân viên chưa thuộc phòng nào?

A. `SELECT N.HoTen, P.TenPB FROM NhanVien N LEFT JOIN PhongBan P ON N.MaPB = P.MaPB`  
B. `SELECT N.HoTen, P.TenPB FROM NhanVien N JOIN PhongBan P ON N.MaPB = P.MaPB`  
C. `SELECT N.HoTen, P.TenPB FROM NhanVien N RIGHT JOIN PhongBan P ON N.MaPB = P.MaPB`  
D. `SELECT N.HoTen, P.TenPB FROM PhongBan P LEFT JOIN NhanVien N ON N.MaPB = P.MaPB`  

**Câu 2.** Phát biểu nào về biến bộ (bí danh bảng) là **đúng**?

A. Bắt buộc dùng khi so sánh các bộ trong cùng một quan hệ; Oracle không chấp nhận từ khóa AS cho bí danh bảng  
B. Chỉ dùng được với bảng có khóa chính  
C. Làm thay đổi tên bảng trong CSDL  
D. Không dùng được trong mệnh đề WHERE  

**Câu 3.** ERD: CATEGORY(CatID, Name) — CATEGORIZED (1:N, thuộc tính AddedOn) — PRODUCT(ProdID, Name). Mỗi sản phẩm thuộc đúng một danh mục. Ánh xạ đúng là:

A. CATEGORY(CatID PK, Name); PRODUCT(ProdID PK, Name); CATEGORIZED(CatID FK, ProdID FK, AddedOn, PK(CatID, ProdID))  
B. CATEGORY(CatID PK, Name, ProdID FK→PRODUCT, AddedOn); PRODUCT(ProdID PK, Name)  
C. CATEGORY(CatID PK, Name, AddedOn); PRODUCT(ProdID PK, Name, CatID FK→CATEGORY NOT NULL)  
D. CATEGORY(CatID PK, Name); PRODUCT(ProdID PK, Name, CatID FK→CATEGORY NOT NULL, AddedOn)  

**Câu 4.** Với điểm trung bình (GPA) của sinh viên, cách làm nào phù hợp với gợi ý trong slide?

A. Không bao giờ lưu, kể cả sau khi tốt nghiệp  
B. Trong kỳ học thì tính khi cần; hết kỳ thì chốt và lưu lại để in bằng, báo cáo  
C. Lưu ở mức ngoài để mỗi khung nhìn có một bản riêng  
D. Luôn lưu sẵn và cập nhật thủ công mỗi khi có điểm mới  

**Câu 5.** Câu `SELECT MaNV FROM NhanVien WHERE MaNV NOT IN (SELECT MaQL FROM NhanVien)` trả về rỗng vì cột MaQL có NULL. Cách sửa nào **đúng**?

A. Đổi NOT IN thành IN  
B. Thêm DISTINCT vào truy vấn con  
C. Đổi NOT IN thành <> ALL  
D. Dùng NOT EXISTS với điều kiện tương quan, hoặc thêm WHERE MaQL IS NOT NULL vào truy vấn con  

**Câu 6.** MySQL, Oracle, Microsoft SQL Server, PostgreSQL là các ví dụ của:

A. Hệ quản trị CSDL quan hệ  
B. Cơ sở dữ liệu  
C. Mô hình dữ liệu  
D. Hệ quản trị CSDL NoSQL  

**Câu 7.** Mục tiêu chính của kiến trúc 3 mức là:

A. Giảm dung lượng lưu trữ nhờ chia dữ liệu thành ba phần  
B. Bảo đảm bốn tính chất ACID của giao dịch  
C. Tăng tốc truy vấn nhờ có ba lớp chỉ mục  
D. Tách cách người dùng nhìn dữ liệu khỏi cách dữ liệu được lưu, để thay đổi ở mức dưới không ảnh hưởng mức trên (độc lập dữ liệu)  

**Câu 8.** Lược đồ ER là công cụ trung tâm trong giai đoạn nào của quá trình thiết kế CSDL?

A. Thiết kế mức khái niệm  
B. Thiết kế mức vật lý (chọn chỉ mục, phân vùng)  
C. Cài đặt và tinh chỉnh hiệu năng  
D. Viết truy vấn cho ứng dụng  

**Câu 9.** Chọn chính sách khóa ngoại phù hợp nghiệp vụ: (1) DongHoaDon → HoaDon; (2) NhanVien → PhongBan.

A. (1) ON DELETE SET NULL; (2) ON DELETE CASCADE  
B. (1) ON DELETE CASCADE; (2) ON DELETE SET NULL  
C. Cả hai ON DELETE CASCADE  
D. Cả hai ON DELETE SET NULL  

**Câu 10.** Theo slide, tập năm phép toán cơ sở của đại số quan hệ (mọi phép khác dẫn xuất được từ chúng) là:

A. σ, π, ×, ∩, ÷  
B. ∪, ∩, −, ×, ÷  
C. σ, π, ⋈, ∩, ÷  
D. σ, π, ×, ∪, −  

**Câu 11.** STUDENT(SID, Name, Major, GPA); CLUB(ClubID, ClubName); MEMBER(SID, ClubID).
Lấy ClubID của các câu lạc bộ **không có** thành viên nào có GPA < 2.0 (câu lạc bộ chưa có thành viên cũng tính).

A. `π_{ClubID}(MEMBER ⋈ σ_{GPA≥2.0}(STUDENT))`  
B. `π_{ClubID}(MEMBER) − π_{ClubID}(MEMBER ⋈ σ_{GPA<2.0}(STUDENT))`  
C. `π_{ClubID}(CLUB) − π_{ClubID}(σ_{GPA<2.0}(STUDENT))`  
D. `π_{ClubID}(CLUB) − π_{ClubID}(MEMBER ⋈ σ_{GPA<2.0}(STUDENT))`  

**Câu 12.** Cho các bảng:

**PhongBan**

| MaPB | TenPB |
|---|---|
| P1 | Kỹ thuật |
| P2 | Kinh doanh |
| P3 | Nhân sự |
| P4 | Pháp chế |

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Trong kết quả của truy vấn sau, giá trị ở hàng của phòng P4 là:
```sql
SELECT P.MaPB, COUNT(N.MaNV)
FROM PhongBan P LEFT JOIN NhanVien N ON P.MaPB = N.MaPB
GROUP BY P.MaPB
```

A. NULL  
B. 0  
C. Không có hàng của P4  
D. 1  

**Câu 13.** Thứ tự **viết** đúng các mệnh đề trong một câu SELECT là:

A. FROM, WHERE, SELECT, GROUP BY, HAVING, ORDER BY  
B. SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY  
C. SELECT, WHERE, FROM, GROUP BY, ORDER BY, HAVING  
D. SELECT, FROM, GROUP BY, HAVING, WHERE, ORDER BY  

**Câu 14.** Nếu siêu dữ liệu của CSDL bị hỏng trong khi dữ liệu vật lý vẫn còn nguyên, điều gì xảy ra?

A. Không ảnh hưởng gì vì dữ liệu vẫn còn nguyên  
B. Chỉ mất các dữ liệu dẫn xuất  
C. DBMS không còn biết cấu trúc (lược đồ, kiểu, vị trí trường) để đọc và diễn giải dữ liệu, nên dữ liệu gần như không dùng được  
D. Chỉ mất các chỉ mục, truy vấn vẫn đúng nhưng chậm hơn  

**Câu 15.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → C, A → C, C → D}. Phụ thuộc hàm nào dư thừa trong F (bỏ đi vẫn suy ra được từ các phụ thuộc còn lại)?

A. B → C  
B. C → D  
C. A → B  
D. A → C  

**Câu 16.** Lệnh `SET TRANSACTION ISOLATION LEVEL …` phải đặt ở đâu?

A. PostgreSQL: bên trong khối giao dịch (sau BEGIN); SQL Server: trước BEGIN TRANSACTION, có hiệu lực cho cả phiên  
B. PostgreSQL: trước BEGIN; SQL Server: sau BEGIN TRANSACTION  
C. Chỉ đặt được trong tệp cấu hình máy chủ  
D. Ở mọi hệ đều phải đặt sau COMMIT  

**Câu 17.** LOAN(loan-number, amount) định danh thực thể yếu PAYMENT(payment-number, payment-date, payment-amount). Ánh xạ PAYMENT đúng là:

A. LOAN(loan-number PK, amount, payment-number, payment-date, payment-amount)  
B. PAYMENT(loan-number FK→LOAN, payment-number, payment-date, payment-amount, PK(loan-number, payment-number))  
C. PAYMENT(payment-number PK, payment-date, payment-amount)  
D. PAYMENT(payment-number PK, loan-number FK→LOAN, payment-date, payment-amount)  

**Câu 18.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, C → D, D → A}. R có bao nhiêu khóa ứng viên?

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 19.** Nguyên nhân chung của các bất thường trong bảng Phim(title, year, length, genre, studioName, starName), khóa {title, year, starName}, là:

A. Bảng không có khóa chính  
B. {title, year} đã xác định length, genre, studioName nhưng không phải siêu khóa, nên một sự kiện bị lưu ở nhiều dòng  
C. Thuộc tính starName có giá trị trùng nhau  
D. Bảng có quá nhiều cột  

**Câu 20.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → C}. Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?

A. R1(A, B), R2(A, C, D)  
B. R1(A, B), R2(B, C), R3(C, D)  
C. R1(A, B), R2(B, C), R3(A, D)  
D. R1(A, B, C), R2(A, D)  

**Câu 21.** Trong bảng SinhVien, cột NamSinh của sinh viên SV4 có giá trị NULL. Phát biểu nào **đúng**?

A. NULL biểu thị sự vắng mặt của giá trị (chưa biết, không áp dụng hoặc bị che giấu); nó không phải số 0 hay chuỗi rỗng  
B. NULL là một giá trị thuộc miền của NamSinh, so sánh NamSinh = NULL cho TRUE  
C. Sinh viên SV4 chắc chắn sinh năm 0  
D. NULL ở đây chính là số 0  

**Câu 22.** Lệnh nào chèn đúng một bộ vào bảng Publishers(pub_id, pub_name, city) theo dạng 1 (không liệt kê cột)?

A. `INSERT INTO Publishers DATA ('0010', 'Pragmatics', 'Chicago')`  
B. `INSERT INTO Publishers VALUES ('0010', 'Pragmatics', 'Chicago')`  
C. `INSERT Publishers SET ('0010', 'Pragmatics', 'Chicago')`  
D. `INSERT INTO Publishers TUPLES ('0010', 'Pragmatics', 'Chicago')`  

**Câu 23.** Sắp xếp ba hiện tượng theo mức nghiêm trọng **giảm dần** theo slide:

A. Đọc bẩn → đọc không lặp lại → hàng ảo  
B. Hàng ảo → đọc không lặp lại → đọc bẩn  
C. Đọc không lặp lại → đọc bẩn → hàng ảo  
D. Đọc bẩn → hàng ảo → đọc không lặp lại  

**Câu 24.** Mỗi EMPLOYEE có thể có nhiều Skill, một Skill có thể thuộc nhiều Employee; Skill chỉ là tên kỹ năng, không có thuộc tính khác. Thiết kế nào hợp lý nhất, tránh dư thừa?

A. SKILL(Skill PK); EMP(EID PK, Name, Skill FK→SKILL)  
B. EMP(EID PK, Name, Skills) với Skills = 'SQL,Java,Python'  
C. EMP(EID PK, Name); EMP_SKILL(EID FK→EMP, Skill, PK(EID, Skill))  
D. EMP(EID PK, Name, Skill1, Skill2, Skill3)  

**Câu 25.** Muốn tìm môn có **nhiều** sinh viên đăng ký nhất, vì sao `SELECT MaMH FROM DangKy GROUP BY MaMH ORDER BY COUNT(*) DESC LIMIT 1` có thể cho kết quả sai?

A. Nếu nhiều môn cùng đạt số lượt lớn nhất thì LIMIT 1 chỉ giữ một môn và bỏ sót các môn đồng hạng  
B. Vì GROUP BY không dùng được với ORDER BY  
C. Vì không được dùng COUNT(*) trong ORDER BY  
D. Vì LIMIT phải đứng trước ORDER BY  

**Câu 26.** "Một số NGƯỜI trong trường không phải SINH VIÊN cũng không phải GIẢNG VIÊN." Ràng buộc nào được mô tả?

A. Toàn bộ (total), ký pháp đường đôi  
B. Một phần (partial), ký pháp đường nối đơn  
C. Không giao nhau, ghi chữ disjoint  
D. Giao nhau, ghi chữ overlapping  

**Câu 27.** Thực thể KHÁCH HÀNG của ngân hàng có thuộc tính loans-held: số khoản vay của khách hàng, tính bằng cách đếm các khoản vay liên quan. Đây là thuộc tính:

A. Khóa  
B. Phức hợp  
C. Đa trị  
D. Dẫn xuất  

**Câu 28.** Hai câu sau có cho cùng kết quả không?
```sql
-- (1)
SELECT * FROM NhanVien N, PhongBan P WHERE N.MaPB = P.MaPB;
-- (2)
SELECT * FROM NhanVien N INNER JOIN PhongBan P ON N.MaPB = P.MaPB;
```

A. Không; (2) giữ thêm các nhân viên không có phòng  
B. Không; (1) là tích Đề-các nên nhiều hàng hơn  
C. Có; (2) là cú pháp tường minh SQL-92, tách điều kiện nối khỏi điều kiện lọc  
D. Có, nhưng (1) chỉ chạy được trên Oracle  

**Câu 29.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, C → D}. Phân rã nào sau đây là phân rã không mất mát (kết nối không mất mát)?

A. R1(A, B), R2(C, D), R3(A, E)  
B. R1(A, B), R2(B, C), R3(D, E)  
C. R1(A, B), R2(B, C, D), R3(A, E)  
D. R1(B, C), R2(C, D), R3(A, E)  

**Câu 30.** STUDENT(SID, Name, Major, GPA).
Lấy (SID, Name) của sinh viên ngành 'IS' có GPA từ 2.0 đến 3.0 (tính cả hai đầu).

A. `π_{SID, Name}(σ_{Major='IS' ∨ (GPA≥2.0 ∧ GPA≤3.0)}(STUDENT))`  
B. `π_{SID, Name}(σ_{Major='IS' ∧ GPA>2.0 ∧ GPA<3.0}(STUDENT))`  
C. `σ_{Major='IS' ∧ GPA≥2.0 ∧ GPA≤3.0}(π_{SID, Name}(STUDENT))`  
D. `π_{SID, Name}(σ_{Major='IS' ∧ GPA≥2.0 ∧ GPA≤3.0}(STUDENT))`  

**Câu 31.** STUDENT(SID, Name, Major, GPA).
Lấy các cặp (SID1, SID2) của **hai sinh viên khác nhau cùng ngành**, mỗi cặp chỉ xuất hiện một lần.

A. `π_{S1.SID, S2.SID}(ρ_{S1}(STUDENT) ⋈_{S1.Major=S2.Major} ρ_{S2}(STUDENT))`  
B. `π_{S1.SID, S2.SID}(ρ_{S1}(STUDENT) ⋈_{S1.Major=S2.Major ∧ S1.SID<S2.SID} ρ_{S2}(STUDENT))`  
C. `π_{SID}(STUDENT ⋈ STUDENT)`  
D. `π_{S1.SID, S2.SID}(ρ_{S1}(STUDENT) ⋈_{S1.Major=S2.Major ∧ S1.SID≠S2.SID} ρ_{S2}(STUDENT))`  

**Câu 32.** NhanVien(EID, EName, DeptID, DName). Dữ liệu mẫu có 4 nhân viên tên đều khác nhau. Theo ngữ nghĩa, phụ thuộc hàm nào **không** nên kết luận?

A. EID → DeptID  
B. DeptID → DName  
C. EName → EID  
D. EID → EName  

**Câu 33.** Cho lược đồ quan hệ Phim(TenPhim, Nam, HangPhim, GiamDoc, DiaChiGD) với tập phụ thuộc hàm F = {TenPhim, Nam → HangPhim; HangPhim → GiamDoc; GiamDoc → DiaChiGD}. Dạng chuẩn cao nhất mà Phim đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 34.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Truy vấn sau trả về bao nhiêu hàng (không có nhân viên tên 'Zoe')?
```sql
SELECT HoTen FROM NhanVien WHERE Luong > (SELECT Luong FROM NhanVien WHERE HoTen = 'Zoe')
```

A. 0  
B. 1  
C. 5  
D. 6  

**Câu 35.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {A → B, B → C, CD → E, E → G}. Bao đóng {A, D}⁺ là:

A. {A, B, C, D, E, G}  
B. {A, B, C, D}  
C. {A, B, D}  
D. {A, B, C, D, E}  

**Câu 36.** Phát biểu nào về mô hình quan hệ là **đúng**?

A. Là mô hình ở mức khái niệm, cùng mức với mô hình ER  
B. Miền giá trị chính là kiểu dữ liệu của cột, không có gì khác  
C. Do IBM xây dựng cho hệ IMS năm 1960  
D. Do E. F. Codd đề xuất năm 1970, dựa trên lý thuyết tập hợp và logic vị từ; miền giá trị gồm cả khuôn dạng và tập giá trị hợp lệ, không chỉ là kiểu dữ liệu  

**Câu 37.** Biểu thức nào **KHÔNG** tương đương với `σ_{A=1 ∧ B=2}(R)`?

A. `σ_{A=1}(R) ∩ σ_{B=2}(R)`  
B. `σ_{A=1}(σ_{B=2}(R))`  
C. `σ_{A=1}(R) ∪ σ_{B=2}(R)`  
D. `σ_{B=2}(σ_{A=1}(R))`  

**Câu 38.** ERD gồm: lớp cha NGƯỜI với hai lớp con SINH VIÊN và GIẢNG VIÊN (giao nhau, ánh xạ theo cách A ở slide 05 tr.45: một quan hệ cho lớp cha và một cho mỗi lớp con); MÔN HỌC; liên kết DẠY giữa GIẢNG VIÊN và MÔN HỌC tỉ lệ M:N; liên kết HỌC giữa SINH VIÊN và MÔN HỌC tỉ lệ M:N. Sau khi ánh xạ có bao nhiêu quan hệ?

A. 4  
B. 5  
C. 6  
D. 7  

**Câu 39.** "Một khách hàng có thể có nhiều đơn hàng (có khách chưa đặt đơn nào); mỗi đơn hàng thuộc về đúng một khách hàng." Phát biểu đúng là:

A. KHÁCH HÀNG (M) – ĐƠN HÀNG (N); không có ràng buộc tham gia  
B. KHÁCH HÀNG (N) – ĐƠN HÀNG (1); KHÁCH HÀNG tham gia toàn bộ  
C. KHÁCH HÀNG (1) – ĐƠN HÀNG (N); ĐƠN HÀNG tham gia toàn bộ  
D. KHÁCH HÀNG (1) – ĐƠN HÀNG (N); KHÁCH HÀNG tham gia toàn bộ  

**Câu 40.** Hệ quản trị hiện thực tính nguyên tử bằng cách nào?

A. Sao lưu CSDL mỗi ngày  
B. Khóa toàn bộ CSDL trong suốt giao dịch  
C. Kiểm tra ràng buộc CHECK sau mỗi câu lệnh  
D. Ghi ảnh cũ của dữ liệu vào nhật ký giao dịch trước khi sửa, để khôi phục khi cần hoàn tác  
