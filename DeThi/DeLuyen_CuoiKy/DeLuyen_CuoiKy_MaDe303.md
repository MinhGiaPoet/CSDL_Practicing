# Đề luyện cuối kỳ CSDL — Mã đề 303

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 303).

Số câu theo giai đoạn (CT3): A 5 · B 4 · C 4 · D 5 · E 4 · F 5 · G 4 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** NhanVien(MaPB) là khóa ngoại tham chiếu PhongBan(MaPB) với **ON DELETE SET NULL**. Xóa phòng P1 (đang có hai nhân viên NV01, NV02) thì:

A. P1 bị xóa cùng NV01, NV02  
B. P1 bị xóa; MaPB của NV01, NV02 vẫn là 'P1'  
C. Lệnh bị từ chối vì còn nhân viên thuộc P1  
D. P1 bị xóa; MaPB của NV01, NV02 thành NULL  

**Câu 2.** Khi nào nên mô hình hóa ĐIỆN THOẠI thành một tập thực thể riêng thay vì một thuộc tính của NHÂN VIÊN?

A. Khi mỗi nhân viên có đúng một số điện thoại và không cần thông tin gì thêm  
B. Khi số điện thoại có 10 chữ số  
C. Khi máy điện thoại có thuộc tính riêng cần lưu (vị trí, hãng, số sê-ri), một nhân viên dùng nhiều máy, hoặc máy tồn tại độc lập với nhân viên  
D. Không bao giờ: điện thoại luôn là thuộc tính  

**Câu 3.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Hàng **thứ ba** trong kết quả của truy vấn sau là:
```sql
SELECT MaNV FROM NhanVien WHERE Luong IS NOT NULL ORDER BY Luong DESC, HoTen ASC
```

A. NV01  
B. NV05  
C. NV02  
D. NV06  

**Câu 4.** Cho hai bảng:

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

Kết quả của truy vấn sau là:
```sql
SELECT P.TenPB FROM PhongBan P LEFT JOIN NhanVien N ON P.MaPB = N.MaPB WHERE N.MaNV IS NULL
```

A. Kỹ thuật; Kinh doanh; Nhân sự  
B. Pháp chế  
C. Nhân sự; Pháp chế  
D. (rỗng)  

**Câu 5.** ERD: PERSON(PID, Name, DOB) với hai lớp con STUDENT(Major) và TEACHER(Salary), **giao nhau** (một người có thể vừa là sinh viên vừa là giáo viên). Ánh xạ đúng là:

A. PERSON(PID PK, Name, DOB); STUDENT(SID PK, Major); TEACHER(TID PK, Salary)  
B. STUDENT(PID PK, Name, DOB, Major); TEACHER(PID PK, Name, DOB, Salary), không có bảng PERSON  
C. PERSON(PID PK, Name, DOB, Type) với Type ∈ {'S', 'T'}, Major, Salary trong cùng bảng  
D. PERSON(PID PK, Name, DOB); STUDENT(PID PK/FK→PERSON, Major); TEACHER(PID PK/FK→PERSON, Salary)  

**Câu 6.** Cho bảng:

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
SELECT MaNV FROM NhanVien WHERE MaQL = NULL
```

A. 0  
B. 2  
C. 4  
D. 6  

**Câu 7.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, B → D}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 8.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, C → D, AD → E}. Phụ thuộc hàm nào sau đây suy ra được từ F?

A. A → E  
B. C → E  
C. B → E  
D. D → A  

**Câu 9.** INSTRUCTOR(IID, IName, Office); COURSE(CID, Title, Dept, Credits); TEACH(IID, CID, Semester), IID tham chiếu INSTRUCTOR, CID tham chiếu COURSE.
Lấy IName của giảng viên dạy ít nhất một môn có Credits ≥ 4.

A. `π_{IName}(INSTRUCTOR ⋈ TEACH ⋈ π_{Credits≥4}(COURSE))`  
B. `σ_{Credits≥4}(π_{IName}(INSTRUCTOR ⋈ TEACH ⋈ COURSE))`  
C. `π_{IName}(INSTRUCTOR ⋈ σ_{Credits≥4}(COURSE))`  
D. `π_{IName}(INSTRUCTOR ⋈ TEACH ⋈ σ_{Credits≥4}(COURSE))`  

**Câu 10.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, B → C, C → D}. Phân rã R thành R1(A, B, E), R2(A, C, D) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 11.** Trên ERD, tam giác ISA nối với tập thực thể mức cao bằng **đường đôi** có nghĩa là:

A. Tập thực thể mức thấp là thực thể yếu  
B. Mọi thực thể mức cao phải thuộc ít nhất một tập thực thể mức thấp (toàn bộ)  
C. Một thực thể mức cao có thể thuộc nhiều tập mức thấp (giao nhau)  
D. Thành viên được xác định tự động theo một thuộc tính  

**Câu 12.** Cho SanPham(MaSP, TenSP, LoaiSP, Gia). Câu nào **chạy đúng** theo chuẩn SQL?

A. `SELECT LoaiSP, AVG(Gia) FROM SanPham GROUP BY LoaiSP HAVING AVG(Gia) > 500`  
B. `SELECT Gia * 1.1 AS GiaMoi FROM SanPham WHERE GiaMoi > 1000`  
C. `SELECT LoaiSP, AVG(Gia) FROM SanPham WHERE AVG(Gia) > 500 GROUP BY LoaiSP`  
D. `SELECT TenSP, LoaiSP, MAX(Gia) FROM SanPham GROUP BY LoaiSP`  

**Câu 13.** X → A là **phụ thuộc bộ phận** (vi phạm 2NF) khi:

A. X không là siêu khóa và A là thuộc tính khóa  
B. X là siêu khóa và A là thuộc tính không khóa  
C. X là tập con thực sự của một khóa ứng viên và A là thuộc tính không khóa  
D. X là tập con của một khóa ứng viên (có thể bằng chính khóa) và A là thuộc tính không khóa  

**Câu 14.** Ở mức khái niệm, bảng nhân viên lưu (staffNo, fName, lName, DOB, salary, branchNo). Khung nhìn của phòng nhân sự hiển thị (sNo, fName, lName, age). Thuộc tính age là:

A. Một thuộc tính được lưu ở mức khái niệm nhưng bị ẩn với quản lý chi nhánh  
B. Dữ liệu dẫn xuất, được tính từ DOB khi truy vấn, không lưu ở mức khái niệm  
C. Một thuộc tính chỉ được lưu ở mức trong để tăng tốc truy vấn  
D. Khóa của khung nhìn, được ánh xạ từ staffNo  

**Câu 15.** COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade).
Lấy SID của sinh viên đã đăng ký ít nhất một môn và **CHỈ** đăng ký các môn của khoa 'CS'.

A. `π_{SID}(ENROLL ⋈ σ_{Dept≠'CS'}(COURSE)) − π_{SID}(ENROLL)`  
B. `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∩ π_{SID}(ENROLL ⋈ σ_{Dept≠'CS'}(COURSE))`  
C. `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE))`  
D. `π_{SID}(ENROLL) − π_{SID}(ENROLL ⋈ σ_{Dept≠'CS'}(COURSE))`  

**Câu 16.** ERD: COURSE(CID, Title) — HAS (1:1) — SYLLABUS(SID, Content). Mỗi đề cương thuộc đúng một môn; mỗi môn có nhiều nhất một đề cương. Cách đặt khóa ngoại đúng là:

A. COURSE_SYLLABUS(CID, SID, PK(CID, SID))  
B. SYLLABUS(SID PK, Content, CID FK→COURSE UNIQUE NOT NULL)  
C. COURSE(CID PK, Title, SID FK→SYLLABUS UNIQUE)  
D. SYLLABUS(SID PK, Content, CID FK→COURSE) không UNIQUE  

**Câu 17.** Cho bảng:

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
INTERSECT
SELECT MaSV FROM DangKy WHERE MaMH = 'MMT'
```

A. 0  
B. 2  
C. 4  
D. 6  

**Câu 18.** Sao lưu, phục hồi, phân quyền, theo dõi và tinh chỉnh hiệu năng (tuning), cài đặt CSDL ở mức vật lý là trách nhiệm của:

A. Người quản trị CSDL (DBA)  
B. Người dùng chuyên sâu  
C. Người quản trị dữ liệu (DA)  
D. Người thiết kế logic  

**Câu 19.** Mức cô lập nào ngăn được **cả ba** hiện tượng đọc bẩn, đọc không lặp lại và hàng ảo theo chuẩn SQL-92?

A. Read Committed  
B. Serializable  
C. Repeatable Read  
D. Read Uncommitted  

**Câu 20.** Lúc 08:00 bảng SinhVien có 100 bản ghi; lúc 09:00, sau khi thêm 5 sinh viên mới, bảng có 105 bản ghi. Nhận xét đúng là:

A. CSDL đã vi phạm ràng buộc vì thể hiện thay đổi  
B. Đó là hai lược đồ ngoài khác nhau  
C. Đó là hai thể hiện khác nhau của cùng một lược đồ  
D. Lược đồ đã thay đổi vì số bản ghi thay đổi  

**Câu 21.** Cho lược đồ quan hệ KetQua(MaSV, TenSV, MaMH, TenMH, Diem) với tập phụ thuộc hàm F = {MaSV → TenSV; MaMH → TenMH; MaSV, MaMH → Diem}. Tập thuộc tính nào sau đây là một khóa ứng viên của R?

A. {MaSV, TenMH, Diem}  
B. {MaSV, TenSV, MaMH}  
C. {TenSV, MaMH, Diem}  
D. {MaSV, MaMH}  

**Câu 22.** Phần phức tạp và quan trọng nhất của bộ xử lý truy vấn là:

A. Tối ưu hóa truy vấn: đánh giá nhiều chiến lược và chọn kế hoạch thực thi có chi phí thấp nhất  
B. Ghi nhật ký giao dịch  
C. Thực thi các chỉ thị qua bộ máy thực thi  
D. Phân tích cú pháp câu SQL  

**Câu 23.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AC → D, A → D, D → E}. Thuộc tính nào thừa ở vế trái của AC → D?

A. A  
B. Không có thuộc tính nào thừa  
C. Cả A và C đều thừa  
D. C  

**Câu 24.** Với R(A, B) và S(B), biểu thức nào bằng R ÷ S?

A. `π_{A}(R) − π_{A}((π_{A}(R) × S) − R)`  
B. `π_{A}(R) − π_{A}(R − (π_{A}(R) × S))`  
C. `π_{A}(R ⋈ S)`  
D. `π_{A}(R) − π_{A}((π_{A}(R) × S) ∩ R)`  

**Câu 25.** "Tổng số dư của hai tài khoản không đổi sau khi chuyển khoản" là một bất biến nghiệp vụ. Phát biểu nào **đúng**?

A. Hệ quản trị tự kiểm tra mọi bất biến nghiệp vụ khi COMMIT  
B. Không khai báo được bằng CHECK hay khóa ngoại; giao dịch là công cụ để trạng thái trung gian vi phạm bất biến không bao giờ bị nhìn thấy  
C. Khai báo bằng một ràng buộc CHECK trên bảng tài khoản là đủ  
D. Khai báo bằng khóa ngoại giữa hai tài khoản  

**Câu 26.** Liên kết định danh giữa một tập thực thể yếu và tập thực thể định danh của nó luôn là:

A. Liên kết M:1 từ thực thể yếu tới thực thể định danh, thực thể yếu tham gia toàn bộ  
B. Liên kết M:N, cả hai tham gia một phần  
C. Liên kết 1:1, cả hai tham gia toàn bộ  
D. Liên kết 1:N từ thực thể yếu tới thực thể định danh, thực thể định danh tham gia toàn bộ  

**Câu 27.** Phát biểu nào về TRUNCATE TABLE là **đúng**?

A. Chậm hơn DELETE vì ghi nhật ký từng bộ  
B. Là lệnh DML, xóa được theo điều kiện WHERE  
C. Là lệnh DDL, xóa mọi bộ nhưng giữ cấu trúc bảng và ràng buộc, không có WHERE, không kích hoạt trigger ON DELETE  
D. Xóa cả cấu trúc bảng giống DROP TABLE  

**Câu 28.** Cho các bảng:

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

Kết quả của truy vấn sau là:
```sql
SELECT HoTen FROM SinhVien
WHERE MaSV IN (SELECT MaSV FROM DangKy WHERE MaMH = 'ATTT')
```

A. Chi  
B. An; Bình; Chi  
C. Bình; Chi  
D. (rỗng)  

**Câu 29.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {A → B, C → D, AD → E, E → G, BG → C}. Bao đóng {A, C}⁺ là:

A. {A, B, C, D}  
B. {A, C, D, E, G}  
C. {A, B, C, D, E}  
D. {A, B, C, D, E, G}  

**Câu 30.** Cho bảng:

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

Giá trị của `SELECT AVG(Diem) FROM DangKy WHERE MaMH = 'ATTT'` là:

A. NULL  
B. 0  
C. 9  
D. 4.5  

**Câu 31.** T1 đọc bal của id = 1 được 100. T2 sửa bal thành 777 và COMMIT. T1 đọc lại cùng bộ đó được 777. Hiện tượng T1 gặp là:

A. Mất cập nhật  
B. Đọc không lặp lại  
C. Đọc bẩn  
D. Hàng ảo  

**Câu 32.** Sau một bước tách, để kiểm tra lược đồ con Ri đã đạt BCNF chưa, phải dùng tập phụ thuộc hàm nào?

A. Phép chiếu π_Ri(F): mọi FD suy ra từ F có cả hai vế nằm trong Ri  
B. Chỉ các FD của F có cả hai vế nằm gọn trong Ri  
C. Không cần FD nào: lược đồ con sau khi tách luôn đạt BCNF  
D. Toàn bộ F, kể cả FD có thuộc tính ngoài Ri  

**Câu 33.** Ràng buộc "không thuộc tính nào thuộc khóa chính được nhận giá trị NULL" là:

A. Ràng buộc miền giá trị  
B. Toàn vẹn tham chiếu  
C. Ràng buộc phụ thuộc hàm  
D. Toàn vẹn thực thể  

**Câu 34.** Thuật toán phân rã BCNF bảo đảm tính chất nào?

A. Không bảo đảm tính chất nào  
B. Cả kết nối không mất mát và bảo toàn phụ thuộc  
C. Chỉ kết nối không mất mát  
D. Chỉ bảo toàn phụ thuộc  

**Câu 35.** Chạy trên **MySQL**, câu sau báo lỗi. Nguyên nhân là:
```sql
SELECT MAX(tb) FROM (SELECT MaPB, AVG(Luong) AS tb FROM NhanVien GROUP BY MaPB)
```

A. MAX không dùng được với cột bí danh  
B. Không được dùng GROUP BY trong truy vấn con  
C. Bảng dẫn xuất trong FROM chưa có bí danh  
D. Không được dùng AVG trong truy vấn con  

**Câu 36.** STUDENT(SID, Name, Major, GPA) (Name có thể trùng); CLUB(ClubID, ClubName); MEMBER(SID, ClubID).
Lấy Name của sinh viên tham gia **CẢ HAI** câu lạc bộ 'AI' và 'Robotics'.

A. `π_{Name}(STUDENT ⋈ MEMBER ⋈ σ_{ClubName='AI' ∧ ClubName='Robotics'}(CLUB))`  
B. `π_{Name}(STUDENT ⋈ (π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB)) ∪ π_{SID}(MEMBER ⋈ σ_{ClubName='Robotics'}(CLUB))))`  
C. `π_{Name}(STUDENT ⋈ MEMBER ⋈ σ_{ClubName='AI'}(CLUB)) ∩ π_{Name}(STUDENT ⋈ MEMBER ⋈ σ_{ClubName='Robotics'}(CLUB))`  
D. `π_{Name}(STUDENT ⋈ (π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB)) ∩ π_{SID}(MEMBER ⋈ σ_{ClubName='Robotics'}(CLUB))))`  

**Câu 37.** "Một nhân viên giám sát một số nhân viên khác" được mô hình hóa bằng:

A. Thực thể yếu NHÂN VIÊN GIÁM SÁT  
B. Liên kết tam phân giữa ba tập thực thể  
C. Liên kết đệ quy trên NHÂN VIÊN, với hai vai trò giám sát và bị giám sát  
D. Tổng quát hóa từ NHÂN VIÊN  

**Câu 38.** Khi tạo bảng THANNHAN(MaNV, TenTN, QuanHe, PK(MaNV, TenTN)) từ thực thể yếu, ràng buộc nào **nên** khai báo cho khóa ngoại MaNV?

A. Cho phép NULL và ON DELETE SET NULL  
B. Không cần khai báo khóa ngoại  
C. UNIQUE và ON DELETE SET NULL  
D. NOT NULL và ON DELETE CASCADE  

**Câu 39.** COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade). Ràng buộc "mọi CID xuất hiện trong ENROLL phải có trong COURSE" được viết bằng đại số quan hệ là:

A. `ENROLL ⋈ COURSE = ∅`  
B. `π_{CID}(ENROLL) − π_{CID}(COURSE) = ∅`  
C. `π_{CID}(COURSE) − π_{CID}(ENROLL) = ∅`  
D. `π_{CID}(ENROLL) ∩ π_{CID}(COURSE) = ∅`  

**Câu 40.** Ưu điểm của việc dùng DBMS so với lưu dữ liệu trong các tệp rời rạc là:

A. Kiểm soát dư thừa, giữ dữ liệu nhất quán và ép tuân thủ ràng buộc toàn vẹn  
B. Chi phí bản quyền và nhân sự thấp hơn  
C. Không còn điểm yếu tập trung (single point of failure)  
D. Dễ chuyển dữ liệu sang một DBMS khác  
