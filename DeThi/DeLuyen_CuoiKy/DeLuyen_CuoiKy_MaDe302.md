# Đề luyện cuối kỳ CSDL — Mã đề 302

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 302).

Số câu theo giai đoạn (CT2): A 4 · B 5 · C 4 · D 4 · E 5 · F 5 · G 4 · H 5 · I 4. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade), CID tham chiếu COURSE.
Lấy CID của các môn khoa 'CS' **CHƯA** có sinh viên nào đăng ký.

A. `π_{CID}(σ_{Dept='CS'}(COURSE)) ∩ π_{CID}(ENROLL)`  
B. `π_{CID}(σ_{Dept='CS'}(COURSE ⋈ ENROLL)) − π_{CID}(ENROLL)`  
C. `π_{CID}(ENROLL) − π_{CID}(σ_{Dept='CS'}(COURSE))`  
D. `π_{CID}(σ_{Dept='CS'}(COURSE)) − π_{CID}(ENROLL)`  

**Câu 2.** STUDENT(SID, Name, Major, GPA); COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade), SID tham chiếu STUDENT, CID tham chiếu COURSE.
Lấy Title của các môn mà sinh viên ngành (Major) 'CS' đăng ký trong học kỳ '2025_Fall'.

A. `π_{Title}(STUDENT ⋈ σ_{Major='CS' ∧ Semester='2025_Fall'}(ENROLL) ⋈ COURSE)`  
B. `π_{Title}(σ_{Major='CS'}(STUDENT) ⋈ σ_{Semester='2025_Fall'}(ENROLL) ⋈ COURSE)`  
C. `π_{Title}(STUDENT ⋈ σ_{Semester='2025_Fall'}(ENROLL) ⋈ σ_{Dept='CS'}(COURSE))`  
D. `σ_{Semester='2025_Fall'}(π_{Title}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ COURSE))`  

**Câu 3.** Quy tắc suy diễn nào sau đây **KHÔNG** đúng?

A. Nếu X → Y thì XZ → YZ  
B. Nếu XY → Z thì X → Z  
C. Nếu X → Y và Y → Z thì X → Z  
D. Nếu X → YZ thì X → Y  

**Câu 4.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT MaNV FROM NhanVien WHERE MaPB <> 'P1'
```

A. 2  
B. 3  
C. 4  
D. 6  

**Câu 5.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Kết quả của truy vấn sau là:
```sql
SELECT N1.HoTen FROM NhanVien N1
WHERE N1.Luong > (SELECT AVG(N2.Luong) FROM NhanVien N2 WHERE N2.MaPB = N1.MaPB)
```

A. An  
B. An; Hà  
C. An; Dũng  
D. An; Dũng; Khoa  

**Câu 6.** Phát biểu nào **KHÔNG** phải là đặc tính của một quan hệ trong mô hình quan hệ?

A. Mỗi thuộc tính có tên riêng trong quan hệ và xác định trên một miền  
B. Thứ tự các bộ quyết định ý nghĩa của dữ liệu  
C. Không có hai bộ giống hệt nhau  
D. Mỗi ô chứa một giá trị nguyên tố  

**Câu 7.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, D → E}. Phân rã nào sau đây là phân rã không mất mát (kết nối không mất mát)?

A. R1(A, B, D), R2(C, E)  
B. R1(A, B), R2(B, C, D, E)  
C. R1(A, B, C), R2(C, D, E)  
D. R1(A, B, C), R2(A, D, E)  

**Câu 8.** ERD: CITIZEN(CID, Name) — HOLDS (1:1) — PASSPORT(PassportNo, IssueDate). Mỗi hộ chiếu thuộc đúng một công dân; một công dân có nhiều nhất một hộ chiếu, có thể chưa có. Ánh xạ đúng là:

A. CITIZEN(CID PK, Name); PASSPORT(PassportNo PK, IssueDate, CID FK→CITIZEN NOT NULL UNIQUE)  
B. CITIZEN(CID PK, Name, PassportNo FK→PASSPORT UNIQUE); PASSPORT(PassportNo PK, IssueDate)  
C. CITIZEN(CID PK, Name); PASSPORT(PassportNo PK, IssueDate); HOLDS(CID FK, PassportNo FK, PK(CID, PassportNo))  
D. CITIZEN(CID PK, Name); PASSPORT(PassportNo PK, IssueDate, CID FK→CITIZEN NOT NULL)  

**Câu 9.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT N.MaNV FROM NhanVien N
WHERE NOT EXISTS (SELECT * FROM NhanVien Q WHERE Q.MaQL = N.MaNV)
```

A. 0  
B. 2  
C. 4  
D. 6  

**Câu 10.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → A, C → D, D → E}. Tập tất cả các khóa ứng viên của R là:

A. {A, C}; {B, C}; {C, D}  
B. {A, C}; {B, C}  
C. {A, B, C}  
D. {A, C}  

**Câu 11.** Cho bảng ThamGia (khóa ngoại MaNV → NhanVien(MaNV) **ON DELETE CASCADE**):

**ThamGia**

| MaNV | MaDA | SoGio |
|---|---|---|
| NV01 | DA1 | 10 |
| NV01 | DA2 | 5 |
| NV02 | DA1 | 20 |
| NV03 | DA3 | NULL |
| NV04 | DA3 | 8 |
| NV06 | DA1 | 4 |

Sau lệnh `DELETE FROM NhanVien WHERE MaNV = 'NV01'`, bảng ThamGia còn bao nhiêu dòng?

A. 0  
B. 4  
C. 5  
D. 6  

**Câu 12.** "Một PERSON chỉ có thể là STUDENT hoặc INSTRUCTOR, không đồng thời cả hai." Đây là ràng buộc:

A. Giao nhau (overlapping)  
B. Toàn bộ (total)  
C. Do người dùng xác định (user-defined)  
D. Không giao nhau (disjoint)  

**Câu 13.** COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade).
Lấy SID của sinh viên đã đăng ký **TẤT CẢ** các môn của khoa 'CS'.

A. `π_{SID,CID}(ENROLL) ÷ π_{CID}(σ_{Dept='CS'}(COURSE))`  
B. `ENROLL ÷ π_{CID}(σ_{Dept='CS'}(COURSE))`  
C. `π_{CID}(σ_{Dept='CS'}(COURSE)) ÷ π_{SID,CID}(ENROLL)`  
D. `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE))`  

**Câu 14.** Liên kết depositor giữa CUSTOMER(customer-id, …) và ACCOUNT(account-number, …) có tỉ lệ M:N và thuộc tính riêng access-date. Khóa chính của tập liên kết depositor là:

A. account-number  
B. (customer-id, account-number, access-date)  
C. (customer-id, account-number)  
D. customer-id  

**Câu 15.** Phát biểu nào về tính bền vững (Durability) và ghi nhật ký trước (WAL) là **đúng**?

A. COMMIT phải chờ mọi trang dữ liệu bị sửa được ghi xuống đĩa  
B. Trước khi báo COMMIT thành công, chỉ cần ghi bản ghi nhật ký xuống đĩa; trang dữ liệu có thể ghi xuống muộn hơn  
C. WAL ghi dữ liệu trước, ghi nhật ký sau  
D. Bền vững nghĩa là dữ liệu không bao giờ bị sửa sau khi COMMIT  

**Câu 16.** Thành phần nào điều phối việc chuyển các trang dữ liệu giữa bộ nhớ chính và đĩa, dùng thuật toán thay thế trang như LRU, Clock?

A. Bộ quản lý vùng đệm (buffer manager)  
B. Bộ quản lý tệp (file manager)  
C. Bộ quản lý giao dịch  
D. Bộ tối ưu hóa truy vấn  

**Câu 17.** Cho bảng:

**DonHang**

| MaDH | MaKH | NgayDat | TongTien |
|---|---|---|---|
| D1 | K1 | 2026-10-02 | 500 |
| D2 | K1 | 2026-11-15 | 300 |
| D3 | K2 | 2026-11-20 | 700 |
| D4 | K3 | 2026-12-01 | NULL |
| D5 | K2 | 2026-12-03 | 200 |
| D6 | K3 | 2026-12-05 | 900 |
| D7 | K6 | 2026-12-08 | 1200 |

Câu nào lấy MaDH của các đơn có TongTien từ 300 đến 700 (tính cả hai đầu)?

A. `SELECT MaDH FROM DonHang WHERE TongTien BETWEEN 300 AND 700`  
B. `SELECT MaDH FROM DonHang WHERE TongTien > 300 AND TongTien < 700`  
C. `SELECT MaDH FROM DonHang WHERE TongTien IN (300, 700)`  
D. `SELECT MaDH FROM DonHang WHERE TongTien >= 300 OR TongTien <= 700`  

**Câu 18.** Trong mô hình ER, ràng buộc tham gia **toàn bộ** của tập thực thể X vào liên kết 1:N với Y có nghĩa là:

A. X là thực thể yếu, phụ thuộc vào Y  
B. Mọi thực thể của Y phải tham gia vào liên kết với X  
C. Mỗi thực thể của X tham gia đúng một lần vào liên kết  
D. Mọi thực thể của X phải tham gia ít nhất một lần vào liên kết với Y  

**Câu 19.** Có liên kết tam phân works-on giữa EMPLOYEE, BRANCH, JOB. Cần ghi người quản lý cho từng bộ ba (nhân viên, chi nhánh, công việc); có bộ ba không có người quản lý. Cách mô hình hóa tốt nhất theo slide là:

A. Tạo liên kết bốn ngôi gộp works-on và manages  
B. Dùng kết hợp: coi works-on như một tập thực thể mức cao rồi tạo liên kết manages giữa nó và MANAGER  
C. Biến MANAGER thành thuộc tính đa trị của EMPLOYEE  
D. Tạo liên kết hai ngôi giữa MANAGER và EMPLOYEE  

**Câu 20.** Theo kiến trúc 3 mức, số lượng lược đồ ở mỗi mức của một CSDL là:

A. Nhiều lược đồ ở cả ba mức  
B. Một lược đồ ngoài, nhiều lược đồ khái niệm, một lược đồ trong  
C. Mỗi mức đúng một lược đồ  
D. Nhiều lược đồ ngoài, một lược đồ khái niệm, một lược đồ trong  

**Câu 21.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {C → A, A → D, D → A, BE → C}. Bao đóng {B, C}⁺ là:

A. {B, C, D}  
B. {A, B, C}  
C. {A, B, C, D, E}  
D. {A, B, C, D}  

**Câu 22.** Cho lược đồ quan hệ R(A, B, C) với tập phụ thuộc hàm F = {AB → C, C → B}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 23.** Phát biểu nào về phép chiếu tập phụ thuộc hàm π_S(F) là **đúng**?

A. Luôn tương đương với F  
B. Chỉ gồm các phụ thuộc hàm của F có cả hai vế nằm trong S  
C. Có thể chứa phụ thuộc hàm không xuất hiện trong F  
D. Luôn rỗng nếu S không chứa khóa nào của R  

**Câu 24.** Người nào chịu trách nhiệm lập kế hoạch dữ liệu, xây dựng chính sách và tiêu chuẩn, thiết kế CSDL ở mức khái niệm và logic?

A. Người quản trị dữ liệu (DA)  
B. Người quản trị CSDL (DBA)  
C. Người thiết kế vật lý  
D. Người phát triển ứng dụng  

**Câu 25.** Khi tìm khóa, thuộc tính thuộc nhóm nào **chắc chắn** có mặt trong mọi khóa ứng viên?

A. Chỉ xuất hiện ở vế trái các FD, hoặc không xuất hiện trong FD nào  
B. Mọi thuộc tính có mặt ở vế trái của ít nhất một FD  
C. Xuất hiện ở cả vế trái lẫn vế phải  
D. Chỉ xuất hiện ở vế phải các FD  

**Câu 26.** Cho hai bảng:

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

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT P.MaPB, N.MaNV FROM PhongBan P LEFT JOIN NhanVien N ON P.MaPB = N.MaPB
```

A. 4  
B. 5  
C. 6  
D. 7  

**Câu 27.** Thuộc tính đa trị Phone của thực thể EMPLOYEE(EID, Name) được ánh xạ thế nào?

A. Thêm cột Phone vào EMPLOYEE, lưu các số cách nhau bởi dấu phẩy  
B. Tạo bảng EMP_PHONE(EID FK→EMPLOYEE, Phone, PK(Phone))  
C. Thêm các cột Phone1, Phone2, Phone3 vào EMPLOYEE  
D. Tạo bảng EMP_PHONE(EID FK→EMPLOYEE, Phone, PK(EID, Phone))  

**Câu 28.** Phát biểu nào về UPDATE và DELETE là **đúng**?

A. Bỏ WHERE thì câu lệnh báo lỗi cú pháp  
B. `DELETE * FROM Persons` là cú pháp chuẩn để xóa mọi bộ  
C. Bỏ mệnh đề WHERE thì UPDATE sửa (DELETE xóa) mọi bộ của bảng; cấu trúc bảng vẫn còn  
D. Bỏ WHERE thì hệ quản trị hỏi người dùng nhập điều kiện  

**Câu 29.** Cho bảng:

**DangKy**

| MaSV | MaMH | Diem |
|---|---|---|
| SV1 | CSDL | 8 |
| SV1 | MMT | 6 |
| SV2 | CSDL | 9 |
| SV2 | ATTT | NULL |
| SV3 | CSDL | 5 |
| SV3 | MMT | 7 |
| SV3 | ATTT | 9 |
| SV4 | MMT | 4 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT MaSV FROM DangKy GROUP BY MaSV HAVING COUNT(*) >= 2
```

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 30.** Cho R(A, B) và S(B, C):

**R**

| A | B |
|---|---|
| 1 | x |
| 2 | y |
| 3 | x |
| 4 | z |

**S**

| B | C |
|---|---|
| x | 10 |
| y | 20 |
| w | 30 |

Kết tự nhiên `R ⋈ S` có bao nhiêu bộ?

A. 2  
B. 3  
C. 4  
D. 12  

**Câu 31.** Tập thực thể PAYMENT(payment-number, payment-date, payment-amount) ghi các lần trả nợ; payment-number được đánh lại từ 1 cho từng khoản vay LOAN(loan-number, amount). Khóa chính của PAYMENT là:

A. (payment-number, payment-date)  
B. loan-number  
C. payment-number  
D. (loan-number, payment-number)  

**Câu 32.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → C}. Áp dụng thuật toán tổng hợp 3NF (từ phủ tối thiểu, gộp các FD cùng vế trái, thêm lược đồ chứa khóa nếu chưa có) thu được:

A. R1(A, B, C), R2(A, D)  
B. R1(A, B), R2(B, C)  
C. R1(A, B), R2(A, D), R3(B, C)  
D. R1(A, B), R2(B, C), R3(C, D)  

**Câu 33.** C phụ thuộc bắc cầu vào A khi tồn tại B sao cho A → B, B → C và thêm điều kiện:

A. Không cần thêm điều kiện nào  
B. B phải là thuộc tính khóa  
C. A ↛ C  
D. B ↛ A và C ∉ A ∪ B  

**Câu 34.** IMS (của IBM), IDS, IDMS là ví dụ điển hình của các mô hình dữ liệu nào?

A. Phân cấp và mạng  
B. Quan hệ  
C. Hướng đối tượng  
D. Hệ thống tệp  

**Câu 35.** ERD: CUSTOMER(CustID, Name) có liên kết đệ quy REFERS tỉ lệ 1:N (một khách hàng giới thiệu nhiều khách hàng; mỗi khách được giới thiệu bởi nhiều nhất một người). Ánh xạ đúng là:

A. CUSTOMER(CustID PK, Name); REFERS(CustID FK, RefCustID FK, PK(RefCustID))  
B. CUSTOMER(CustID PK, Name, CustID FK→CUSTOMER)  
C. CUSTOMER(CustID PK, Name, ReferrerID FK→CUSTOMER NOT NULL)  
D. CUSTOMER(CustID PK, Name, ReferrerID FK→CUSTOMER, cho phép NULL)  

**Câu 36.** Cho bảng:

**DangKy**

| MaSV | MaMH | Diem |
|---|---|---|
| SV1 | CSDL | 8 |
| SV1 | MMT | 6 |
| SV2 | CSDL | 9 |
| SV2 | ATTT | NULL |
| SV3 | CSDL | 5 |
| SV3 | MMT | 7 |
| SV3 | ATTT | 9 |
| SV4 | MMT | 4 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT MaSV FROM DangKy WHERE MaMH = 'CSDL'
UNION
SELECT MaSV FROM DangKy WHERE MaMH = 'MMT'
```

A. 2  
B. 3  
C. 4  
D. 6  

**Câu 37.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → C, C → D}. Phân rã nào sau đây bảo toàn phụ thuộc?

A. R1(A, B), R2(B, C), R3(C, D)  
B. R1(A, B), R2(A, C), R3(A, D)  
C. R1(A, B, D), R2(C, D)  
D. R1(A, C), R2(B, D), R3(C, D)  

**Câu 38.** Bảng Sells có `price REAL CHECK (price <= 5.00)`. Lệnh `INSERT INTO Sells(bar, beer, price) VALUES ('Joe''s Bar', 'Bud', NULL)`:

A. Bị từ chối vì NULL không thỏa price <= 5.00  
B. Được chấp nhận, vì điều kiện cho UNKNOWN chứ không SAI  
C. Bị từ chối vì thiếu giá trị cho cột có CHECK  
D. Được chấp nhận và price được gán 0  

**Câu 39.** Thứ tự thực thi logic của câu SELECT có đủ các mệnh đề là:

A. FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY  
B. FROM → GROUP BY → WHERE → HAVING → SELECT → ORDER BY  
C. SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY  
D. FROM → WHERE → SELECT → GROUP BY → HAVING → ORDER BY  

**Câu 40.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Kết quả của truy vấn sau là:
```sql
SELECT COUNT(*), COUNT(Luong), COUNT(DISTINCT Luong) FROM NhanVien
```

A. (5, 5, 4)  
B. (6, 5, 5)  
C. (6, 5, 4)  
D. (6, 6, 5)  
