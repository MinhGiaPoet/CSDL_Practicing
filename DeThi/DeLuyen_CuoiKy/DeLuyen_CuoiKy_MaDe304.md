# Đề luyện cuối kỳ CSDL — Mã đề 304

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 304).

Số câu theo giai đoạn (CT1): A 4 · B 4 · C 5 · D 5 · E 4 · F 4 · G 5 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Trong ERD, Số CMND của thực thể GIẢNG VIÊN là duy nhất cho mỗi giảng viên. Số CMND được biểu diễn là:

A. Thuộc tính dẫn xuất  
B. Thuộc tính khóa (tên gạch chân)  
C. Một thực thể riêng  
D. Thuộc tính đa trị  

**Câu 2.** Cho bảng:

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
SELECT A.MaNV, B.MaNV
FROM NhanVien A, NhanVien B
WHERE A.Luong = B.Luong AND A.MaNV < B.MaNV
```

A. 0  
B. 1  
C. 2  
D. 7  

**Câu 3.** STUDENT(SID, Name) định danh thực thể yếu TRANSCRIPT(Term, GPA) (khóa bộ phận Term); TRANSCRIPT lại định danh thực thể yếu TRANSCRIPT_NOTE(NoteNo, Text) (khóa bộ phận NoteNo). Khóa chính của bảng TRANSCRIPT_NOTE là:

A. (SID, NoteNo)  
B. (Term, NoteNo)  
C. (SID, Term, NoteNo)  
D. NoteNo  

**Câu 4.** Quan hệ, bộ, thuộc tính lần lượt tương ứng với cách gọi kiểu tệp nào?

A. Bản ghi, tệp, trường  
B. Bảng (table), cột (column), hàng (row)  
C. Tệp (file), bản ghi (record), trường (field)  
D. Hàng, cột, giá trị  

**Câu 5.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → A, A → C, B → D}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 6.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, C → D}. Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?

A. R1(A, B, C), R2(C, D)  
B. R1(A, B), R2(C, D)  
C. R1(A, C, D), R2(B, C)  
D. R1(A, B, C), R2(B, C, D)  

**Câu 7.** DBA tạo thêm một chỉ mục trên cột branchNo để tăng tốc tìm kiếm. Các chương trình ứng dụng **không** phải sửa gì. Thay đổi này nằm ở mức nào và thể hiện tính chất gì?

A. Mức khái niệm; tính độc lập dữ liệu logic (nhờ ánh xạ ngoài/khái niệm)  
B. Mức khái niệm; tính độc lập dữ liệu vật lý  
C. Mức ngoài; tính độc lập dữ liệu logic  
D. Mức trong; tính độc lập dữ liệu vật lý (nhờ ánh xạ khái niệm/trong)  

**Câu 8.** T1 chạy `SELECT count(*) FROM acc WHERE bal > 0` được 2. T2 chèn (3, 50) và COMMIT. T1 chạy lại câu đó được 3. Hiện tượng T1 gặp là:

A. Mất cập nhật  
B. Hàng ảo (phantom read)  
C. Đọc không lặp lại  
D. Đọc bẩn  

**Câu 9.** Chạy trong một giao dịch:
```sql
START TRANSACTION;
INSERT INTO Products(ProductCode, Name) VALUES ('P07', 'Product 7');
SAVEPOINT SP1;
INSERT INTO Products(ProductCode, Name) VALUES ('P08', 'Product 8');
ROLLBACK TO SAVEPOINT SP1;
COMMIT;
```
Sau khi chạy xong, bảng Products có thêm:

A. Chỉ P07  
B. Chỉ P08  
C. Cả P07 và P08  
D. Không bộ nào  

**Câu 10.** Câu SQL `SELECT DISTINCT S.Name FROM STUDENT S, ENROLL E WHERE S.SID = E.SID AND E.Grade = 'A'` tương đương biểu thức nào?

A. `σ_{Grade='A'}(π_{Name}(STUDENT ⋈ ENROLL))`  
B. `π_{Name}(σ_{Grade='A'}(STUDENT)) ⋈ ENROLL`  
C. `π_{Name}(STUDENT ⋈ σ_{Grade='A'}(ENROLL))`  
D. `π_{Name}(STUDENT × σ_{Grade='A'}(ENROLL))`  

**Câu 11.** Cho các bảng:

**KhachHang**

| MaKH | TenKH | ThanhPho |
|---|---|---|
| K1 | Lan | Hà Nội |
| K2 | Minh | Đà Nẵng |
| K3 | Nga | Hà Nội |
| K4 | Phúc | NULL |
| K5 | Quân | Hà Nội |
| K6 | Sơn | Hà Nội |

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

Câu nào liệt kê (không trùng) tên các khách hàng ở 'Hà Nội' đã đặt ít nhất một đơn hàng?

A. `SELECT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH WHERE K.ThanhPho = 'Hà Nội'`  
B. `SELECT DISTINCT K.TenKH FROM KhachHang K, DonHang D WHERE K.ThanhPho = 'Hà Nội'`  
C. `SELECT TenKH FROM KhachHang WHERE ThanhPho = 'Hà Nội'`  
D. `SELECT DISTINCT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH WHERE K.ThanhPho = 'Hà Nội'`  

**Câu 12.** Cho bảng:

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

Câu nào tìm đúng MaSV có điểm môn 'ATTT' cao nhất?

A. `SELECT MaSV FROM DangKy WHERE MaMH = 'ATTT' AND Diem > ANY (SELECT Diem FROM DangKy WHERE MaMH = 'ATTT')`  
B. `SELECT MaSV FROM DangKy WHERE MaMH = 'ATTT' AND Diem >= ALL (SELECT Diem FROM DangKy WHERE MaMH = 'ATTT')`  
C. `SELECT MaSV FROM DangKy WHERE MaMH = 'ATTT' AND Diem = (SELECT MAX(Diem) FROM DangKy WHERE MaMH = 'ATTT')`  
D. `SELECT MaSV FROM DangKy WHERE MaMH = 'ATTT' AND Diem = MAX(Diem)`  

**Câu 13.** Cho bảng:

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
SELECT MaNV FROM NhanVien
WHERE Luong > ALL (SELECT Luong FROM NhanVien WHERE MaPB = 'P1')
```

A. 0  
B. 1  
C. 2  
D. 3  

**Câu 14.** Quan hệ R có 3 thuộc tính và 4 bộ; S có 2 thuộc tính (tên khác với các thuộc tính của R) và 5 bộ. R × S có:

A. 3 thuộc tính, 20 bộ  
B. 5 thuộc tính, 9 bộ  
C. 6 thuộc tính, 20 bộ  
D. 5 thuộc tính, 20 bộ  

**Câu 15.** Phụ thuộc hàm nào sau đây là **tầm thường**?

A. A → B  
B. AB → C  
C. A → AB  
D. AB → A  

**Câu 16.** Chạy trên **MySQL**, câu sau gặp chuyện gì?
```sql
SELECT HoTen FROM NhanVien
WHERE Luong = (SELECT Luong FROM NhanVien WHERE MaPB = 'P1')
```
(phòng P1 có hai nhân viên)

A. Chạy được, trả về rỗng  
B. Báo lỗi vì truy vấn con dùng với = phải trả về nhiều nhất một giá trị, ở đây trả về hai  
C. Chạy được, tự hiểu = như IN  
D. Chạy được, so sánh với giá trị đầu tiên của truy vấn con  

**Câu 17.** Khóa ngoại NhanVien(MaPB) → PhongBan(MaPB) được khai báo **không kèm** ON DELETE. Chạy `DELETE FROM PhongBan WHERE MaPB = 'P2'` khi còn nhân viên thuộc P2 thì:

A. P2 bị xóa, MaPB của nhân viên đó thành NULL  
B. P2 bị xóa, nhân viên thuộc P2 bị xóa theo  
C. Lệnh bị từ chối (chính sách mặc định NO ACTION)  
D. P2 bị xóa, còn nhân viên giữ MaPB 'P2' (bộ treo)  

**Câu 18.** Một ERD có tổng quát hóa NGƯỜI → {NHÂN VIÊN, KHÁCH HÀNG}, tam giác ISA nối với NGƯỜI bằng đường đôi và **không** ghi disjoint. Ý nghĩa là:

A. Có người không phải nhân viên cũng không phải khách hàng, và không ai là cả hai  
B. Mỗi người là nhân viên hoặc khách hàng, không thể là cả hai  
C. Có người không thuộc tập con nào, có người thuộc cả hai  
D. Mỗi người liên quan tới công ty phải là nhân viên hoặc khách hàng, và có thể đồng thời là cả hai  

**Câu 19.** Phát biểu nào về liên kết trong ER là **đúng**?

A. Giữa cùng hai kiểu thực thể có thể có nhiều kiểu liên kết khác nhau, và vai trò bắt buộc phải ghi với liên kết đệ quy  
B. Liên kết không được có thuộc tính riêng  
C. Vai trò chỉ được ghi với liên kết nhiều ngôi  
D. Giữa hai kiểu thực thể chỉ được có một kiểu liên kết  

**Câu 20.** ERD gồm: NHÂN VIÊN (có thuộc tính đa trị KỹNăng), PHÒNG BAN, DỰ ÁN; liên kết LÀM VIỆC giữa NHÂN VIÊN và PHÒNG BAN tỉ lệ N:1; liên kết THAM GIA giữa NHÂN VIÊN và DỰ ÁN tỉ lệ M:N có thuộc tính SốGiờ; liên kết PHỤ TRÁCH giữa PHÒNG BAN và DỰ ÁN tỉ lệ 1:N. Sau khi ánh xạ có bao nhiêu quan hệ?

A. 3  
B. 5  
C. 6  
D. 7  

**Câu 21.** Mức cô lập **mặc định** của các hệ quản trị là:

A. PostgreSQL: Repeatable Read; MySQL: Read Committed  
B. PostgreSQL, SQL Server, Oracle: Read Committed; MySQL/InnoDB: Repeatable Read  
C. Tất cả đều là Read Uncommitted  
D. Tất cả đều là Serializable  

**Câu 22.** Theo slide, một hệ CSDL gồm bốn thành phần nào?

A. Dữ liệu, thông tin, siêu dữ liệu, chỉ mục  
B. CSDL, hệ quản trị CSDL, hệ điều hành, mạng máy tính  
C. Mức ngoài, mức khái niệm, mức trong, mức vật lý  
D. CSDL hợp nhất, người dùng, phần mềm hệ quản trị CSDL, phần cứng  

**Câu 23.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, AB → C, C → D}. Phủ tối thiểu của F (vế phải một thuộc tính) là:

A. {A → B, A → C, C → D}  
B. {A → B, AB → C, C → D}  
C. {A → B, A → C, C → D, A → D}  
D. {A → C, C → D}  

**Câu 24.** Bảng Persons(P_Id, LastName, FirstName, Address, City). Chạy `INSERT INTO Persons (P_Id, LastName, FirstName) VALUES (5, 'Tjessem', 'Jakob')`; cột Address không có DEFAULT và không NOT NULL, cột City có NOT NULL và không có DEFAULT. Kết quả là:

A. Chèn được, Address và City nhận giá trị của bộ trước đó  
B. Chèn được, Address và City đều nhận NULL  
C. Câu lệnh bị từ chối vì City là NOT NULL mà không có giá trị mặc định  
D. Chèn được, City nhận chuỗi rỗng  

**Câu 25.** Thuộc tính dẫn xuất của ER (ví dụ Age tính từ BirthDate) thường được xử lý thế nào khi ánh xạ sang quan hệ?

A. Không đưa vào bảng; tính bằng truy vấn hoặc khung nhìn khi cần (nếu lưu vì hiệu năng thì phải có cơ chế cập nhật)  
B. Lưu vào bảng và dùng làm khóa chính  
C. Bắt buộc lưu thành một cột NOT NULL  
D. Tạo một bảng riêng cho thuộc tính dẫn xuất  

**Câu 26.** Cho bảng:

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
SELECT MaNV FROM NhanVien WHERE MaQL IS NULL OR MaPB IS NULL
```

A. 0  
B. 1  
C. 2  
D. 3  

**Câu 27.** Thứ tự ba giai đoạn xử lý một câu truy vấn trong bộ xử lý truy vấn là:

A. Thực thi → tối ưu hóa → phân tích và dịch  
B. Phân tích và dịch → tối ưu hóa → thực thi  
C. Phân tích và dịch → thực thi → tối ưu hóa  
D. Tối ưu hóa → phân tích và dịch → thực thi  

**Câu 28.** Vẫn bảng Phim ở trên, sửa length của Star Wars thành 125 ở dòng thứ nhất nhưng quên dòng thứ hai và thứ ba, nên một phim có hai thời lượng. Đây là bất thường:

A. Sửa (cập nhật)  
B. Chèn  
C. Mất mát khi kết nối  
D. Xóa  

**Câu 29.** Ba thành phần cốt lõi của mô hình thực thể – liên kết (ER) là:

A. Tập thực thể, thuộc tính, mối liên kết  
B. Cấu trúc, thao tác, ràng buộc  
C. Lược đồ, thể hiện, ánh xạ  
D. Bảng, khóa chính, khóa ngoại  

**Câu 30.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → BC, CD → E}. Phân rã R thành R1(A, B, C), R2(C, D, E) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 31.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {AB → E, BD → G, A → C, C → D}. Bao đóng {A, D}⁺ là:

A. {A, C, D}  
B. {A, B, C, D, E, G}  
C. {A, C}  
D. {A, C, D, E}  

**Câu 32.** ENROLL(SID, CID, Semester, Grade). Đặt A = π_{SID}(σ_{CID='C001'}(ENROLL)), B = π_{SID}(σ_{CID='C002'}(ENROLL)).
Lấy SID của sinh viên đăng ký **ĐÚNG MỘT** trong hai môn 'C001', 'C002'.

A. `(A ∪ B) − (A ∩ B)`  
B. `(A ∪ B) ∩ (A ∩ B)`  
C. `A ∪ B`  
D. `A − B`  

**Câu 33.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → A, BD → E}. R có bao nhiêu khóa ứng viên?

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 34.** BOOK(BookID, Title, Genre); BORROW(RID, BookID, BorrowDate), BookID tham chiếu BOOK.
Lấy BookID của các sách **CHƯA TỪNG** được mượn.

A. `π_{BookID}(BOOK ⋈ BORROW) − π_{BookID}(BORROW)`  
B. `π_{BookID}(σ_{BorrowDate IS NULL}(BORROW))`  
C. `π_{BookID}(BOOK) − π_{BookID}(BORROW)`  
D. `π_{BookID}(BORROW) − π_{BookID}(BOOK)`  

**Câu 35.** CSDL quản lý sinh viên lưu ngày sinh và điểm thi từng môn. Giá trị nào là **dữ liệu dẫn xuất**?

A. Mã sinh viên  
B. Điểm trung bình tích lũy  
C. Điểm thi môn Cơ sở dữ liệu  
D. Ngày sinh  

**Câu 36.** Câu nào sau đây **bị lỗi**?

A. `SELECT HoTen, Luong * 12 AS LuongNam FROM NhanVien WHERE LuongNam > 15000`  
B. `SELECT HoTen, Luong * 12 AS LuongNam FROM NhanVien ORDER BY LuongNam DESC`  
C. `SELECT HoTen AS Ten FROM NhanVien ORDER BY Ten`  
D. `SELECT HoTen, Luong * 12 AS LuongNam FROM NhanVien WHERE Luong * 12 > 15000`  

**Câu 37.** Cho DonHang(MaDH, SanPham, SoLuong, TrangThai). Tính tổng số lượng của từng sản phẩm có trạng thái 'Da Giao', chỉ hiện sản phẩm có tổng trên 100. Câu đúng là:

A. `SELECT SanPham, SUM(SoLuong) FROM DonHang GROUP BY SanPham HAVING TrangThai = 'Da Giao' AND SUM(SoLuong) > 100`  
B. `SELECT SanPham, SUM(SoLuong) FROM DonHang WHERE TrangThai = 'Da Giao' AND SUM(SoLuong) > 100 GROUP BY SanPham`  
C. `SELECT SanPham, SUM(SoLuong) FROM DonHang WHERE TrangThai = 'Da Giao' GROUP BY SanPham HAVING SUM(SoLuong) > 100`  
D. `SELECT SanPham, SUM(SoLuong) FROM DonHang GROUP BY SanPham HAVING SUM(SoLuong) > 100`  

**Câu 38.** Cho hai bảng:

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
SELECT P.MaPB, N.MaNV
FROM PhongBan P LEFT JOIN NhanVien N ON P.MaPB = N.MaPB AND N.Luong > 1300
```

A. 2  
B. 3  
C. 4  
D. 6  

**Câu 39.** READER(RID, RName, Faculty): độc giả. BOOK(BookID, Title, Genre): sách. BORROW(RID, BookID, BorrowDate): lượt mượn; RID tham chiếu READER, BookID tham chiếu BOOK.
Lấy RName của độc giả khoa 'ATTT' đã từng mượn sách thể loại 'Database'.

A. `π_{RName, Genre}(σ_{Faculty='ATTT'}(READER) ⋈ BORROW ⋈ σ_{Genre='Database'}(BOOK))`  
B. `π_{RName}(σ_{Faculty='ATTT'}(READER) × σ_{Genre='Database'}(BOOK))`  
C. `π_{RName}(σ_{Faculty='ATTT' ∨ Genre='Database'}(READER ⋈ BORROW ⋈ BOOK))`  
D. `π_{RName}(σ_{Faculty='ATTT'}(READER) ⋈ BORROW ⋈ σ_{Genre='Database'}(BOOK))`  

**Câu 40.** ERD: SUPPLIER(SID, Name) — SUPPLY (M:N, thuộc tính Price) — PART(PID, PName). Ánh xạ liên kết SUPPLY đúng là:

A. PART(PID PK, PName, SID FK→SUPPLIER, Price)  
B. SUPPLY(SID FK→SUPPLIER, PID FK→PART, Price, PK(SID))  
C. SUPPLY(SID FK→SUPPLIER, PID FK→PART, Price, PK(SID, PID, Price))  
D. SUPPLY(SID FK→SUPPLIER, PID FK→PART, Price, PK(SID, PID))  
