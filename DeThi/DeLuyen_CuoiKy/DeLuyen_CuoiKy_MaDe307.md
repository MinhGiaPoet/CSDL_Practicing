# Đề luyện cuối kỳ CSDL — Mã đề 307

Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.
Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề 307).

Số câu theo giai đoạn (CT1): A 4 · B 4 · C 5 · D 5 · E 4 · F 4 · G 5 · H 4 · I 5. Thứ tự câu đã xáo như đề trên hệ thống.

Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).

---

**Câu 1.** Trong khối `BEGIN CATCH … END CATCH` của T-SQL, vì sao phải kiểm tra `IF @@TRANCOUNT > 0` trước khi `ROLLBACK TRANSACTION`?

A. Vì một số lỗi đã tự hủy giao dịch, khi đó không còn giao dịch nào đang mở để ROLLBACK  
B. Vì TRY…CATCH tự COMMIT trước khi vào CATCH  
C. Vì ROLLBACK chỉ chạy được khi có ít nhất hai giao dịch lồng nhau  
D. Vì @@TRANCOUNT cho biết số dòng bị ảnh hưởng  

**Câu 2.** So sánh PRIMARY KEY và UNIQUE, phát biểu nào **đúng**?

A. Một bảng có nhiều nhất một PRIMARY KEY nhưng có thể có nhiều UNIQUE; UNIQUE cho phép NULL, PRIMARY KEY thì không  
B. Một bảng có thể có nhiều PRIMARY KEY  
C. UNIQUE không thể làm đích cho khóa ngoại  
D. Cả hai đều cho phép NULL  

**Câu 3.** Khi một tập thực thể mức thấp tham gia **nhiều hơn một** liên kết ISA (đa kế thừa), cấu trúc phân cấp các tập thực thể là:

A. Không hợp lệ trong EER  
B. Vẫn là một cây  
C. Một lưới (lattice), không còn là cây  
D. Một danh sách liên kết  

**Câu 4.** Phát biểu nào về mức ngoài là **SAI**?

A. Mức ngoài có thể hiển thị dữ liệu dẫn xuất như tuổi tính từ ngày sinh  
B. Cùng một dữ liệu có thể hiển thị theo định dạng khác nhau (dd/mm/yyyy và mm/dd/yyyy)  
C. Mỗi nhóm người dùng có thể có một khung nhìn riêng, chỉ thấy phần dữ liệu cần cho nghiệp vụ  
D. Mỗi CSDL chỉ có đúng một khung nhìn ngoài, dùng chung cho mọi người dùng  

**Câu 5.** Cho lược đồ quan hệ Hoc(MaSV, MaMH, GiangVien) với tập phụ thuộc hàm F = {MaSV, MaMH → GiangVien; GiangVien → MaMH}. Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?

A. R1(MaSV, GiangVien), R2(MaSV, MaMH)  
B. R1(MaSV, MaMH), R2(MaMH, GiangVien)  
C. R1(MaMH, GiangVien), R2(MaSV, GiangVien)  
D. R1(MaSV), R2(MaMH, GiangVien)  

**Câu 6.** COURSE(CID, Title, Dept, Credits); ENROLL(SID, CID, Semester, Grade), CID tham chiếu COURSE.
Lấy CID của các môn khoa (Dept) 'CS' có ít nhất một lượt đăng ký đạt Grade = 'A'.

A. `π_{CID}(σ_{Dept≠'CS'}(COURSE) ⋈ σ_{Grade='A'}(ENROLL))`  
B. `π_{CID}(σ_{Dept='CS' ∧ Grade='A'}(COURSE))`  
C. `π_{CID}(σ_{Dept='CS'}(COURSE) ⋈ σ_{Grade='A'}(ENROLL))`  
D. `π_{CID}(σ_{Dept='CS'}(COURSE)) ∪ π_{CID}(σ_{Grade='A'}(ENROLL))`  

**Câu 7.** INSTRUCTOR(IID, IName, Office); TEACH(IID, CID, Semester); ADVISE(SID, IID).
Lấy IID của giảng viên dạy môn 'C001' **HOẶC** cố vấn ít nhất một sinh viên.

A. `π_{IID}(σ_{CID='C001'}(TEACH) ⋈ ADVISE)`  
B. `π_{IID}(σ_{CID='C001'}(TEACH)) ∪ π_{IID}(ADVISE)`  
C. `π_{IID}(σ_{CID='C001'}(TEACH)) ∪ π_{SID}(ADVISE)`  
D. `π_{IID}(σ_{CID='C001'}(TEACH)) ∩ π_{IID}(ADVISE)`  

**Câu 8.** Câu SQL nào tương ứng với biểu thức đại số quan hệ R ∪ S (R, S khả hợp)?

A. `SELECT * FROM R UNION ALL SELECT * FROM S`  
B. `SELECT * FROM R JOIN S`  
C. `SELECT * FROM R UNION SELECT * FROM S`  
D. `SELECT * FROM R, S`  

**Câu 9.** Cho bảng:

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
SELECT DISTINCT MaSV FROM DangKy WHERE Diem < 5 OR Diem IS NULL
```

A. 1  
B. 2  
C. 3  
D. 5  

**Câu 10.** Cho lược đồ quan hệ R(A, B, C, D) với tập phụ thuộc hàm F = {AB → CD, C → A}. Dạng chuẩn cao nhất mà R đạt được là:

A. 1NF (chưa đạt 2NF)  
B. 2NF (chưa đạt 3NF)  
C. 3NF (chưa đạt BCNF)  
D. BCNF  

**Câu 11.** Cách đơn giản và đúng nhất để tránh mất cập nhật khi cộng/trừ số dư là:

A. Viết `UPDATE lu SET bal = bal + 50`, để hệ quản trị tự đọc lại giá trị mới nhất  
B. Hạ mức cô lập xuống Read Uncommitted  
C. Bỏ giao dịch, dùng chế độ autocommit  
D. Đọc bal ra ứng dụng, cộng thêm rồi ghi lại bằng giá trị đã tính  

**Câu 12.** Cho lược đồ quan hệ NhanVien(MaNV, TenNV, MaPB, TenPB) với tập phụ thuộc hàm F = {MaNV → TenNV, MaPB; MaPB → TenPB}. Phân rã nào sau đây là phân rã không mất mát (kết nối không mất mát)?

A. R1(MaNV, TenNV), R2(MaPB, TenPB)  
B. R1(MaNV, TenNV, MaPB), R2(MaPB, TenPB)  
C. R1(MaNV, TenNV, TenPB), R2(MaPB, TenPB)  
D. R1(MaNV, MaPB), R2(TenNV, MaPB, TenPB)  

**Câu 13.** "CSDL hợp nhất" trong một hệ CSDL có hai tính chất nào?

A. Được mã hóa và được nén  
B. Nằm trong một tệp duy nhất và có chỉ mục  
C. Không chứa NULL và mọi bảng có khóa chính  
D. Tối thiểu hóa dư thừa và được chia sẻ  

**Câu 14.** Cho các bảng:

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
SELECT TenPB FROM PhongBan P
WHERE EXISTS (SELECT * FROM NhanVien N WHERE N.MaPB = P.MaPB)
```

A. Kỹ thuật; Kinh doanh; Nhân sự; Pháp chế  
B. Kỹ thuật; Kinh doanh; Nhân sự  
C. Kỹ thuật; Kinh doanh  
D. Pháp chế  

**Câu 15.** Liên kết 1:N giữa PHÒNG BAN và NHÂN VIÊN, nhưng một nhân viên mới có thể **chưa** được xếp vào phòng nào. Khi ánh xạ thì:

A. Bắt buộc tạo bảng nối vì có nhân viên chưa thuộc phòng  
B. Đặt MaPB vào NHÂN VIÊN làm khóa ngoại, khai báo NOT NULL  
C. Đặt MaNV vào PHÒNG BAN làm khóa ngoại, cho phép NULL  
D. Đặt MaPB vào NHÂN VIÊN làm khóa ngoại, cho phép NULL  

**Câu 16.** Theo cách phân loại ở slide, mô hình ER thuộc nhóm nào?

A. Mô hình dựa trên đối tượng (object-based)  
B. Mô hình phân cấp  
C. Mô hình dữ liệu vật lý  
D. Mô hình dựa trên bản ghi (record-based), cùng nhóm với mô hình quan hệ  

**Câu 17.** Theo định nghĩa hình thức, một quan hệ r trên lược đồ R(A1:D1, …, An:Dn) là:

A. Một danh sách có thứ tự các bộ, cho phép trùng lặp  
B. Một hàm từ tập thuộc tính vào tập miền giá trị  
C. Chính tích Đề-các D1 × D2 × … × Dn  
D. Một tập con hữu hạn của tích Đề-các D1 × D2 × … × Dn  

**Câu 18.** Liên kết HỢP ĐỒNG nối ba tập thực thể DIỄN VIÊN, PHIM, HÃNG PHIM (mỗi hợp đồng ghi diễn viên nào đóng phim nào cho hãng nào) là liên kết:

A. Đệ quy (bậc 1)  
B. Bốn ngôi (bậc 4)  
C. Tam phân (bậc 3)  
D. Nhị phân (bậc 2)  

**Câu 19.** Câu `INSERT INTO Studio(Name) SELECT DISTINCT studioName FROM Movies WHERE studioName NOT IN (SELECT Name FROM Studio)` có thể **không chèn được gì** dù có hãng phim mới. Khi nào?

A. Khi thiếu từ khóa VALUES  
B. Khi cột Studio.Name có chứa NULL: NOT IN trả về UNKNOWN cho mọi hàng; nên dùng NOT EXISTS  
C. Khi có DISTINCT trong SELECT  
D. Khi bảng Movies có nhiều hơn một phim của cùng hãng  

**Câu 20.** ERD gồm: KHÁCH HÀNG; TÀI KHOẢN; liên kết SỞ HỮU giữa KHÁCH HÀNG và TÀI KHOẢN tỉ lệ 1:N; thực thể yếu GIAO DỊCH được định danh bởi TÀI KHOẢN; liên kết đệ quy GIỚI THIỆU 1:N trên KHÁCH HÀNG (một khách hàng giới thiệu nhiều khách hàng khác). Sau khi ánh xạ có bao nhiêu quan hệ?

A. 2  
B. 3  
C. 4  
D. 5  

**Câu 21.** Khi ánh xạ thuộc tính đa trị KyNang của NHANVIEN thành bảng NHANVIEN_KYNANG(MaNV, KyNang), vì sao khóa chính phải gồm **cả hai** cột?

A. Vì mọi bảng đều phải có khóa hai cột  
B. Vì KyNang là thuộc tính khóa của NHANVIEN  
C. Vì MaNV có thể NULL  
D. Vì một nhân viên có nhiều kỹ năng và một kỹ năng có thể thuộc nhiều nhân viên  

**Câu 22.** Cho R(A, B) và S(B). Biểu thức nào cho các bộ của R có giá trị B **không** xuất hiện trong S?

A. `π_{A}(R) − S`  
B. `σ_{B∉S}(R)`  
C. `R − S`  
D. `R − π_{A,B}(R ⋈ S)`  

**Câu 23.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {ABD → C, AB → C, C → E}. Thuộc tính nào thừa ở vế trái của ABD → C?

A. Không có thuộc tính nào thừa  
B. B  
C. A  
D. D  

**Câu 24.** Cho các bảng:

**MonHoc**

| MaMH | TenMH | SoTC |
|---|---|---|
| CSDL | Cơ sở dữ liệu | 3 |
| MMT | Mạng máy tính | 3 |
| ATTT | An toàn thông tin | 2 |
| TRR | Toán rời rạc | 4 |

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

Câu nào tìm MaSV của sinh viên đã đăng ký **tất cả** các môn có 3 tín chỉ?

A. `SELECT D.MaSV FROM DangKy D JOIN MonHoc M ON D.MaMH = M.MaMH WHERE M.SoTC = 3 GROUP BY D.MaSV HAVING COUNT(*) >= 1`  
B. `SELECT D.MaSV FROM DangKy D JOIN MonHoc M ON D.MaMH = M.MaMH WHERE M.SoTC = 3 GROUP BY D.MaSV HAVING COUNT(*) = (SELECT COUNT(*) FROM MonHoc WHERE SoTC = 3)`  
C. `SELECT D.MaSV FROM DangKy D WHERE D.MaMH IN (SELECT MaMH FROM MonHoc WHERE SoTC = 3)`  
D. `SELECT MaSV FROM DangKy GROUP BY MaSV HAVING COUNT(*) = (SELECT COUNT(*) FROM MonHoc WHERE SoTC = 3)`  

**Câu 25.** Khi nào nên **lưu sẵn** (vật lý hóa) một dữ liệu dẫn xuất thay vì tính khi cần?

A. Khi công thức tính đơn giản, tốn ít CPU  
B. Khi dữ liệu gốc thay đổi liên tục  
C. Khi cần ưu tiên tuyệt đối tính nhất quán với dữ liệu gốc  
D. Khi số lần đọc lớn hơn rất nhiều số lần cập nhật dữ liệu gốc và phép tính phức tạp  

**Câu 26.** HOTEL(HotelID, Name) định danh thực thể yếu ROOM(RoomNo, Type); số phòng chỉ duy nhất trong một khách sạn. Ánh xạ ROOM đúng là:

A. ROOM(HotelID FK→HOTEL, RoomNo, Type, PK(HotelID, RoomNo))  
B. ROOM(RoomNo PK, Type, HotelID FK→HOTEL)  
C. ROOM(RoomNo PK, Type)  
D. HOTEL(HotelID PK, Name, RoomNo, Type)  

**Câu 27.** Hệ quản trị nào **không** có mức Repeatable Read (viết mức này sẽ lỗi cú pháp)?

A. MySQL  
B. SQL Server  
C. Oracle  
D. PostgreSQL  

**Câu 28.** Thuộc tính nào nên được mô hình hóa là **đa trị**?

A. Số điện thoại của sinh viên (một sinh viên có thể có vài số)  
B. Ngày sinh của sinh viên  
C. Số tín chỉ sinh viên đăng ký trong một kỳ  
D. Mã sinh viên  

**Câu 29.** Cho bảng:

**SinhVien**

| MaSV | HoTen | Lop | NamSinh |
|---|---|---|---|
| SV1 | An | AT1 | 2005 |
| SV2 | Bình | AT1 | 2004 |
| SV3 | Chi | AT2 | 2005 |
| SV4 | Dương | AT2 | NULL |
| SV5 | Hải | NULL | 2005 |

Truy vấn sau trả về bao nhiêu hàng?
```sql
SELECT DISTINCT Lop FROM SinhVien
```

A. 2  
B. 3  
C. 4  
D. 5  

**Câu 30.** Dữ liệu hiện có trong bảng R thỏa mãn X → Y; còn ở bảng S, có hai bộ trùng X nhưng khác Y. Kết luận đúng là:

A. Với R chưa kết luận được X → Y là FD của lược đồ; với S thì chắc chắn X → Y không phải FD của lược đồ  
B. Chưa kết luận được gì cho cả R lẫn S  
C. X → Y là FD của lược đồ R; X → Y không phải FD của lược đồ S  
D. X là siêu khóa của R  

**Câu 31.** Cho bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

Kết quả (HoTen nhân viên, HoTen người quản lý) của truy vấn sau là:
```sql
SELECT N.HoTen, Q.HoTen
FROM NhanVien N JOIN NhanVien Q ON N.MaQL = Q.MaNV
```

A. (An, Bình), (Dũng, Chi), (An, Hà), (Dũng, Khoa)  
B. (Bình, An), (Hà, An)  
C. (Bình, An), (Chi, Dũng), (Hà, An), (Khoa, Dũng)  
D. (An, NULL), (Bình, An), (Chi, Dũng), (Dũng, NULL), (Hà, An), (Khoa, Dũng)  

**Câu 32.** Bảng DonHang(MaDH, MaSP, SoLuong, TenSP, DonGia, MaKH, TenKH) có khóa (MaDH, MaSP). Muốn lưu một sản phẩm mới chưa ai đặt mua thì không được vì thiếu MaDH (thuộc khóa chính, không được NULL). Đây là bất thường:

A. Xóa  
B. Vi phạm toàn vẹn tham chiếu  
C. Chèn  
D. Sửa  

**Câu 33.** Trong kiến trúc DBMS, thành phần chịu trách nhiệm bảo đảm bốn tính chất ACID là:

A. Bộ quản lý giao dịch  
B. Bộ quản lý lưu trữ  
C. Bộ xử lý truy vấn  
D. Từ điển dữ liệu  

**Câu 34.** Phép kết theta `R ⋈_θ S` được định nghĩa bằng:

A. `σ_θ(R) × σ_θ(S)`  
B. `σ_θ(R × S)`  
C. `π_θ(R × S)`  
D. `σ_θ(R ∪ S)`  

**Câu 35.** Cho các bảng:

**NhanVien**

| MaNV | HoTen | Luong | MaPB | MaQL |
|---|---|---|---|---|
| NV01 | An | 1500 | P1 | NULL |
| NV02 | Bình | 1200 | P1 | NV01 |
| NV03 | Chi | NULL | P2 | NV04 |
| NV04 | Dũng | 2000 | P2 | NULL |
| NV05 | Hà | 900 | NULL | NV01 |
| NV06 | Khoa | 1200 | P3 | NV04 |

**DuAn**

| MaDA | TenDA | MaPB |
|---|---|---|
| DA1 | Website | P1 |
| DA2 | App | P1 |
| DA3 | CRM | P2 |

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
SELECT DISTINCT N.HoTen
FROM NhanVien N JOIN ThamGia T ON N.MaNV = T.MaNV
                JOIN DuAn D ON T.MaDA = D.MaDA
WHERE D.TenDA = 'Website'
```

A. An; Bình  
B. An  
C. An; Bình; Khoa  
D. An; Bình; Khoa; Hà  

**Câu 36.** Cho các bảng:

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

Câu nào liệt kê MaSV của các sinh viên **chưa đăng ký** môn nào?

A. `SELECT S.MaSV FROM SinhVien S LEFT JOIN DangKy D ON S.MaSV = D.MaSV WHERE D.MaSV IS NULL`  
B. `SELECT S.MaSV FROM SinhVien S LEFT JOIN DangKy D ON S.MaSV = D.MaSV WHERE D.Diem IS NULL`  
C. `SELECT S.MaSV FROM SinhVien S JOIN DangKy D ON S.MaSV = D.MaSV WHERE D.MaSV IS NULL`  
D. `SELECT MaSV FROM DangKy WHERE MaMH IS NULL`  

**Câu 37.** Cho bảng:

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
SELECT HoTen FROM NhanVien WHERE Luong = (SELECT MIN(Luong) FROM NhanVien)
```

A. (rỗng)  
B. Chi  
C. Chi; Hà  
D. Hà  

**Câu 38.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, BC → D, D → A}. Bao đóng {C, D}⁺ là:

A. {A, C, D}  
B. {A, B, C, D, E}  
C. {B, C, D}  
D. {A, B, C, D}  

**Câu 39.** Cho lược đồ quan hệ R(A, B, C, D, E) với tập phụ thuộc hàm F = {A → B, BC → E, DE → A}. Tập tất cả các khóa ứng viên của R là:

A. {A, C, D}; {B, C, D}; {C, D, E}  
B. {A, C, D}  
C. {A, C, D}; {B, C, D}  
D. {C, D}  

**Câu 40.** Phát biểu nào về GROUP BY là **đúng**?

A. Mọi cột trong GROUP BY bắt buộc phải xuất hiện trong SELECT  
B. Mọi cột xuất hiện trong SELECT mà không nằm trong hàm tổng hợp đều phải có trong GROUP BY; cột nhóm thì không bắt buộc phải có trong SELECT  
C. Có thể SELECT bất kỳ cột nào, hệ quản trị tự chọn giá trị đại diện theo chuẩn SQL  
D. GROUP BY chỉ dùng được với một cột  
