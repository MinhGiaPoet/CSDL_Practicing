# Đề luyện cuối kỳ CSDL — Mã đề 309

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 309).

Số câu theo giai đoạn (CT3): A 5 · B 4 · C 4 · D 5 · E 4 · F 5 · G 4 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → BC, B → C, AB → D, D → E}. Phủ tối thiểu của F (vế phải một thuộc tính) là:

A. {A → B, B → C, A → D}  
B. {A → B, B → C, AB → D, D → E}  
C. {A → B, B → C, A → D, D → E}  
D. {A → B, A → C, B → C, AB → D, D → E}  

**Câu 2.** "Mỗi PHƯƠNG TIỆN phải là XE CON hoặc XE TẢI, và có loại xe vừa là xe con vừa là xe tải (xe bán tải)." Cụ thể hóa này là:

A. Toàn bộ và giao nhau  
B. Một phần và không giao nhau  
C. Toàn bộ và không giao nhau  
D. Một phần và giao nhau  

**Câu 3.** Lớp cha LINH_KIEN có hai lớp con TU_SAN_XUAT và MUA_NGOAI, **giao nhau** (một linh kiện có thể vừa tự sản xuất vừa mua ngoài), lớp con ít thuộc tính riêng. Muốn dùng **một** quan hệ duy nhất thì cách đúng là:

A. Một quan hệ LINH_KIEN với một cột phân biệt loai CHECK (loai IN ('SX', 'MN'))  
B. Không thể dùng một quan hệ duy nhất cho trường hợp giao nhau  
C. Hai quan hệ cho hai lớp con, không có bảng lớp cha  
D. Một quan hệ LINH_KIEN với nhiều cột luận lý độc lập: is_manufactured, is_purchased  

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
SELECT MaPB, MAX(Luong) FROM NhanVien GROUP BY MaPB HAVING MAX(Luong) > 1000
```

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 5.** Trên **MySQL**, câu nào lấy MaNV của 2 nhân viên có lương cao nhất?

A. `SELECT MaNV FROM NhanVien LIMIT 2 ORDER BY Luong DESC`  
B. `SELECT MaNV FROM NhanVien WHERE ROWNUM <= 2 ORDER BY Luong DESC`  
C. `SELECT TOP 2 MaNV FROM NhanVien ORDER BY Luong DESC`  
D. `SELECT MaNV FROM NhanVien ORDER BY Luong DESC LIMIT 2`  

**Câu 6.** Phát biểu nào về bốn tính chất ACID là **đúng**?

A. Trong suốt giao dịch, CSDL không bao giờ được tạm thời vi phạm ràng buộc nghiệp vụ  
B. Bốn tính chất hoàn toàn độc lập với nhau  
C. Chúng không độc lập: tính nhất quán chỉ được bảo đảm khi đã có tính nguyên tử và tính cô lập  
D. Tính nhất quán do hệ quản trị chịu trách nhiệm hoàn toàn  

**Câu 7.** 3NF và BCNF **khác nhau** chỉ khi:

A. Quan hệ có thuộc tính đa trị  
B. Quan hệ có các khóa ứng viên chồng lấn (giao nhau nhưng không trùng nhau)  
C. Mọi khóa ứng viên đều chỉ gồm một thuộc tính  
D. Quan hệ chỉ có một khóa ứng viên  

**Câu 8.** Với bảng DangKy(MaSV, MaMH, Diem), so sánh hai câu:
```sql
-- (1)
SELECT MaSV FROM DangKy WHERE MaMH = 'CSDL' OR MaMH = 'MMT';
-- (2)
SELECT MaSV FROM DangKy WHERE MaMH = 'CSDL'
UNION
SELECT MaSV FROM DangKy WHERE MaMH = 'MMT';
```

A. (2) có thể có MaSV trùng lặp, (1) thì không  
B. (1) báo lỗi vì dùng OR trên cùng một cột  
C. (1) có thể có MaSV trùng lặp (một sinh viên học cả hai môn xuất hiện hai lần), (2) thì không  
D. Hai câu luôn cho kết quả giống hệt nhau  

**Câu 9.** ERD: PROFESSOR(ProfID, Name) — CHAIRS (1:1) — DEPARTMENT(DeptID, DeptName). Mỗi khoa phải có đúng một trưởng khoa là một giáo sư; mỗi giáo sư làm trưởng nhiều nhất một khoa. Ánh xạ đúng là:

A. PROFESSOR(ProfID PK, Name, DeptID FK→DEPARTMENT UNIQUE); DEPARTMENT(DeptID PK, DeptName)  
B. PROFESSOR(ProfID PK, Name); DEPARTMENT(DeptID PK, DeptName, ChairProfID FK→PROFESSOR NOT NULL)  
C. PROFESSOR(ProfID PK, Name); DEPARTMENT(DeptID PK, DeptName, ChairProfID FK→PROFESSOR UNIQUE)  
D. PROFESSOR(ProfID PK, Name); DEPARTMENT(DeptID PK, DeptName, ChairProfID FK→PROFESSOR NOT NULL UNIQUE)  

**Câu 10.** Cho lược đồ quan hệ R(A, B, C) với tập phụ thuộc hàm F = {A → B, B → C, C → A}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 11.** Cho bảng:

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
SELECT MaNV FROM NhanVien WHERE MaPB IN ('P1', NULL)
```

A. 0  
B. 2  
C. 3  
D. 6  

**Câu 12.** BORROW(RID, BookID, BorrowDate).
Lấy RID của độc giả đã mượn **cả** sách 'B01' **và** sách 'B02'.

A. `π_{RID}(σ_{BookID='B01'}(BORROW)) − π_{RID}(σ_{BookID='B02'}(BORROW))`  
B. `π_{RID}(σ_{BookID='B01' ∧ BookID='B02'}(BORROW))`  
C. `π_{RID}(σ_{BookID='B01'}(BORROW)) ∩ π_{RID}(σ_{BookID='B02'}(BORROW))`  
D. `π_{RID}(σ_{BookID='B01' ∨ BookID='B02'}(BORROW))`  

**Câu 13.** Cho các bảng:

**SinhVien**

| MaSV | HoTen | Lop | NamSinh |
|---|---|---|---|
| SV1 | An | AT1 | 2005 |
| SV2 | Bình | AT1 | 2004 |
| SV3 | Chi | AT2 | 2005 |
| SV4 | Dương | AT2 | NULL |
| SV5 | Hải | NULL | 2005 |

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
SELECT S.MaSV, D.MaMH FROM SinhVien S LEFT JOIN DangKy D ON S.MaSV = D.MaSV
```

A. 5  
B. 8  
C. 9  
D. 40  

**Câu 14.** Với bảng DonHang ở trên (7 đơn, đơn D4 có TongTien NULL), `AVG(TongTien)` cho khoảng 633,33 nhưng `SUM(TongTien) / COUNT(*)` cho khoảng 542,86. Vì sao?

A. AVG và SUM bỏ qua dòng NULL (chia cho 6), còn COUNT(*) đếm cả dòng NULL (chia cho 7)  
B. Vì AVG làm tròn còn phép chia thì không  
C. Hai giá trị lẽ ra phải bằng nhau; đây là lỗi của hệ quản trị  
D. Vì SUM coi NULL là 0 còn AVG coi NULL là trung bình các giá trị khác  

**Câu 15.** Muốn xóa hẳn bảng KhachHang khỏi lược đồ (cả cấu trúc lẫn dữ liệu), dùng lệnh nào?

A. `DROP TABLE KhachHang`  
B. `REMOVE TABLE KhachHang`  
C. `DELETE TABLE KhachHang`  
D. `TRUNCATE TABLE KhachHang`  

**Câu 16.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → D, D → B, E → A}. Bao đóng {C, E}⁺ là:

A. {A, C, D, E}  
B. {A, B, C, E}  
C. {A, B, C, D, E}  
D. {B, C, D, E}  

**Câu 17.** Quan hệ có hai khóa dự bị {MaSV} và {SoCCCD}; chọn MaSV làm khóa chính. Khi đó SoCCCD được gọi là:

A. Khóa bộ phận  
B. Khóa thay thế (alternate key)  
C. Siêu khóa không tối thiểu  
D. Khóa ngoại  

**Câu 18.** Một ngân hàng nhà nước cần lưu dữ liệu giao dịch cốt lõi, còn một ứng dụng giao đồ ăn cần ra tính năng mới thật nhanh và có lượng người dùng tăng giảm đột ngột. Mô hình triển khai phù hợp là:

A. Ngân hàng dùng On-Premise; ứng dụng giao đồ ăn dùng Cloud (DBaaS)  
B. Cả hai dùng Cloud vì chi phí ban đầu (CAPEX) luôn thấp hơn  
C. Ngân hàng dùng Cloud; ứng dụng giao đồ ăn dùng On-Premise  
D. Cả hai dùng On-Premise để kiểm soát tuyệt đối  

**Câu 19.** Cho lược đồ quan hệ R(A, B, C) với tập phụ thuộc hàm F = {AB → C, C → A}. Phân rã R thành R1(A, C), R2(B, C) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 20.** Điểm khác nhau giữa **đọc không lặp lại** và **hàng ảo** là:

A. Hàng ảo chỉ xảy ra ở mức Serializable  
B. Hai hiện tượng là một, chỉ khác tên gọi  
C. Đọc không lặp lại: đọc dữ liệu chưa COMMIT; hàng ảo: đọc dữ liệu đã COMMIT  
D. Đọc không lặp lại: giá trị của một bộ đã có bị UPDATE và COMMIT; hàng ảo: tập bộ thỏa điều kiện thay đổi do INSERT/DELETE  

**Câu 21.** Thao tác nào làm thay đổi **lược đồ** chứ không chỉ thay đổi thể hiện?

A. ALTER TABLE SinhVien ADD Email VARCHAR(50)  
B. UPDATE đổi lớp của mọi sinh viên  
C. DELETE xóa mọi sinh viên khóa cũ  
D. INSERT thêm 1000 sinh viên mới  

**Câu 22.** Trong hệ thống quản lý khách sạn, mỗi khách sạn có nhiều phòng, mỗi phòng có loại phòng, giá, và được khách đặt theo ngày. "Phòng" nên được mô hình hóa là:

A. Một tập thực thể (thực thể yếu của KHÁCH SẠN nếu số phòng chỉ duy nhất trong một khách sạn)  
B. Một thuộc tính dẫn xuất  
C. Một thuộc tính đơn trị của KHÁCH SẠN  
D. Một thuộc tính đa trị của KHÁCH SẠN  

**Câu 23.** Nếu khoa 'CS' **không có** môn nào (π_{CID}(σ_{Dept='CS'}(COURSE)) rỗng) thì kết quả của `π_{SID,CID}(ENROLL) ÷ π_{CID}(σ_{Dept='CS'}(COURSE))` là:

A. Lỗi vì chia cho quan hệ rỗng  
B. Mọi SID có trong STUDENT  
C. Mọi SID có trong ENROLL  
D. Rỗng  

**Câu 24.** Bảng acc ban đầu có (1, 100) và (2, 100). Giao dịch T1 đọc `bal` của id = 1 và đếm số bộ có bal > 0; giữa hai lần đọc, T2 sửa bal của id = 1 thành 777, chèn (3, 50) rồi COMMIT; T1 đọc lại lần hai. Trên PostgreSQL ở mức **REPEATABLE READ**, lần đọc thứ hai của T1 cho:

A. bal = 100, số bộ = 2  
B. bal = 100, số bộ = 3  
C. bal = 777, số bộ = 2  
D. bal = 777, số bộ = 3  

**Câu 25.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Câu nào tìm HoTen nhân viên có lương **cao hơn lương trung bình của phòng mình**, viết bằng bảng dẫn xuất và phép kết?

A. `SELECT N.HoTen FROM NhanVien N WHERE N.Luong > (SELECT AVG(Luong) FROM NhanVien)`  
B. `SELECT N.HoTen FROM NhanVien N JOIN (SELECT MaPB, AVG(Luong) AS tb FROM NhanVien GROUP BY MaPB) g ON g.MaPB = N.MaPB WHERE N.Luong > g.tb`  
C. `SELECT N.HoTen FROM NhanVien N, (SELECT AVG(Luong) AS tb FROM NhanVien) g WHERE N.Luong > g.tb`  
D. `SELECT N.HoTen FROM NhanVien N JOIN (SELECT MaPB, AVG(Luong) AS tb FROM NhanVien GROUP BY MaPB) g ON g.MaPB = N.MaPB WHERE N.Luong >= g.tb`  

**Câu 26.** Bảng DonHang(MaDH, MaSP, SoLuong, GiaBan) cần khóa chính gồm hai cột MaDH, MaSP. Lệnh đúng là:

A. `ALTER TABLE DonHang ADD PRIMARY (MaDH, MaSP)`  
B. `ALTER TABLE DonHang ADD PRIMARY KEY MaDH, PRIMARY KEY MaSP`  
C. `ALTER TABLE DonHang ADD PRIMARY KEY (DonHang, MaDH, MaSP)`  
D. `ALTER TABLE DonHang ADD PRIMARY KEY (MaDH, MaSP)`  

**Câu 27.** Cho lược đồ quan hệ SinhVien(MaSV, TenSV, MaLop, TenLop, MaKhoa) với tập phụ thuộc hàm F = {MaSV → TenSV, MaLop; MaLop → TenLop, MaKhoa}. Phụ thuộc hàm nào sau đây suy ra được từ F?

A. TenSV → MaLop  
B. MaSV → MaKhoa  
C. TenLop → MaLop  
D. MaLop → MaSV  

**Câu 28.** R(A, B, C, D, E) với F = {A → B, BC → E, ED → A} có các khóa ACD, BCD, CDE. Phân rã BCNF thu được {AB, ADE, CDE}. Vì sao slide nói người thiết kế có thể chọn **dừng ở 3NF** với lược đồ này?

A. Vì phân rã {AB, ADE, CDE} bị mất mát khi kết nối  
B. Vì R đã đạt BCNF, không cần phân rã  
C. Phân rã BCNF làm mất BC → E (không bảng con nào chứa cả B, C, E), mà R vốn đã đạt 3NF  
D. Vì R chưa đạt 2NF nên không phân rã BCNF được  

**Câu 29.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → D, D → E}. Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?

A. R1(A, B, C), R2(C, D), R3(D, E)  
B. R1(A, B, C), R2(C, D, E)  
C. R1(A, B), R2(C, D), R3(D, E)  
D. R1(A, B, C, D), R2(D, E)  

**Câu 30.** Mỗi khoản vay (LOAN) có ít nhất một khách hàng đứng tên; có những khách hàng (CUSTOMER) không vay gì. Về ràng buộc tham gia vào liên kết borrower:

A. CUSTOMER tham gia toàn bộ, LOAN tham gia một phần  
B. LOAN tham gia toàn bộ, CUSTOMER tham gia một phần  
C. Cả hai tham gia toàn bộ  
D. Cả hai tham gia một phần  

**Câu 31.** Với các hệ CSDL lớn, bộ quản lý lưu trữ thường làm gì để tối ưu hiệu năng?

A. Luôn dùng nguyên hệ thống tệp của hệ điều hành  
B. Giao việc lưu trữ cho bộ xử lý truy vấn  
C. Tự quản lý việc lưu trữ trực tiếp trên đĩa (raw disk) thay vì chỉ dùng hệ thống tệp của hệ điều hành  
D. Giữ toàn bộ CSDL trong RAM, không ghi xuống đĩa  

**Câu 32.** Khi truy vấn con R **rỗng**, biểu thức nào cho kết quả ĐÚNG?

A. `s > ALL R`  
B. `s IN R`  
C. `s > ANY R`  
D. `EXISTS R`  

**Câu 33.** COURSE(CID, Title, Dept, Credits) (giả sử Title là duy nhất); PREREQ(CID, PreCID): PreCID là môn tiên quyết của CID.
Lấy Title của các môn **không có** môn tiên quyết nào.

A. `π_{Title}(COURSE ⋈ σ_{PreCID IS NULL}(PREREQ))`  
B. `π_{Title}(COURSE ⋈ (π_{CID}(COURSE) − π_{CID}(PREREQ)))`  
C. `π_{Title}(COURSE) − π_{CID}(PREREQ)`  
D. `π_{Title}(COURSE ⋈ (π_{CID}(COURSE) − ρ_{CID}(π_{PreCID}(PREREQ))))`  

**Câu 34.** STUDENT(SID, Name, Major, GPA); COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade).
Lấy các cặp (Name, Title) sao cho sinh viên Name bị điểm 'F' ở môn Title.

A. `π_{Name, Title}(STUDENT ⋈ σ_{Grade='F'}(ENROLL) ⋈ COURSE)`  
B. `π_{Name}(STUDENT ⋈ σ_{Grade='F'}(ENROLL)) × π_{Title}(COURSE)`  
C. `π_{Name, Title}(σ_{Grade='F'}(STUDENT ⋈ COURSE))`  
D. `π_{Name, Title}(STUDENT × σ_{Grade='F'}(ENROLL) × COURSE)`  

**Câu 35.** Orders(OrderID, Customer). Ràng buộc "OrderID là khóa" được viết bằng đại số quan hệ là (R1, R2 là hai bản sao đổi tên của Orders):

A. `σ_{R1.OrderID≠R2.OrderID ∧ R1.Customer=R2.Customer}(R1 × R2) = ∅`  
B. `σ_{R1.OrderID=R2.OrderID ∧ R1.Customer≠R2.Customer}(R1 × R2) = ∅`  
C. `σ_{R1.OrderID=R2.OrderID}(R1 × R2) = ∅`  
D. `σ_{OrderID=OrderID ∧ Customer≠Customer}(Orders × Orders) = ∅`  

**Câu 36.** ORDERS(OrderID, OrderDate) định danh thực thể yếu LINE(LineNo, Qty, UnitPrice); mỗi dòng đơn hàng ghi đúng một sản phẩm của PRODUCT(ProdID, ProdName). Ánh xạ LINE đúng là:

A. LINE(OrderID FK→ORDERS, LineNo, ProdID FK→PRODUCT, Qty, UnitPrice, PK(OrderID, LineNo, ProdID))  
B. LINE(OrderID FK→ORDERS, ProdID FK→PRODUCT, Qty, UnitPrice, PK(OrderID, ProdID))  
C. LINE(LineNo PK, ProdID FK→PRODUCT, Qty, UnitPrice)  
D. LINE(OrderID FK→ORDERS, LineNo, ProdID FK→PRODUCT NOT NULL, Qty, UnitPrice, PK(OrderID, LineNo))  

**Câu 37.** Trong hệ thống quản lý sách, tập thực thể CHƯƠNG(so_chuong, tieu_de) có so_chuong đánh lại từ 1 trong mỗi cuốn SÁCH(MaSach, …). Kết luận đúng là:

A. CHƯƠNG là thực thể mạnh với khóa so_chuong  
B. CHƯƠNG là thực thể yếu, khóa bộ phận so_chuong, khóa chính (MaSach, so_chuong)  
C. CHƯƠNG là thuộc tính đa trị của SÁCH, không cần khóa  
D. CHƯƠNG là thực thể yếu với khóa chính tieu_de  

**Câu 38.** Ánh xạ **ngoài/khái niệm** có vai trò:

A. Chuyển câu SQL thành biểu thức đại số quan hệ  
B. Liên kết lược đồ khái niệm với cấu trúc bản ghi và tệp trên đĩa  
C. Liên kết mô hình ngoài trực tiếp với mô hình trong, bỏ qua mức khái niệm  
D. Liên kết từng khung nhìn của người dùng với lược đồ khái niệm, bảo đảm mỗi lược đồ ngoài suy ra được từ lược đồ khái niệm  

**Câu 39.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {A → B, B → A, C → D, D → E}. Tập thuộc tính nào sau đây là một khóa ứng viên của R?

A. {B, D, E, G}  
B. {B, C, D, E}  
C. {A, B, C, G}  
D. {B, C, G}  

**Câu 40.** Vì sao người thiết kế logic không cần quan tâm ổ cứng là SSD hay HDD, còn người thiết kế vật lý lại coi đó là yếu tố then chốt?

A. Vì SSD và HDD lưu dữ liệu giống hệt nhau nên không ai cần quan tâm  
B. Vì người thiết kế logic là DBA còn người thiết kế vật lý là DA  
C. Vì thiết kế logic chỉ dành cho CSDL nhỏ  
D. Thiết kế logic chỉ mô tả dữ liệu nào và quan hệ ra sao; thiết kế vật lý quyết định cách lưu trữ, chỉ mục để tối ưu hiệu năng trên thiết bị cụ thể  
