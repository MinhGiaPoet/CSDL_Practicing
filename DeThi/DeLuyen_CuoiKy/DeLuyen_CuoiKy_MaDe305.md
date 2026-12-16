# Đề luyện cuối kỳ CSDL — Mã đề 305

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 305).

Số câu theo giai đoạn (CT2): A 4 · B 5 · C 4 · D 4 · E 5 · F 5 · G 4 · H 5 · I 4. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Cho bảng:

**MonHoc**

| MaMH | TenMH | SoTC |
|---|---|---|
| CSDL | Cơ sở dữ liệu | 3 |
| MMT | Mạng máy tính | 3 |
| ATTT | An toàn thông tin | 2 |
| TRR | Toán rời rạc | 4 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT MaMH FROM MonHoc WHERE MaMH LIKE '___'
```

A. 0  
B. 2  
C. 3  
D. 4  

**Câu 2.** Cho bảng:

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
SELECT MaMH FROM DangKy GROUP BY MaMH HAVING COUNT(*) > 2
```

A. (rỗng)  
B. CSDL  
C. CSDL; MMT  
D. CSDL; MMT; ATTT  

**Câu 3.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, C → D, D → A}. Tập nào sau đây là siêu khóa nhưng **không** là khóa ứng viên?

A. {A, B}  
B. {C, D}  
C. {A, C}  
D. {A, B, D}  

**Câu 4.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → D, D → E}. Phân rã nào sau đây bảo toàn phụ thuộc?

A. R1(A, B, C), R2(C, D), R3(D, E)  
B. R1(A, B), R2(B, C, D, E)  
C. R1(A, B, C), R2(C, E), R3(D, E)  
D. R1(A, B, D), R2(C, D, E)  

**Câu 5.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → C, C → D}. Phân rã nào sau đây là phân rã không mất mát (kết nối không mất mát)?

A. R1(A, B, C), R2(C, D)  
B. R1(A, C), R2(B, C, D)  
C. R1(A, B), R2(C, D)  
D. R1(A, B, D), R2(C, D)  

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
SELECT MaNV FROM NhanVien
WHERE Luong > ALL (SELECT Luong FROM NhanVien WHERE MaPB = 'P2')
```

A. 0  
B. 1  
C. 2  
D. 5  

**Câu 7.** Điểm khác nhau giữa thiết kế logic và thiết kế vật lý là:

A. Thiết kế logic quyết định chỉ mục; thiết kế vật lý xác định thực thể và mối quan hệ  
B. Thiết kế logic độc lập với DBMS; thiết kế vật lý phụ thuộc DBMS và quyết định chỉ mục, phân vùng  
C. Cả hai đều phụ thuộc chặt vào DBMS cụ thể  
D. Thiết kế vật lý làm trước, thiết kế logic làm sau  

**Câu 8.** R đạt BCNF khi với mọi phụ thuộc hàm không tầm thường X → A đúng trên R:

A. X là siêu khóa hoặc A là thuộc tính khóa  
B. X là siêu khóa của R  
C. X là khóa ứng viên của R  
D. A là thuộc tính khóa  

**Câu 9.** STUDENT(SID, Name, Major, GPA); ADVISE(SID, IID): giảng viên IID cố vấn sinh viên SID, SID tham chiếu STUDENT.
Lấy (SID, Name) của các sinh viên do giảng viên IID = 'I01' cố vấn.

A. `σ_{IID='I01'}(π_{SID, Name}(STUDENT ⋈ ADVISE))`  
B. `π_{SID, Name}(σ_{IID='I01'}(STUDENT) ⋈ ADVISE)`  
C. `π_{SID, Name}(STUDENT ⋈ σ_{IID='I01'}(ADVISE))`  
D. `π_{SID, Name}(σ_{IID='I01'}(ADVISE))`  

**Câu 10.** Cho R(A, B) và T(A, B):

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

Kết quả của `R − T` là:

A. (2, y), (3, x), (4, z), (2, w), (5, y)  
B. (1, x)  
C. (3, x), (4, z)  
D. (2, y), (3, x), (4, z)  

**Câu 11.** Trên **MySQL**, muốn lấy mọi phòng ban và mọi nhân viên (kể cả phòng không có nhân viên và nhân viên chưa có phòng), cách viết nào đúng?

A. LEFT JOIN … UNION … RIGHT JOIN (vì MySQL không hỗ trợ FULL OUTER JOIN)  
B. PhongBan, NhanVien (tích Đề-các) rồi lọc bằng WHERE P.MaPB = N.MaPB  
C. INNER JOIN … ON …  
D. FULL OUTER JOIN … ON …  

**Câu 12.** Liên kết tam phân PRESCRIBES giữa DOCTOR(DoctorID), PATIENT(PatientID), MEDICINE(MedID) có thuộc tính Dose, Date; cùng một bác sĩ có thể kê cùng thuốc cho cùng bệnh nhân vào nhiều ngày. Ánh xạ đúng là:

A. Ba bảng nối DOCTOR_PATIENT, PATIENT_MEDICINE, DOCTOR_MEDICINE  
B. PRESC(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID, PatientID, MedID))  
C. PATIENT(PatientID PK, DoctorID FK, MedID FK, Dose, Date)  
D. PRESC(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID, PatientID, MedID, Date))  

**Câu 13.** Nhận định nào đúng về mô hình phân cấp?

A. Mỗi nút dữ liệu có quan hệ bình đẳng với các nút khác như trên mạng  
B. Tải hệ thống cao do dùng nhiều tài nguyên hơn các DBMS khác  
C. Truy cập nhanh nhưng khó điều chỉnh khi thay đổi sau lần cài đặt đầu vì dữ liệu gắn chặt quan hệ cấp trên – cấp dưới  
D. Có khả năng thích ứng cao với thay đổi nghiệp vụ, bảo trì thuận tiện  

**Câu 14.** Thứ tự các mức trong kiến trúc CSDL, đi từ mức gần người dùng nhất xuống mức gần nơi lưu trữ nhất, là:

A. Mức khái niệm → mức ngoài → mức trong  
B. Mức ngoài → mức khái niệm → mức trong  
C. Mức trong → mức khái niệm → mức ngoài  
D. Mức ngoài → mức trong → mức khái niệm  

**Câu 15.** Trong ERD dùng bản số (min, max), cặp (1, N) ghi ở phía NHÂN VIÊN của liên kết THAM GIA với DỰ ÁN có nghĩa là:

A. Mỗi nhân viên tham gia đúng một dự án  
B. Mỗi dự án có ít nhất 1 và có thể nhiều nhân viên  
C. Mỗi nhân viên tham gia ít nhất 1 và có thể nhiều dự án  
D. Liên kết THAM GIA có từ 1 đến N thuộc tính  

**Câu 16.** Cho lược đồ quan hệ NV_DA(MaNV, TenNV, MaPB, TenPB, MaDA, SoGio) với tập phụ thuộc hàm F = {MaNV → TenNV, MaPB; MaPB → TenPB; MaNV, MaDA → SoGio}. Bao đóng {MaNV}⁺ là:

A. {MaNV, TenNV, TenPB}  
B. {MaNV, TenNV, MaPB}  
C. {MaNV, TenNV, MaPB, TenPB, SoGio}  
D. {MaNV, TenNV, MaPB, TenPB}  

**Câu 17.** Vẫn liên kết depositor, nhưng nay mỗi khách hàng chỉ được nộp tiền vào **nhiều nhất một** tài khoản (một tài khoản nhận tiền từ nhiều khách hàng). Lược đồ của depositor và khóa chính của nó là:

A. DEPOSITOR(customer-id, account-number, access-date), khóa chính account-number  
B. DEPOSITOR(customer-id, account-number, access-date), khóa chính (customer-id, account-number)  
C. DEPOSITOR(customer-id, account-number, access-date), khóa chính customer-id  
D. DEPOSITOR(customer-id, access-date), khóa chính customer-id  

**Câu 18.** Một liên kết n ngôi (n > 2) luôn có thể thay bằng:

A. Một tập thực thể mới E cùng n liên kết nhị phân nhiều–một từ E tới từng tập thực thể tham gia (nhưng ràng buộc gốc phải phát biểu bổ sung)  
B. n liên kết nhị phân trực tiếp giữa các cặp tập thực thể, không cần thêm tập thực thể nào  
C. Một cụ thể hóa với n tập con  
D. Một thuộc tính đa trị trên một tập thực thể bất kỳ  

**Câu 19.** Cho các bảng:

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
SELECT MaSV FROM SinhVien
EXCEPT
SELECT MaSV FROM DangKy
```

A. SV1; SV2; SV3; SV4  
B. (rỗng)  
C. SV4; SV5  
D. SV5  

**Câu 20.** Ba tiên đề Armstrong (đầy đủ và đúng đắn) là:

A. Phản xạ, tăng cường, bắc cầu  
B. Hợp, tách, bắc cầu  
C. Tăng cường, tách, tích lũy  
D. Phản xạ, hợp, bắc cầu giả  

**Câu 21.** STUDENT(SID, Name, Major, GPA) (Name có thể trùng nhau); MEMBER(SID, ClubID), SID tham chiếu STUDENT.
Lấy Name của các sinh viên **KHÔNG** tham gia câu lạc bộ nào.

A. `π_{Name}(STUDENT) − π_{Name}(STUDENT ⋈ MEMBER)`  
B. `π_{Name}(STUDENT ⋈ MEMBER)`  
C. `π_{Name}(STUDENT ⋈ (π_{SID}(STUDENT) − π_{SID}(MEMBER)))`  
D. `π_{Name}(σ_{ClubID IS NULL}(STUDENT ⋈ MEMBER))`  

**Câu 22.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → C, C → D, BD → E}. Phụ thuộc hàm nào sau đây thuộc phép chiếu π_{ABDE}(F) (tập FD suy ra từ F, cả hai vế nằm trong {A, B, D, E})?

A. D → B  
B. E → A  
C. A → E  
D. AB → E  

**Câu 23.** Sells(bar, beer, price) có PRIMARY KEY (bar, beer) và khóa ngoại beer → Beers(name) **ON DELETE SET NULL**. Điều gì xảy ra khi xóa một loại bia đang được bán?

A. Không có gì xảy ra  
B. Lỗi khi chạy: beer nằm trong khóa chính nên ngầm định NOT NULL, không gán NULL được  
C. Các bộ Sells của loại bia đó có beer = NULL  
D. Các bộ Sells của loại bia đó bị xóa  

**Câu 24.** Cấu trúc chỉ mục phổ biến nhất trong CSDL hiện đại, có hình dạng "thấp và rộng" để giảm số lần đọc đĩa, là:

A. Tệp phẳng sắp theo thứ tự nhập  
B. Danh sách liên kết  
C. Cây nhị phân tìm kiếm không cân bằng  
D. B-tree  

**Câu 25.** Tập thực thể mức thấp STUDENT (con của PERSON) kế thừa những gì?

A. Không kế thừa gì; chỉ có thuộc tính riêng  
B. Chỉ thuộc tính khóa của PERSON  
C. Mọi thuộc tính của PERSON và mọi liên kết mà PERSON tham gia  
D. Mọi thuộc tính của PERSON, nhưng không kế thừa liên kết  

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
SELECT MaNV FROM NhanVien WHERE NOT (Luong > 1000)
```

A. 1  
B. 2  
C. 3  
D. 6  

**Câu 27.** Trên ERD, khóa bộ phận (partial key) của thực thể yếu được ký hiệu bằng:

A. Hình thoi nét đôi  
B. Tên thuộc tính gạch chân nét liền  
C. Hình elip đôi  
D. Tên thuộc tính gạch chân nét đứt  

**Câu 28.** Cho lược đồ quan hệ HoaDon(MaHD, MaSP, TenSP, SoLuong, NgayLap) với tập phụ thuộc hàm F = {MaHD → NgayLap; MaSP → TenSP; MaHD, MaSP → SoLuong}. Dạng chuẩn cao nhất mà HoaDon đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 29.** ERD: DOCTOR(DID, Name) — TREATS (M:N; VisitDate, DiagnosisNote) — PATIENT(PID, Name). Một bác sĩ có thể khám **cùng** một bệnh nhân nhiều lần, mỗi lần một ngày khác nhau. Lược đồ TREATS đúng là:

A. TREATS(DID FK, PID FK, VisitDate, DiagnosisNote, PK(DID, PID))  
B. TREATS(DID FK, PID FK, VisitDate, DiagnosisNote, PK(VisitDate))  
C. PATIENT(PID PK, Name, DID FK→DOCTOR, VisitDate, DiagnosisNote)  
D. TREATS(DID FK, PID FK, VisitDate, DiagnosisNote, PK(DID, PID, VisitDate))  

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

Kết quả của truy vấn sau (phòng P4 không có nhân viên) là:
```sql
SELECT COUNT(*), SUM(Luong) FROM NhanVien WHERE MaPB = 'P4'
```

A. (NULL, NULL)  
B. (0, NULL)  
C. Không có hàng nào  
D. (0, 0)  

**Câu 31.** R(A, B) = {(a1, b1), (a1, b2), (a2, b1), (a3, b1), (a3, b2), (a3, b3)}; S(B) = {(b1), (b2)}. R ÷ S bằng:

A. {(a1), (a3)}  
B. {(a1), (a2), (a3)}  
C. {(a2)}  
D. {(a3)}  

**Câu 32.** Vì sao câu `SELECT LoaiSP, AVG(Gia) FROM SanPham WHERE AVG(Gia) > 500 GROUP BY LoaiSP` bị lỗi?

A. Vì SELECT có hàm tổng hợp thì không được có GROUP BY  
B. WHERE lọc từng dòng trước khi chia nhóm, lúc đó chưa có giá trị trung bình nên không dùng được hàm tổng hợp; phải chuyển điều kiện sang HAVING  
C. Vì AVG chỉ dùng được với cột kiểu chuỗi  
D. Vì GROUP BY phải đứng trước WHERE  

**Câu 33.** MARKET(MarketID, Name) có thuộc tính **đa trị, phức hợp** ContactPhone(PhoneType, PhoneNumber). Ánh xạ đúng là:

A. MARKET(MarketID PK, Name); MARKET_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(PhoneType))  
B. MARKET(MarketID PK, Name, PhoneType, PhoneNumber)  
C. MARKET(MarketID PK, Name); MARKET_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber))  
D. MARKET(MarketID PK, Name, ContactPhone)  

**Câu 34.** Ràng buộc "số quán bar không được nhiều hơn số người uống", liên quan hai bảng Bars và Drinkers, đúng ra phải khai báo bằng gì theo chuẩn SQL?

A. Một CHECK mức thuộc tính trên cột name của Drinkers  
B. Một khóa ngoại từ Bars sang Drinkers  
C. Một khẳng định: CREATE ASSERTION … CHECK ((SELECT COUNT(*) FROM Bars) <= (SELECT COUNT(*) FROM Drinkers)); nhưng chưa hệ quản trị phổ biến nào cài đặt, thực tế dùng trigger  
D. Một CHECK mức bộ trên bảng Bars  

**Câu 35.** Phát biểu nào về truy vấn con **tương quan** là đúng?

A. Nó chỉ được đặt trong mệnh đề FROM  
B. Nó tham chiếu tới cột của bảng ở truy vấn ngoài, nên không chạy độc lập được và phải tính lại cho từng dòng của truy vấn ngoài  
C. Nó luôn nhanh hơn phép kết tương đương  
D. Nó được tính một lần duy nhất trước truy vấn ngoài và dùng như hằng số  

**Câu 36.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {A → B, B → C, C → A}. Tập tất cả các khóa ứng viên của R là:

A. {A, B, D}; {A, C, D}; {B, C, D}  
B. {D}  
C. {A, D}; {B, D}; {C, D}  
D. {A, D}  

**Câu 37.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {AB → C, C → D, D → E, C → E}. Áp dụng thuật toán tổng hợp 3NF (từ phủ tối thiểu, gộp các FD cùng vế trái, thêm lược đồ chứa khóa nếu chưa có) thu được:

A. R1(A, B, C), R2(C, D, E)  
B. R1(A, B, C), R2(C, D), R3(D, E)  
C. R1(A, B, C), R2(C, D), R3(C, E), R4(D, E)  
D. R1(A, B), R2(A, B, C), R3(C, D), R4(D, E)  

**Câu 38.** Xóa mọi sinh viên thuộc lớp có Name = 'Software Engineering' (Students(StudentID, …, ClassID), Classes(ClassID, Name, Teacher)). Cách viết nào chạy được trên **mọi** hệ quản trị?

A. `DELETE Students WHERE Classes.Name = 'Software Engineering'`  
B. `DELETE FROM Students WHERE ClassID IN (SELECT ClassID FROM Classes WHERE Name = 'Software Engineering')`  
C. `DELETE S FROM Students AS S INNER JOIN Classes AS C ON S.ClassID = C.ClassID WHERE C.Name = 'Software Engineering'`  
D. `DELETE FROM Students, Classes WHERE Students.ClassID = Classes.ClassID AND Classes.Name = 'Software Engineering'`  

**Câu 39.** Ở chế độ **autocommit** (mặc định của SQL Server, MySQL, PostgreSQL):

A. Mỗi câu lệnh là một giao dịch riêng, tự COMMIT khi chạy xong; muốn gộp nhiều lệnh phải mở giao dịch tường minh  
B. Câu lệnh đầu tiên sau COMMIT trước đó tự mở một giao dịch mới, người dùng phải tự COMMIT  
C. Không câu lệnh nào được COMMIT cho tới khi gõ COMMIT  
D. Mọi câu lệnh từ lúc kết nối đến lúc ngắt là một giao dịch duy nhất  

**Câu 40.** Điểm khác nhau giữa quan hệ (lý thuyết) và bảng trong SQL là:

A. Hai khái niệm giống hệt nhau  
B. Thứ tự hàng trong bảng SQL luôn được bảo đảm kể cả khi không có ORDER BY  
C. Quan hệ cho phép bộ trùng lặp, bảng SQL thì không  
D. Bảng SQL cho phép bộ trùng lặp nếu không khai báo PRIMARY KEY/UNIQUE và có NULL; quan hệ không có bộ trùng và mô hình gốc không có NULL  
