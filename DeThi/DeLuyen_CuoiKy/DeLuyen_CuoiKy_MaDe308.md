# Đề luyện cuối kỳ CSDL — Mã đề 308

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 308).

Số câu theo giai đoạn (CT2): A 4 · B 5 · C 4 · D 4 · E 5 · F 5 · G 4 · H 5 · I 4. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, C → D}. Phụ thuộc hàm nào sau đây thuộc phép chiếu π_{ACD}(F) (tập FD suy ra từ F, cả hai vế nằm trong {A, C, D})?

A. C → A  
B. A → D  
C. D → A  
D. D → C  

**Câu 2.** Thuộc tính ngày_bắt_đầu của liên kết LÀM VIỆC giữa NHÂN VIÊN và PHÒNG BAN có thể chuyển sang một tập thực thể khi nào?

A. Khi liên kết là 1:N: chuyển sang PHÒNG BAN, phía "một"  
B. Không bao giờ được chuyển  
C. Khi liên kết là M:N: chuyển sang bất kỳ phía nào  
D. Khi liên kết là 1:N (một phòng – nhiều nhân viên): chuyển sang NHÂN VIÊN, phía "nhiều"  

**Câu 3.** Mất điện khi đang có một giao dịch T1 đã COMMIT (trang dữ liệu chưa kịp ghi xuống đĩa) và một giao dịch T2 chưa COMMIT. Khi khởi động lại, hệ quản trị dùng nhật ký để:

A. Bỏ qua T1 vì trang dữ liệu chưa được ghi  
B. Làm lại cả T1 và T2  
C. Làm lại (redo) T1 và hoàn tác (undo) T2  
D. Hoàn tác cả T1 và T2  

**Câu 4.** Câu sau chạy thế nào?
```sql
SELECT MaSV, HoTen FROM SinhVien
UNION
SELECT MaMH FROM MonHoc
```

A. Báo lỗi vì hai vế có số cột khác nhau  
B. Chạy được, cột HoTen của các hàng từ MonHoc nhận NULL  
C. Chạy được, kết quả chỉ có cột MaSV  
D. Chạy được, kết quả là tích Đề-các hai bảng  

**Câu 5.** Từ X → Y và YZ → W, áp dụng tăng cường rồi bắc cầu suy ra được:

A. XY → Z  
B. X → W  
C. XZ → W  
D. Z → W  

**Câu 6.** "Mỗi phòng ban có đúng một trưởng phòng là một nhân viên; mỗi nhân viên quản lý nhiều nhất một phòng ban." Liên kết QUẢN LÝ giữa NHÂN VIÊN và PHÒNG BAN là:

A. 1:1; PHÒNG BAN tham gia toàn bộ, NHÂN VIÊN tham gia một phần  
B. 1:1; NHÂN VIÊN tham gia toàn bộ, PHÒNG BAN tham gia một phần  
C. 1:N; PHÒNG BAN tham gia toàn bộ  
D. M:N; cả hai tham gia một phần  

**Câu 7.** Cho lược đồ quan hệ SV(MaSV, MaLop, MaKhoa) với tập phụ thuộc hàm F = {MaSV → MaLop; MaLop → MaKhoa}. Phân rã R thành R1(MaSV, MaLop), R2(MaSV, MaKhoa) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 8.** Một tập thực thể được gọi là **yếu** khi:

A. Không có thuộc tính nào  
B. Có ít thuộc tính hơn các tập thực thể khác  
C. Không có đủ thuộc tính để tạo khóa chính của riêng nó  
D. Không tham gia liên kết nào  

**Câu 9.** Theo slide, việc dữ liệu nằm ở sector, cylinder nào trên HDD (hay cell nào trên SSD), được cấp phát liên tục hay phân tán, do tầng nào đảm nhiệm?

A. Bộ xử lý truy vấn  
B. Mức vật lý, tầng thấp nhất nằm dưới mức trong, phối hợp với hệ điều hành  
C. Mức trong, cùng chỗ với các cấu trúc B-tree và chỉ mục  
D. Mức khái niệm, vì nó mô tả mọi dữ liệu được lưu  

**Câu 10.** SUPPLY(SID, PID): nhà cung cấp SID cung cấp mặt hàng PID; PART(PID, Color).
Lấy SID của nhà cung cấp cung cấp **mọi** mặt hàng màu đỏ.

A. `π_{SID,PID}(SUPPLY) ÷ π_{PID}(σ_{Color='Red'}(PART))`  
B. `π_{SID}(SUPPLY ⋈ σ_{Color='Red'}(PART))`  
C. `π_{SID}(SUPPLY) − π_{SID}(SUPPLY ⋈ σ_{Color≠'Red'}(PART))`  
D. `π_{SID}(SUPPLY) − π_{SID}(SUPPLY ⋈ σ_{Color='Red'}(PART))`  

**Câu 11.** Câu `SELECT MAX(AVG(Luong)) FROM NhanVien GROUP BY MaPB` (hàm tổng hợp lồng nhau) chạy được trên hệ quản trị nào?

A. Chỉ Oracle; MySQL, SQL Server, PostgreSQL báo lỗi  
B. Không hệ nào, kể cả Oracle  
C. Mọi hệ quản trị  
D. MySQL và SQL Server  

**Câu 12.** COURSE(CID, Title) có liên kết đệ quy M:N PREREQ (môn tiên quyết) với thuộc tính MinGrade. Ánh xạ PREREQ đúng là:

A. COURSE(CID PK, Title, PreCID FK→COURSE, MinGrade)  
B. PREREQ(CID FK→COURSE, PreCID FK→COURSE, MinGrade, PK(CID))  
C. PREREQ(CID FK→COURSE, PreCID FK→COURSE, MinGrade, PK(CID, PreCID))  
D. PREREQ(CID FK→COURSE, CID FK→COURSE, MinGrade, PK(CID))  

**Câu 13.** Với R, T như sau:

**R**

| A | B |
|---|---|
| 1 | x |
| 2 | y |
| 3 | x |
| 4 | z |

**T**

| A | B |
|---|---|
| 1 | x |
| 2 | w |
| 5 | y |

Biểu thức `π_{B}(R) ∪ π_{B}(T)` cho bao nhiêu bộ?

A. 3  
B. 4  
C. 6  
D. 7  

**Câu 14.** Mọi lược đồ quan hệ chỉ có **hai** thuộc tính thì:

A. Có thể không đạt 2NF  
B. Luôn đạt 3NF nhưng chưa chắc BCNF  
C. Luôn đạt BCNF  
D. Chỉ đạt 1NF  

**Câu 15.** Lệnh nào thiết lập khóa ngoại MaPB của bảng NhanVien tham chiếu PhongBan?

A. `INSERT MaPB INTO TABLE NhanVien`  
B. `ADD FOREIGN KEY MaPB TO TABLE NhanVien`  
C. `ALTER TABLE NhanVien ADD FOREIGN KEY (MaPB) REFERENCES PhongBan(MaPB)`  
D. `CREATE FOREIGN KEY (MaPB) REFERENCES NhanVien`  

**Câu 16.** Phát biểu nào về đối chiếu ER và sơ đồ lớp UML là **đúng**?

A. Vị trí ghi ràng buộc lực lượng ở hai mô hình ngược nhau; liên kết có thuộc tính riêng được UML vẽ bằng lớp liên kết nối nét đứt  
B. Vị trí ghi ràng buộc lực lượng ở hai mô hình giống nhau  
C. UML vẽ thuộc tính thành elip riêng như ER  
D. UML không biểu diễn được tổng quát hóa  

**Câu 17.** ENROLL(SID, CID, Semester, Grade).
Lấy SID của sinh viên đăng ký môn 'C001' nhưng **KHÔNG** đăng ký môn 'C002'.

A. `π_{SID}(σ_{CID='C001' ∧ CID≠'C002'}(ENROLL))`  
B. `π_{SID}(σ_{CID='C001'}(ENROLL)) − π_{SID}(σ_{CID='C002'}(ENROLL))`  
C. `π_{SID}(σ_{CID='C001'}(ENROLL)) ∩ π_{SID}(σ_{CID='C002'}(ENROLL))`  
D. `π_{SID}(σ_{CID='C002'}(ENROLL)) − π_{SID}(σ_{CID='C001'}(ENROLL))`  

**Câu 18.** Hai giao dịch chạy đồng thời phải cho kết quả **như thể chúng được thực thi tuần tự**, không can thiệp vào nhau. Đây là tính chất nào trong ACID?

A. Isolation (tính cô lập)  
B. Durability (tính bền vững)  
C. Atomicity (tính nguyên tố)  
D. Consistency (tính nhất quán)  

**Câu 19.** Trong ví dụ xây thư viện ở slide, "quản lý tòa nhà: lắp đặt hệ thống, cài khóa bảo mật, phòng cháy chữa cháy, duy trì thư viện hoạt động 24/7" tương ứng với vai trò nào?

A. DA ("chủ đầu tư")  
B. Nhà thiết kế vật lý ("kỹ sư kết cấu")  
C. Người phát triển ("nhóm kỹ thuật")  
D. DBA  

**Câu 20.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {A → B, B → A, C → D, D → E}. Tập các thuộc tính khóa (thuộc ít nhất một khóa ứng viên) là:

A. {C, G}  
B. {A, C, G}  
C. {A, B, C, D, E, G}  
D. {A, B, C, G}  

**Câu 21.** Cơ sở dữ liệu NoSQL (MongoDB, Cassandra, Neo4j, Redis) khác CSDL quan hệ ở điểm nào?

A. Mô hình hóa dữ liệu bằng cấu trúc khác bảng: cặp khóa–giá trị, cột rộng, đồ thị hoặc tài liệu  
B. Bắt buộc mọi bảng đạt BCNF  
C. Không lưu được dữ liệu, chỉ dùng để truy vấn  
D. Là mô hình phân cấp được đổi tên  

**Câu 22.** Cho các bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

**ThamGia**

| MaNV | MaDA | SoGio |
|---|---|---|
| NV01 | DA1 | 10 |
| NV01 | DA2 | 5 |
| NV02 | DA1 | 20 |
| NV03 | DA3 | NULL |
| NV04 | DA3 | 8 |
| NV06 | DA1 | 4 |

Kết quả của truy vấn sau là:
```sql
SELECT N.MaNV FROM NhanVien N
WHERE 2 <= (SELECT COUNT(*) FROM ThamGia T WHERE T.MaNV = N.MaNV)
```

A. (rỗng)  
B. NV01; NV02  
C. NV01  
D. NV01; NV02; NV03; NV04; NV06  

**Câu 23.** Cho các bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

**ThamGia**

| MaNV | MaDA | SoGio |
|---|---|---|
| NV01 | DA1 | 10 |
| NV01 | DA2 | 5 |
| NV02 | DA1 | 20 |
| NV03 | DA3 | NULL |
| NV04 | DA3 | 8 |
| NV06 | DA1 | 4 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT N.MaNV, T.MaDA FROM NhanVien N JOIN ThamGia T ON N.MaNV = T.MaNV WHERE N.MaPB = 'P1'
```

A. 2  
B. 3  
C. 4  
D. 6  

**Câu 24.** Nhìn vào một ERD đã hoàn thành có tam giác ISA, ta có biết nó được tạo bằng cụ thể hóa hay tổng quát hóa không?

A. Có: tổng quát hóa luôn vẽ tam giác ngược  
B. Có: nếu nối bằng đường đôi thì là tổng quát hóa  
C. Không, vì hai quá trình cho ra cùng một ký pháp  
D. Có: nếu ghi disjoint thì là cụ thể hóa  

**Câu 25.** Thực thể NHÂN VIÊN có thuộc tính khóa MaNV và thuộc tính SoCCCD cũng duy nhất cho mỗi người. Chọn MaNV làm khóa chính; khi tạo bảng, SoCCCD nên được khai báo:

A. UNIQUE (khóa dự bị còn lại)  
B. PRIMARY KEY thứ hai  
C. FOREIGN KEY tham chiếu MaNV  
D. Không cần ràng buộc gì  

**Câu 26.** Cho bảng:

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

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT MaDH FROM DonHang WHERE NgayDat >= '2026-11-01' AND NgayDat < '2026-12-01'
```

A. 1  
B. 2  
C. 3  
D. 5  

**Câu 27.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → CDE, C → A, D → B}. R có bao nhiêu khóa ứng viên?

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 28.** STUDENT(SID, Name, Major, GPA); COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade).
Lấy Name của các sinh viên đã đăng ký môn có Title = 'AI'.

A. `π_{Name}(STUDENT ⋈ ENROLL ⋈ σ_{Title≠'AI'}(COURSE))`  
B. `π_{Name}(STUDENT ⋈ σ_{Title='AI'}(ENROLL))`  
C. `π_{Name}(STUDENT ⋈ ENROLL ⋈ σ_{Title='AI'}(COURSE))`  
D. `π_{Name}(σ_{Title='AI'}(STUDENT ⋈ COURSE))`  

**Câu 29.** Cho bảng:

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

Kết quả của truy vấn sau là:
```sql
SELECT MIN(NgayDat), MAX(TongTien) FROM DonHang
```

A. (2026-12-08, 1200)  
B. (2026-10-02, 1200)  
C. Báo lỗi vì MIN không dùng được với ngày  
D. (2026-10-02, NULL)  

**Câu 30.** Câu `SELECT studioName FROM movies WHERE (title, year) IN (SELECT movieTitle, movieYear FROM starsIn WHERE starName = 'Harrison Ford')` dùng điều kiện trên bộ giá trị. Phát biểu nào **đúng**?

A. Chạy được trên mọi hệ quản trị  
B. Không hệ nào chạy được vì IN chỉ so một cột  
C. So sánh (title, year) với từng cột một cách độc lập, không theo thứ tự  
D. Chạy được trên Oracle, PostgreSQL, MySQL, DB2 nhưng SQL Server không hỗ trợ; ở SQL Server phải viết lại bằng EXISTS  

**Câu 31.** Tăng lương 10% cho các nhân viên tham gia dự án 'DA3' (NhanVien(MaNV, …, Luong), ThamGia(MaNV, MaDA, SoGio)). Câu đúng theo chuẩn là:

A. `UPDATE NhanVien SET Luong = Luong * 10% WHERE MaNV IN (SELECT MaNV FROM ThamGia WHERE MaDA = 'DA3')`  
B. `UPDATE NhanVien SET Luong = Luong * 1.1 WHERE ThamGia.MaDA = 'DA3'`  
C. `UPDATE NhanVien SET Luong * 1.1 WHERE MaNV IN (SELECT MaNV FROM ThamGia WHERE MaDA = 'DA3')`  
D. `UPDATE NhanVien SET Luong = Luong * 1.1 WHERE MaNV IN (SELECT MaNV FROM ThamGia WHERE MaDA = 'DA3')`  

**Câu 32.** Cho bảng:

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
SELECT HoTen, Luong + 100 FROM NhanVien WHERE MaNV = 'NV03'
```

A. Không có hàng nào  
B. (Chi, 0)  
C. (Chi, 100)  
D. (Chi, NULL)  

**Câu 33.** Toàn vẹn **miền** được thực thi trong SQL bằng:

A. Giao dịch và mức cô lập  
B. FOREIGN KEY  
C. PRIMARY KEY  
D. Kiểu dữ liệu của cột, NOT NULL, CHECK và DEFAULT  

**Câu 34.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {AC → B, B → D, D → E, E → A}. Bao đóng {C, E}⁺ là:

A. {A, C, E}  
B. {A, B, C, D, E}  
C. {A, B, C, E}  
D. {A, B, C, D, E, G}  

**Câu 35.** Cho bảng:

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
SELECT MaPB, Luong, COUNT(*) FROM NhanVien GROUP BY MaPB, Luong
```

A. 3  
B. 4  
C. 5  
D. 6  

**Câu 36.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, C → D, D → E}. Phân rã R thành R1(A, B), R2(C, D, E), R3(A, C) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 37.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, BC → D, D → E}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 38.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, A → C, CD → E}. Áp dụng thuật toán tổng hợp 3NF (từ phủ tối thiểu, gộp các FD cùng vế trái, thêm lược đồ chứa khóa nếu chưa có) thu được:

A. R1(A, B, C, D), R2(C, D, E)  
B. R1(A, B, C), R2(A, D), R3(C, D, E)  
C. R1(A, B), R2(A, C), R3(A, D), R4(C, D, E)  
D. R1(A, B, C), R2(C, D, E)  

**Câu 39.** ERD: VEHICLE(VID, Model) — ASSIGNED_TO (1:1, thuộc tính AssignedDate) — DRIVER(DID, Name). Mỗi xe phải được giao cho đúng một tài xế; mỗi tài xế lái nhiều nhất một xe. Ánh xạ đúng là:

A. VEHICLE(VID PK, Model); DRIVER(DID PK, Name); ASSIGNED_TO(VID FK, DID FK, AssignedDate, PK(VID, DID))  
B. VEHICLE(VID PK, Model); DRIVER(DID PK, Name, VID FK→VEHICLE NOT NULL UNIQUE, AssignedDate)  
C. VEHICLE(VID PK, Model, DID FK→DRIVER, AssignedDate); DRIVER(DID PK, Name)  
D. VEHICLE(VID PK, Model, DID FK→DRIVER NOT NULL UNIQUE, AssignedDate); DRIVER(DID PK, Name)  

**Câu 40.** Lược đồ nào sau đây **không** phải là một lược đồ quan hệ hợp lệ (mỗi ô phải chứa giá trị nguyên tố)?

A. X(B, C)  
B. W(A)  
C. Z(J, K(L, M))  
D. Y(D, E, F)  
