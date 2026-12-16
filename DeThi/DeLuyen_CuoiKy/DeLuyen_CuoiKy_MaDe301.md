# Đề luyện cuối kỳ CSDL — Mã đề 301

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 301).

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

Câu nào liệt kê HoTen của nhân viên phòng 'Kinh doanh' có lương trên 1000?

A. `SELECT HoTen FROM NhanVien, PhongBan WHERE TenPB = 'Kinh doanh' AND Luong > 1000`  
B. `SELECT HoTen FROM NhanVien WHERE MaPB = 'Kinh doanh' AND Luong > 1000`  
C. `SELECT N.HoTen FROM NhanVien N JOIN PhongBan P ON N.MaPB = P.MaPB WHERE P.TenPB = 'Kinh doanh' AND N.Luong > 1000`  
D. `SELECT N.HoTen FROM NhanVien N JOIN PhongBan P ON N.MaPB = P.MaPB WHERE P.TenPB = 'Kinh doanh' OR N.Luong > 1000`  

**Câu 2.** Thứ tự thực hiện (logic) các mệnh đề của câu `SELECT DISTINCT … FROM … WHERE … ORDER BY …` là:

A. FROM → WHERE → ORDER BY → SELECT → DISTINCT  
B. SELECT → FROM → WHERE → DISTINCT → ORDER BY  
C. FROM → WHERE → SELECT → DISTINCT → ORDER BY  
D. FROM → SELECT → WHERE → ORDER BY → DISTINCT  

**Câu 3.** "Mỗi sinh viên phải đăng ký ít nhất một môn học và có thể đăng ký nhiều môn. Mỗi môn học có thể có nhiều sinh viên đăng ký, nhưng cũng có thể chưa có sinh viên nào." Liên kết ĐĂNG KÝ giữa SINH VIÊN và MÔN HỌC là:

A. M:N; MÔN HỌC tham gia toàn bộ, SINH VIÊN tham gia một phần  
B. M:N; cả hai tham gia toàn bộ  
C. 1:N; SINH VIÊN tham gia toàn bộ, MÔN HỌC tham gia một phần  
D. M:N; SINH VIÊN tham gia toàn bộ, MÔN HỌC tham gia một phần  

**Câu 4.** Có khóa ngoại Sells(beer) → Beers(name), không khai báo chính sách. Phát biểu nào **đúng**?

A. Hai kiểu vi phạm đều được chọn chính sách CASCADE/SET NULL như nhau  
B. Xóa ở Beers luôn được phép, các bộ Sells liên quan tự đổi thành NULL  
C. Chèn vào Sells một loại bia không có trong Beers luôn bị từ chối; xóa một loại bia đang được Sells tham chiếu thì xử lý theo chính sách đã chọn (mặc định là từ chối)  
D. Chèn vào Sells một loại bia không có trong Beers thì Beers tự thêm loại bia đó  

**Câu 5.** Trong ERD, thuộc tính đa trị được biểu diễn bằng:

A. Hình elip đôi  
B. Hình elip nét đứt  
C. Hình thoi  
D. Hình elip có tên gạch chân  

**Câu 6.** T1: `UPDATE acc SET bal = 900 WHERE id = 1` (chưa COMMIT). T2 đọc bal của id = 1 được 900. Sau đó T1 `ROLLBACK`, bal trở lại 100. Hiện tượng T2 gặp là:

A. Đọc không lặp lại (non-repeatable read)  
B. Hàng ảo (phantom read)  
C. Mất cập nhật (lost update)  
D. Đọc bẩn (dirty read)  

**Câu 7.** Chức năng nào sau đây **KHÔNG** nằm trong năm chức năng quan trọng của một hệ quản trị CSDL?

A. Kiểm soát truy nhập dữ liệu của nhiều người dùng cùng lúc  
B. Cho phép truy vấn, thay đổi, cập nhật dữ liệu  
C. Cho phép tạo CSDL mới và xác định lược đồ  
D. Thiết kế giao diện đồ họa cho người dùng cuối  

**Câu 8.** STUDENT(SID, Name, Major, GPA): thông tin sinh viên. CLUB(ClubID, ClubName): thông tin câu lạc bộ. MEMBER(SID, ClubID): sinh viên tham gia câu lạc bộ; SID tham chiếu tới SID của STUDENT, ClubID tham chiếu tới ClubID của CLUB.
Lấy Name của sinh viên có GPA ≥ 3.5 tham gia câu lạc bộ có ClubName = 'AI'.

A. `π_{Name}(σ_{GPA≥3.5 ∧ ClubName='AI'}(STUDENT) ⋈ MEMBER ⋈ CLUB)`  
B. `π_{Name}(σ_{GPA≥3.5}(STUDENT) ⋈ MEMBER ⋈ σ_{ClubName='AI'}(CLUB))`  
C. `σ_{GPA≥3.5}(π_{Name}(STUDENT ⋈ MEMBER ⋈ σ_{ClubName='AI'}(CLUB)))`  
D. `π_{Name}(σ_{GPA≥3.5}(STUDENT) ⋈ σ_{ClubName='AI'}(CLUB))`  

**Câu 9.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {B → C, CD → B}. Phân rã R thành R1(B, C, D), R2(A, B, D) có tính chất nào?

A. Không mất mát và bảo toàn phụ thuộc  
B. Không mất mát nhưng không bảo toàn phụ thuộc  
C. Mất mát nhưng bảo toàn phụ thuộc  
D. Mất mát và không bảo toàn phụ thuộc  

**Câu 10.** Cho lược đồ quan hệ R(A, B, C, D, E, G) với tập phụ thuộc hàm F = {AB → C, C → D, D → E, BE → G}. Bao đóng {A, B}⁺ là:

A. {A, B, C, D, E, G}  
B. {A, B, C, D, E}  
C. {A, B, C}  
D. {A, B}  

**Câu 11.** Trong kiến trúc 3 mức, mức nào mô tả **toàn bộ** cấu trúc logic của CSDL cho cả tổ chức (thực thể, thuộc tính, mối quan hệ, ràng buộc toàn vẹn) và hoàn toàn độc lập với cách lưu trữ vật lý?

A. Mức ngoài  
B. Mức khái niệm  
C. Mức vật lý  
D. Mức trong  

**Câu 12.** Theo chuẩn SQL-92, mức cô lập **thấp nhất** ngăn được hiện tượng đọc không lặp lại là:

A. Serializable  
B. Read Committed  
C. Repeatable Read  
D. Read Uncommitted  

**Câu 13.** Hai tập thực thể SINH VIÊN và MÔN HỌC (mỗi tập có khóa và vài thuộc tính đơn trị) nối với nhau bằng liên kết ĐĂNG KÝ tỉ lệ M:N có thuộc tính Điểm. Ánh xạ sang mô hình quan hệ được bao nhiêu quan hệ?

A. 1  
B. 2  
C. 3  
D. 4  

**Câu 14.** ERD: EMPLOYEE(EID, Name) định danh thực thể yếu DEPENDENT(DepName, BirthDate), khóa bộ phận DepName. Ánh xạ DEPENDENT đúng là:

A. EMP_DEP(EID, DepName) không có khóa chính  
B. DEPENDENT(DepName PK, BirthDate)  
C. DEPENDENT(EID FK→EMPLOYEE, DepName, BirthDate, PK(EID, DepName))  
D. DEPENDENT(EID FK→EMPLOYEE, DepName, BirthDate, PK(DepName))  

**Câu 15.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → D, D → A}. Tập thuộc tính nào sau đây là một khóa ứng viên của R?

A. {B, C, D, E}  
B. {B, D}  
C. {A, C, E}  
D. {B, D, E}  

**Câu 16.** Cho bảng:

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
SELECT HoTen FROM NhanVien
WHERE Luong > (SELECT Luong FROM NhanVien WHERE HoTen = 'Bình')
```

A. An; Dũng  
B. An; Bình; Dũng; Khoa  
C. Dũng  
D. An; Dũng; Khoa  

**Câu 17.** Cho bảng:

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
SELECT MaPB, COUNT(*) FROM NhanVien GROUP BY MaPB
```

A. 3  
B. 4  
C. 5  
D. 6  

**Câu 18.** Quan hệ SinhVien có 5 thuộc tính và hiện chứa 120 bộ. Bậc (degree) và lực lượng (cardinality) của nó là:

A. Bậc 5, lực lượng 5  
B. Bậc 1, lực lượng 120  
C. Bậc 5, lực lượng 120  
D. Bậc 120, lực lượng 5  

**Câu 19.** Cho hai bảng:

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
SELECT N.MaNV, P.TenPB FROM NhanVien N JOIN PhongBan P ON N.MaPB = P.MaPB
```

A. 4  
B. 5  
C. 6  
D. 24  

**Câu 20.** Bảng Phim(title, year, length, genre, studioName, starName) lưu mỗi diễn viên của một phim trên một dòng. Xóa dòng của diễn viên Vivien Leigh làm mất luôn mọi thông tin về phim Gone With The Wind. Đây là bất thường:

A. Dư thừa đơn thuần, không phải bất thường  
B. Chèn  
C. Sửa (cập nhật)  
D. Xóa  

**Câu 21.** Phát biểu nào về cụ thể hóa và tổng quát hóa là **đúng**?

A. Hai quá trình cho ra hai ký pháp khác nhau trên ERD  
B. Cụ thể hóa đi từ trên xuống, tổng quát hóa đi từ dưới lên; cả hai cho ra cùng một ký pháp tam giác ISA  
C. Cụ thể hóa đi từ dưới lên, tổng quát hóa đi từ trên xuống  
D. Tổng quát hóa tách một tập thực thể thành các tập con có thuộc tính riêng  

**Câu 22.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, A → C, C → D, D → E}. Phụ thuộc hàm nào dư thừa trong F (bỏ đi vẫn suy ra được từ các phụ thuộc còn lại)?

A. C → D  
B. D → E  
C. AB → C  
D. A → C  

**Câu 23.** Cách phân nhóm nào **đúng** theo slide?

A. TRUNCATE thuộc DML; COMMIT thuộc DCL; GRANT thuộc DDL  
B. TRUNCATE thuộc DDL; COMMIT thuộc DML; GRANT thuộc TCL  
C. TRUNCATE thuộc DML; COMMIT thuộc TCL; GRANT thuộc DML  
D. TRUNCATE thuộc DDL; COMMIT thuộc TCL; GRANT thuộc DCL  

**Câu 24.** Siêu dữ liệu (meta-data) trong DBMS là:

A. Dữ liệu về dữ liệu: lược đồ, kiểu dữ liệu, ràng buộc, vị trí trường, thông tin chỉ mục, lưu trong từ điển dữ liệu  
B. Bản sao lưu của dữ liệu dùng khi phục hồi  
C. Dữ liệu dẫn xuất được tính từ dữ liệu gốc  
D. Dữ liệu đã được nén ở mức vật lý  

**Câu 25.** Thuộc tính phức hợp Address{Street, City, Zip} của CUSTOMER khi ánh xạ sang mô hình quan hệ nên được biểu diễn thế nào?

A. Tách thành các cột riêng Street, City, Zip trong bảng CUSTOMER, không có cột Address  
B. Một cột Address kiểu chuỗi chứa cả ba thành phần  
C. Một bảng mới CUSTOMER_ADDRESS(CustID, Address, PK(CustID, Address))  
D. Một bảng ADDRESS riêng với khóa ngoại từ CUSTOMER  

**Câu 26.** Cho một thể hiện của R(A, B, C):

| A | B | C |
|---|---|---|
| 1 | x | p |
| 1 | x | q |
| 2 | y | p |
| 3 | x | q |

Phụ thuộc hàm nào **không bị** thể hiện này bác bỏ?

A. B → A  
B. C → B  
C. A → C  
D. A → B  

**Câu 27.** Cho lược đồ quan hệ R(A, B, C) với tập phụ thuộc hàm F = {A → B, B → C}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 28.** Những phép toán nào đòi hỏi hai quan hệ phải **khả hợp** (cùng số thuộc tính, miền tương ứng giống nhau)?

A. Chọn, chiếu, đổi tên  
B. Hợp, giao, hiệu  
C. Kết tự nhiên, tích Đề-các, chiếu  
D. Chia, giao, tích Đề-các  

**Câu 29.** STUDENT(SID, Name, Major, GPA); ENROLL(SID, CID, Semester, Grade), SID tham chiếu STUDENT.
Lấy SID của sinh viên **KHÔNG** đăng ký môn nào trong học kỳ '2025_Spring' (kể cả sinh viên chưa đăng ký môn nào).

A. `π_{SID}(σ_{Semester≠'2025_Spring'}(ENROLL))`  
B. `π_{SID}(STUDENT) − π_{SID}(σ_{Semester='2025_Spring'}(ENROLL))`  
C. `π_{SID}(ENROLL) − π_{SID}(σ_{Semester='2025_Spring'}(ENROLL))`  
D. `π_{SID}(σ_{Semester='2025_Spring'}(ENROLL)) − π_{SID}(STUDENT)`  

**Câu 30.** Cho bảng:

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
SELECT * FROM NhanVien WHERE Luong > 1000 OR Luong <= 1000
```

A. 0  
B. 4  
C. 5  
D. 6  

**Câu 31.** Phát biểu nào đúng nhất về dữ liệu và thông tin?

A. Dữ liệu và thông tin là một, chỉ khác tên gọi  
B. Dữ liệu là thông tin đã qua xử lý và phân tích  
C. Thông tin là dữ liệu đã được nén để lưu trữ  
D. Dữ liệu ở dạng thô; nó trở thành thông tin khi được gán ý nghĩa và đặt vào ngữ cảnh (thêm tiêu đề, đơn vị…)  

**Câu 32.** ERD: DEPARTMENT(DeptID, DeptName) — WORKS_IN (1:N, thuộc tính SinceDate) — EMPLOYEE(EmpID, EmpName). Mỗi nhân viên thuộc **đúng một** phòng; một phòng có nhiều nhân viên. Ánh xạ đúng là:

A. DEPARTMENT(DeptID PK, DeptName, EmpID FK→EMPLOYEE); EMPLOYEE(EmpID PK, EmpName, SinceDate)  
B. DEPARTMENT(DeptID PK, DeptName); EMPLOYEE(EmpID PK, EmpName); WORKS_IN(DeptID FK, EmpID FK, SinceDate, PK(DeptID, EmpID))  
C. DEPARTMENT(DeptID PK, DeptName); EMPLOYEE(EmpID PK, EmpName, DeptID FK→DEPARTMENT, SinceDate), DeptID cho phép NULL  
D. DEPARTMENT(DeptID PK, DeptName); EMPLOYEE(EmpID PK, EmpName, DeptID FK→DEPARTMENT NOT NULL, SinceDate)  

**Câu 33.** Giao dịch chuyển 500 từ tài khoản tiết kiệm sang tài khoản thanh toán gồm: trừ tiền, cộng tiền, ghi nhật ký. Hệ thống mất điện ngay sau lệnh trừ tiền. Tính chất nào bảo đảm khi khởi động lại, lệnh trừ tiền bị hoàn tác?

A. Tính bền vững (Durability)  
B. Tính nguyên tử (Atomicity)  
C. Tính cô lập (Isolation)  
D. Tính nhất quán (Consistency)  

**Câu 34.** Ba thành phần của một mô hình dữ liệu là:

A. Cấu trúc, thao tác, ràng buộc  
B. Bảng, hàng, cột  
C. Thực thể, thuộc tính, liên kết  
D. Mức ngoài, mức khái niệm, mức trong  

**Câu 35.** Đẳng thức nào **luôn đúng** với mọi quan hệ khả hợp R, S?

A. `π_{A}(R ∩ S) = π_{A}(R) ∩ π_{A}(S)`  
B. `σ_θ(R ∪ S) = σ_θ(R) ∪ σ_θ(S)`  
C. `R − S = S − R`  
D. `π_{A}(R − S) = π_{A}(R) − π_{A}(S)`  

**Câu 36.** ENROLL(SID, CID, Semester, Grade).
Lấy SID của sinh viên đăng ký **CẢ HAI** môn 'C001' và 'C002'.

A. `π_{SID}(σ_{CID='C001'}(ENROLL)) ∩ π_{SID}(σ_{CID='C002'}(ENROLL))`  
B. `π_{SID}(σ_{CID='C001' ∨ CID='C002'}(ENROLL))`  
C. `π_{SID}(σ_{CID='C001' ∧ CID='C002'}(ENROLL))`  
D. `π_{SID}(σ_{CID='C001'}(ENROLL)) ∪ π_{SID}(σ_{CID='C002'}(ENROLL))`  

**Câu 37.** Cho hai bảng:

**PhongBan**

| MaPB | TenPB |
|---|---|
| P1 | Kỹ thuật |
| P2 | Kinh doanh |
| P3 | Nhân sự |
| P4 | Pháp chế |

**DuAn**

| MaDA | TenDA | MaPB |
|---|---|---|
| DA1 | Website | P1 |
| DA2 | App | P1 |
| DA3 | CRM | P2 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT * FROM PhongBan, DuAn
```

A. 3  
B. 4  
C. 7  
D. 12  

**Câu 38.** Cho bảng:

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
SELECT MaDH FROM DonHang D1
WHERE TongTien = (SELECT MAX(TongTien) FROM DonHang D2 WHERE D2.MaKH = D1.MaKH)
```

A. D1; D3; D6; D7  
B. D1; D3; D4; D6; D7  
C. D7  
D. D1; D3; D6  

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

Truy vấn sau (ý định: tìm nhân viên **không** quản lý ai) trả về bao nhiêu hàng?
```sql
SELECT MaNV FROM NhanVien WHERE MaNV NOT IN (SELECT MaQL FROM NhanVien)
```

A. 0  
B. 2  
C. 4  
D. 6  

**Câu 40.** Thuật toán phân rã BCNF gặp FD vi phạm X → Y trên R. Hai lược đồ con được tạo ra là:

A. R1 = {X}⁺ và R2 = R − {X}⁺  
B. R1 = X và R2 = R − X  
C. R1 = {X}⁺ và R2 = X ∪ (R − {X}⁺)  
D. R1 = X ∪ Y và R2 = R − Y  
