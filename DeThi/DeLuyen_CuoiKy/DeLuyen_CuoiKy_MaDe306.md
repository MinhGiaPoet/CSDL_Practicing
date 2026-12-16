# Đề luyện cuối kỳ CSDL — Mã đề 306

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 306).

Số câu theo giai đoạn (CT3): A 5 · B 4 · C 4 · D 5 · E 4 · F 5 · G 4 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Chạy trên **MySQL**, hàng đầu tiên của `SELECT MaNV FROM NhanVien ORDER BY Luong ASC` là:

A. NV04  
B. Không xác định được vì MySQL báo lỗi khi sắp xếp cột có NULL  
C. NV03  
D. NV05  

**Câu 2.** Bảng CHILD có khóa ngoại trỏ đến bảng PARENT. Phát biểu nào **đúng**?

A. Khóa ngoại trong CHILD không được nhận giá trị NULL  
B. Mỗi giá trị khóa ngoại khác NULL trong CHILD phải tồn tại trong khóa được tham chiếu của PARENT  
C. Mỗi giá trị khóa chính trong PARENT phải xuất hiện ít nhất một lần trong CHILD  
D. Khóa ngoại phải là khóa chính của CHILD  

**Câu 3.** Mô hình hóa khoản vay thành **liên kết** giữa KHÁCH HÀNG và CHI NHÁNH (thuộc tính loan-number, amount) sẽ hỏng khi nào, và vì sao?

A. Khi một chi nhánh có nhiều khoản vay  
B. Khi nhiều khách hàng cùng đứng tên một khoản vay: phải lặp loan-number, amount ở nhiều liên kết, gây dư thừa và nguy cơ không nhất quán  
C. Khi khoản vay có số tiền quá lớn  
D. Không bao giờ hỏng, hai cách là tương đương  

**Câu 4.** PC(Model, Speed, RAM, HDD, Price). Ràng buộc "một PC có tốc độ dưới 3.00 thì không được bán với giá trên $800" được viết là:

A. `σ_{Speed<3.00 ∧ Price>800}(PC) = ∅`  
B. `σ_{Speed≥3.00 ∧ Price>800}(PC) = ∅`  
C. `σ_{Speed<3.00 ∨ Price>800}(PC) = ∅`  
D. `σ_{Speed<3.00 ∧ Price≤800}(PC) = ∅`  

**Câu 5.** Phát biểu nào về khóa ngoại là **đúng**?

A. Khóa ngoại phải trùng tên với cột được tham chiếu  
B. Cột được tham chiếu phải là PRIMARY KEY hoặc UNIQUE; giá trị khóa ngoại được phép NULL (trừ khi khai báo NOT NULL)  
C. Khóa ngoại không bao giờ được NULL  
D. Cột được tham chiếu có thể là cột bất kỳ, kể cả có giá trị trùng  

**Câu 6.** Cho các bảng:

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
SELECT MaNV FROM NhanVien
WHERE Luong > ALL (SELECT Luong FROM NhanVien WHERE MaPB = 'P4')
```

A. 0  
B. 1  
C. 5  
D. 6  

**Câu 7.** Phát biểu nào về các phép toán tập hợp trong SQL là **SAI**?

A. Tên cột của kết quả lấy từ truy vấn đầu tiên  
B. UNION, INTERSECT, EXCEPT mặc định loại bỏ hàng trùng; thêm ALL để giữ lại  
C. EXCEPT có tính giao hoán: R EXCEPT S cho cùng kết quả với S EXCEPT R  
D. Hai vế phải có cùng số cột, các cột tương ứng có kiểu tương thích  

**Câu 8.** "Mỗi sinh viên học nhiều lớp, mỗi lớp có nhiều sinh viên nhưng chỉ do một giáo viên dạy; một giáo viên có thể dạy nhiều lớp." Tỉ lệ lực lượng của liên kết DẠY giữa GIÁO VIÊN và LỚP là:

A. M:N  
B. 1:N (một giáo viên – nhiều lớp)  
C. N:1 (nhiều giáo viên – một lớp)  
D. 1:1  

**Câu 9.** Thuật toán tổng hợp 3NF (mỗi nhóm FD cùng vế trái của phủ tối thiểu thành một lược đồ, thêm một lược đồ chứa khóa nếu chưa có) bảo đảm:

A. Cả kết nối không mất mát và bảo toàn phụ thuộc  
B. Chỉ bảo toàn phụ thuộc  
C. Chỉ kết nối không mất mát  
D. Mọi lược đồ con đạt BCNF  

**Câu 10.** INSTRUCTOR(IID, IName, Office); TEACH(IID, CID, Semester), IID tham chiếu INSTRUCTOR.
Lấy IID của các giảng viên **KHÔNG** dạy môn nào trong học kỳ '2025_Fall'.

A. `π_{IID}(INSTRUCTOR) ∩ π_{IID}(σ_{Semester='2025_Fall'}(TEACH))`  
B. `π_{IID}(TEACH) − π_{IID}(σ_{Semester='2025_Fall'}(TEACH))`  
C. `π_{IID}(σ_{Semester≠'2025_Fall'}(TEACH))`  
D. `π_{IID}(INSTRUCTOR) − π_{IID}(σ_{Semester='2025_Fall'}(TEACH))`  

**Câu 11.** Bảng bốn mức cô lập của chuẩn SQL-92 mô tả:

A. Mức tối đa, hệ quản trị không được chặt hơn  
B. Chỉ áp dụng cho Oracle  
C. Mức bảo đảm tối thiểu; hệ quản trị được phép chặt hơn (PostgreSQL không bao giờ cho đọc bẩn, Repeatable Read của nó ngăn luôn hàng ảo)  
D. Hành vi chính xác của mọi hệ quản trị  

**Câu 12.** **Tính độc lập dữ liệu logic** nghĩa là:

A. Mỗi người dùng giữ một bản sao dữ liệu riêng, độc lập với người khác  
B. Có thể sửa lược đồ trong (cấu trúc tệp, chỉ mục) mà không ảnh hưởng tới lược đồ khái niệm  
C. Dữ liệu được lưu độc lập với hệ quản trị CSDL, chép sang hệ khác vẫn chạy  
D. Có thể sửa lược đồ khái niệm (ví dụ thêm một thuộc tính) mà không phải sửa các lược đồ ngoài và chương trình không dùng tới phần thay đổi  

**Câu 13.** Cho lược đồ quan hệ SinhVien(MaSV, HoTen, MaLop, TenLop) với tập phụ thuộc hàm F = {MaSV → HoTen, MaLop; MaLop → TenLop}. Dạng chuẩn cao nhất mà SinhVien đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 14.** Nhân viên giao dịch ngân hàng dùng phần mềm có sẵn form và menu, không biết SQL, lặp lại cùng một tác vụ mỗi ngày. Họ thuộc nhóm:

A. Người quản trị CSDL  
B. Người dùng chuyên sâu (sophisticated user)  
C. Người dùng phổ thông (naive user)  
D. Người phát triển ứng dụng  

**Câu 15.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, C → D}. Phân rã R thành R1(A, B, C), R2(A, D) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 16.** Lệnh thêm một cột vào bảng thuộc nhóm thao tác nào mà DBMS tiếp nhận, và thường do ai thực hiện?

A. Thao tác dữ liệu (DML), do lập trình viên thực hiện  
B. Truy vấn dữ liệu (DQL), qua truy vấn tùy biến  
C. Định nghĩa dữ liệu (DDL), thường chỉ dành cho người quản trị CSDL  
D. Thao tác dữ liệu (DML), do người dùng cuối thực hiện qua ứng dụng  

**Câu 17.** bal ban đầu 100. T1 và T2 cùng `SELECT bal` được 100; T1 ghi `UPDATE lu SET bal = 150` (100 + 50) rồi COMMIT; T2 ghi `UPDATE lu SET bal = 120` (100 + 20) rồi COMMIT. Giá trị cuối và tên hiện tượng là:

A. 170; không có hiện tượng gì  
B. 120; mất cập nhật (lost update)  
C. 150; đọc bẩn  
D. 120; đọc không lặp lại  

**Câu 18.** "Nếu job_type = 'Instructor' thì PERSON đó thuộc INSTRUCTOR; nếu job_type = 'Student' thì thuộc STUDENT." Đây là loại ràng buộc điều kiện thành viên nào?

A. Theo mệnh đề xác định (condition-defined), cụ thể là theo thuộc tính (attribute-defined)  
B. Do người dùng xác định (user-defined)  
C. Ràng buộc giao nhau  
D. Ràng buộc toàn bộ  

**Câu 19.** Cách viết nào **không** phải cú pháp giao dịch của hệ quản trị nào trong bài?

A. `OPEN TRANSACTION … CLOSE TRANSACTION`  
B. `SAVE TRANSACTION SP1 … ROLLBACK TRANSACTION SP1` (điểm lưu trong SQL Server)  
C. `START TRANSACTION; … COMMIT;` (chuẩn SQL, MySQL, PostgreSQL)  
D. `BEGIN TRANSACTION … COMMIT TRANSACTION` (SQL Server)  

**Câu 20.** Vì sao liên kết M:N **không** thể ánh xạ bằng cách thêm một khóa ngoại vào một trong hai bảng như liên kết 1:N?

A. Vì khóa ngoại không được tham chiếu tới bảng có khóa chính  
B. Vì liên kết M:N không có thuộc tính riêng  
C. Vì mỗi ô chỉ chứa được một giá trị nguyên tố, mà mỗi thực thể ở cả hai phía đều có thể liên kết với nhiều thực thể phía kia  
D. Vì hệ quản trị không cho phép hai khóa ngoại trong một bảng  

**Câu 21.** THÂN NHÂN (TenThanNhan, GioiTinh, QuanHe) là thực thể yếu, được định danh bởi NHÂN VIÊN (MaNV, …) qua liên kết PHỤ THUỘC. Hai nhân viên khác nhau có thể có thân nhân trùng tên. Khóa của THÂN NHÂN là:

A. (MaNV, TenThanNhan)  
B. TenThanNhan  
C. MaNV  
D. (TenThanNhan, QuanHe)  

**Câu 22.** ENROLL(SID, CID, Semester, Grade).
Lấy SID của sinh viên đăng ký **ÍT NHẤT HAI** môn khác nhau.

A. `π_{E1.SID}(ρ_{E1}(ENROLL) ⋈_{E1.SID=E2.SID} ρ_{E2}(ENROLL))`  
B. `π_{SID}(ENROLL)`  
C. `π_{E1.SID}(ρ_{E1}(ENROLL) ⋈_{E1.SID=E2.SID ∧ E1.CID≠E2.CID} ρ_{E2}(ENROLL))`  
D. `π_{E1.SID}(ρ_{E1}(ENROLL) ⋈_{E1.SID=E2.SID ∧ E1.CID=E2.CID} ρ_{E2}(ENROLL))`  

**Câu 23.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {AB → C, C → D, D → E, E → G, G → A}. Tập thuộc tính nào sau đây là một khóa ứng viên của R?

A. {A, B, E}  
B. {C}  
C. {A, C, G}  
D. {B, E}  

**Câu 24.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → D, D → E, C → A}. Phụ thuộc hàm nào sau đây **KHÔNG** suy ra được từ F?

A. BC → D  
B. AB → E  
C. BD → C  
D. BC → E  

**Câu 25.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {AD → B, B → D, BG → E, E → DG}. Bao đóng {A, E}⁺ là:

A. {A, B, D, E, G}  
B. {A, B, C, D, E, G}  
C. {A, D, E, G}  
D. {A, B, D, E}  

**Câu 26.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, AC → D, D → E, A → E}. Phụ thuộc hàm nào dư thừa trong F (bỏ đi vẫn suy ra được từ các phụ thuộc còn lại)?

A. A → E  
B. AC → D  
C. B → C  
D. D → E  

**Câu 27.** Bảng R(A, B) chỉ có một dòng (NULL, NULL). Kết quả của `SELECT A, COUNT(B) FROM R GROUP BY A` là:

A. Một dòng (NULL, 1)  
B. Không có dòng nào  
C. Một dòng (NULL, 0)  
D. Một dòng (NULL, NULL)  

**Câu 28.** Cho các bảng:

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

Tìm tên khách hàng ở 'Hà Nội' có **tổng** giá trị đơn hàng trên 600 **và** có từ 2 đơn trở lên. Câu đúng là:

A. `SELECT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH WHERE K.ThanhPho = 'Hà Nội' GROUP BY K.MaKH, K.TenKH HAVING SUM(D.TongTien) > 600 AND COUNT(*) >= 2`  
B. `SELECT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH WHERE K.ThanhPho = 'Hà Nội' GROUP BY K.MaKH, K.TenKH HAVING SUM(D.TongTien) > 600 AND COUNT(D.TongTien) >= 2`  
C. `SELECT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH GROUP BY K.MaKH, K.TenKH HAVING SUM(D.TongTien) > 600 AND COUNT(*) >= 2`  
D. `SELECT K.TenKH FROM KhachHang K JOIN DonHang D ON K.MaKH = D.MaKH WHERE K.ThanhPho = 'Hà Nội' GROUP BY K.MaKH, K.TenKH HAVING SUM(D.TongTien) > 600 OR COUNT(*) >= 2`  

**Câu 29.** Phương án ánh xạ lớp cha/lớp con "chỉ tạo quan hệ cho các lớp con, mỗi lớp con chứa cả thuộc tính của lớp cha" (cách B ở slide 05 tr.45) dùng được khi nào?

A. Khi cụ thể hóa là một phần  
B. Trong mọi trường hợp  
C. Khi các lớp con giao nhau  
D. Chỉ khi cụ thể hóa là toàn bộ và các lớp con rời nhau  

**Câu 30.** Hai bảng NhanVien(MaNV, HoTen, Luong, MaPB, MaQL) và DuAn(MaDA, TenDA, MaPB). Câu `SELECT * FROM NhanVien NATURAL JOIN DuAn` ghép các hàng theo điều kiện nào?

A. Theo bảng ThamGia, tức nhân viên ghép với dự án mình tham gia  
B. NhanVien.MaNV = DuAn.MaDA  
C. Không có điều kiện, ra tích Đề-các  
D. NhanVien.MaPB = DuAn.MaPB (cột trùng tên duy nhất), tức nhân viên ghép với các dự án của phòng mình  

**Câu 31.** `BEGIN; TRUNCATE t; ROLLBACK;` — dữ liệu của t có quay lại không?

A. Có trên PostgreSQL và SQL Server; không trên Oracle và MySQL/InnoDB (DDL gây commit ngầm)  
B. Không, trên mọi hệ quản trị TRUNCATE đều không hoàn tác được  
C. Có trên MySQL, không trên PostgreSQL  
D. Có, trên mọi hệ quản trị  

**Câu 32.** Nếu so với lập trình, quan hệ giữa lược đồ và thể hiện giống như:

A. Lược đồ là chương trình, thể hiện là trình biên dịch  
B. Lược đồ là khai báo biến, thể hiện là giá trị của biến tại một thời điểm  
C. Lược đồ là giá trị của biến, thể hiện là khai báo biến  
D. Lược đồ và thể hiện đều là giá trị của biến  

**Câu 33.** "Single Point of Failure" (điểm yếu tập trung) trong bối cảnh nhược điểm của DBMS là:

A. Mỗi bảng chỉ có một khóa chính  
B. Một giao dịch lỗi làm hỏng toàn bộ CSDL vĩnh viễn  
C. Dữ liệu được quản lý tập trung nên nếu DBMS hoặc máy chủ CSDL gặp sự cố nghiêm trọng, mọi ứng dụng liên quan đều ngưng trệ  
D. Chỉ một người dùng được truy cập tại một thời điểm  

**Câu 34.** Theo phát biểu hiện đại, R đạt 3NF khi với mọi phụ thuộc hàm không tầm thường X → A trên R:

A. X là tập con thực sự của một khóa  
B. X là siêu khóa của R  
C. A là thuộc tính khóa  
D. X là siêu khóa của R hoặc A là thuộc tính khóa  

**Câu 35.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, BC → E, DE → A}. Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?

A. R1(A, B), R2(B, C, E), R3(C, D)  
B. R1(A, B), R2(A, D, E), R3(C, D, E)  
C. R1(A, B, C), R2(C, D, E)  
D. R1(A, B), R2(A, C, D, E)  

**Câu 36.** COURSE(CID, Title, Dept, Credits) (giả sử Title là duy nhất); PREREQ(CID, PreCID): môn PreCID là môn tiên quyết của môn CID, cả hai tham chiếu CID của COURSE.
Lấy Title của các môn là môn tiên quyết của môn có Title = 'Database'.

A. `π_{C1.Title}(σ_{C1.Title='Database'}(ρ_{C1}(COURSE)) ⋈_{C1.CID=PREREQ.CID} PREREQ ⋈_{PREREQ.PreCID=C2.CID} ρ_{C2}(COURSE))`  
B. `π_{C2.Title}(σ_{C1.Title='Database'}(ρ_{C1}(COURSE)) ⋈_{C1.CID=PREREQ.CID} PREREQ ⋈_{PREREQ.PreCID=C2.CID} ρ_{C2}(COURSE))`  
C. `π_{C2.Title}(σ_{C1.Title='Database'}(ρ_{C1}(COURSE)) ⋈_{C1.CID=PREREQ.PreCID} PREREQ ⋈_{PREREQ.CID=C2.CID} ρ_{C2}(COURSE))`  
D. `π_{Title}(σ_{Title='Database'}(COURSE) ⋈ PREREQ)`  

**Câu 37.** BOOK(BookID, Title, Genre); BORROW(RID, BookID, BorrowDate).
Lấy RID của độc giả đã mượn **tất cả** các sách thể loại 'Database'.

A. `π_{RID}(BORROW ⋈ σ_{Genre='Database'}(BOOK))`  
B. `π_{RID,BookID}(BORROW) ÷ π_{BookID}(σ_{Genre='Database'}(BOOK))`  
C. `π_{RID,BookID}(BORROW) ÷ π_{Genre}(σ_{Genre='Database'}(BOOK))`  
D. `BORROW ÷ π_{BookID}(σ_{Genre='Database'}(BOOK))`  

**Câu 38.** COMPANY(CompID) định danh thực thể yếu EMPLOYEE (khóa bộ phận EmpID); EMPLOYEE định danh thực thể yếu DEPENDENT (khóa bộ phận DepName). Ánh xạ DEPENDENT đúng là:

A. DEPENDENT(CompID FK→COMPANY, DepName, PK(CompID, DepName))  
B. DEPENDENT(EmpID FK→EMPLOYEE, DepName, PK(EmpID, DepName))  
C. DEPENDENT(DepName PK, EmpID FK→EMPLOYEE)  
D. DEPENDENT(CompID, EmpID, DepName, FK(CompID, EmpID)→EMPLOYEE, PK(CompID, EmpID, DepName))  

**Câu 39.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Giá trị trả về của truy vấn sau là:
```sql
SELECT MAX(tb) FROM (SELECT MaPB, AVG(Luong) AS tb FROM NhanVien GROUP BY MaPB) AS g
```

A. 2000  
B. 1360  
C. 1350  
D. 1500  

**Câu 40.** Với x là NULL, biểu thức nào cho kết quả **TRUE**?

A. `x <> 5 OR x = 5`  
B. `x = NULL`  
C. `NOT (x = 5)`  
D. `x IS NULL`  
