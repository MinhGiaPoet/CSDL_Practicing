# Trắc nghiệm CSDL 250 câu (có đáp án tô đỏ), đã kiểm lại

Chép từ `TracNghiem_CSDL_250cau.pdf` cùng thư mục bằng `nguon/taoNganHang.py` (sinh tự động, đừng sửa tay: sửa trong script rồi chạy lại). Nguồn và cách dùng xem `GhiChu.md`.

**Đọc đáp án.** "Gốc" là phương án tô đỏ trong file PDF (người soạn không rõ, file năm 2015). Claude kiểm lại từng câu, các câu phụ thuộc hàm và dạng chuẩn tính lại bằng chương trình (`nguon/kiemFD.py`, dùng `fd.py` của repo):

- ✔ đáp án gốc đúng; **✔ máy** là đã tính bằng chương trình.
- ❌ đáp án gốc **sai**, có ghi đáp án đúng.
- ⚠ đề lỗi hoặc có hơn một phương án đúng; khi luyện thì bỏ qua hoặc sửa đề.
- 🖼 cần hình ER nhưng hình đã mất trong bản PDF nén; đáp án gốc giữ nguyên, không kiểm được.

Tổng kết: đáp án gốc sai 7 câu (15, 45, 48, 80, 98, 191, 227); đề lỗi/nhiều đáp án 8 câu (72, 87, 93, 101, 112, 185, 232, 249); thiếu hình 14 câu (4, 12, 96, 118, 120, 121, 122, 148, 149, 150, 151, 152, 153, 155).

## Câu theo giai đoạn (mã A–I trong `DeThi/NGUON_PRDP.md`)

| Giai đoạn | Số câu | Câu |
|---|---|---|
| A. Chương 1 | 16 | 6, 7, 10, 23, 146, 147, 157, 165, 170, 182, 183, 192, 195, 196, 209, 211 |
| B. ER/EER | 17 | 8, 9, 12, 13, 14, 119, 135, 148, 149, 150, 151, 152, 153, 154, 155, 171, 181 |
| C. Mô hình quan hệ, ánh xạ ER | 29 | 4, 5, 11, 25, 96, 110, 114, 115, 118, 120, 121, 122, 125, 126, 128, 136, 166, 167, 168, 169, 172, 177, 197, 202, 203, 210, 212, 215, 220 |
| D. Đại số quan hệ | 9 | 99, 100, 103, 198, 199, 200, 201, 214, 216 |
| E. Phụ thuộc hàm | 38 | 27, 41, 42, 43, 44, 54, 55, 56, 79, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 129, 131, 188, 189, 190, 224, 225, 228, 231, 233, 234, 240, 241, 242, 244, 245, 247, 249 |
| F. Chuẩn hóa | 49 | 40, 65, 72, 77, 78, 80, 81, 82, 83, 84, 97, 98, 101, 108, 112, 113, 124, 137, 156, 160, 161, 162, 163, 164, 174, 175, 176, 178, 179, 180, 184, 186, 187, 191, 193, 194, 226, 227, 229, 230, 232, 235, 236, 237, 238, 239, 243, 246, 248 |
| G. SQL cơ bản | 38 | 1, 17, 18, 19, 21, 22, 26, 28, 29, 30, 31, 35, 36, 37, 45, 46, 47, 58, 60, 66, 70, 102, 109, 111, 123, 132, 134, 138, 142, 143, 144, 145, 158, 159, 206, 207, 217, 218 |
| H. Truy vấn con, gom nhóm | 36 | 2, 3, 15, 20, 32, 34, 38, 39, 48, 49, 50, 52, 53, 57, 59, 61, 62, 63, 64, 67, 68, 69, 71, 73, 74, 75, 76, 107, 116, 117, 139, 140, 173, 213, 223, 250 |
| I. DDL, cập nhật, ràng buộc | 18 | 16, 24, 33, 51, 104, 105, 106, 127, 130, 133, 141, 185, 204, 205, 208, 219, 221, 222 |

Không có câu nào về giao dịch (phần đầu slide 13). SQL viết theo SQL Server (`TOP`, `cột = biểu thức`); DB-Lab có cả trình MySQL lẫn SQL Server, câu nào dùng cú pháp riêng một trình thì ghi ở câu đó. Câu 16, 157 (phân quyền) ngoài chương trình mới.

## Câu hỏi

### Câu 1 · G

Cho lược đồ Cơ Sở Dữ liệu sau:  
NhanVien ( MaNV, HoNV, TenNV, DiaChi, ThanhPho )  
KhachHang( MaKH, TenKH, DiaChi, ThanhPho, SoDu, GioiHanTinDung)  
HoaDon( MaHD, NgayLapHoaDon, MaKH, MaNV)  
ChiTietHoaDon (MaHD, MaSP, SoLuong,GiaBan )  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc)  
Dựa vào lược đồ Cơ Sở Dữ liệu trên, Tạo câu truy vấn để liệt kê danh sách các sản phẩm có giá từ 50000 đến 100000?

1. Select * From SanPham Where GiaGoc>=50000
2. Select * From SanPham Where GiaGoc<=100000
3. Select * From SanPham Where GiaGoc between 50000 and 100000
4. Select * From SanPham Where GiaGoc in(50000,100000)

Gốc: **3**. ✔

### Câu 2 · H

Cho lược đồ Cơ sở dữ liệu sau:  
SINHVIEN(MaSV, HoSV, TenSV, Phai, NgaySinh, DiaChi, DienThoai, MaLop)  
LOP(MaLop, TenLop, MaKhoa, GVCN)  
KETQUA(MaSV, MaMH, LanThi, Diem)  
MONHOC(MaMH, TenMH, SoTinChi)  
Liệt kê danh sách các sinh viên gồm (MaSV, HoSV, TenSV) có điểm thi môn CSDL cao nhất?

1. Select K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MASV=K.MASV And MaMH='CSDL' And Diem>=ALL (Select Diem From KetQua where MaMH ='CSDL')
2. Select K.MaSV, HoSV, TenSV From SinhVien S, ketqua K Where S.MASV=K.MASV And MaMH='CSDL' And Diem= (Select max(Diem)From ketqua where MaMH ='CSDL')
3. Select top 1 with ties K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MASV=K.MASV And MaMH='CSDL' order by diem desc
4. Tất cả các phương án trên.

Gốc: **4**. ✔ Phương án 3 dùng `TOP 1 WITH TIES`, chỉ có trong SQL Server.

### Câu 3 · H

Cho lược đồ CSDL sau:  
NhanVien ( MaNV, HoNV, TenNV, DiaChi, ThanhPho )  
KhachHang( MaKH, TenKH, DiaChi, ThanhPho, SoDu, GioiHanTinDung)  
HoaDon( MaHD, NgayLapHoaDon, MaKH, MaNV)  
ChiTietHoaDon (MaHD, MaSP, SoLuong,GiaBan )  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc)  
Dựa vào lược đồ Cơ Sở Dữ liệu trên, Liệt kê ra sản phẩm có giá lớn hơn giá trung bình cuả các sản phẩm?

1. Select * From SanPham Where GiaGoc>(Select Avg(GiaGoc) From SanPham)
2. Select * From SanPham Where GiaGoc>(Select Avg(GiaGoc) From SanPham Group by MaSP)
3. Select * From SanPham Where GiaGoc> Avg(GiaGoc)
4. Select * From SanPham Group by MaSP Having GiaGoc> Avg(GiaGoc)

Gốc: **1**. ✔

### Câu 4 · C

Cho mô hình thực thể kết hợp (Mô hình ER) như hình bên. Hãy chuyển từ mô hình ER sang lược đồ Cơ sở dữ liệu?

*(Hình bên bị mất trong bản PDF nén.)*

1. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học, mã môn học) Môn học(Mã môn học, tên môn học, thời lượng) Khoá chính là Mã môn học Với: khoá chính cuả bảng học viên là Mã học viên và khoá chính cuả bảng môn học là Mã môn học.
2. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học,Mã môn học) Môn học(Mã môn học, tên môn học, thời lượng, Mã học viên) Với: khoá chính cuả bảng học viên là Mã học viên, Mã môn học và khoá chính cuả bảng môn học là Mã môn học, Mã học viên.
3. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại) Môn học(Mã môn học, tên môn học, thời lượng) Học Viên Mon Hoc(Mã học viên, Mã môn học) Với: khoá chính cuả bảng "Học Viên" là Mã học viên Khoá chính cuả bảng "Môn học" là Mã môn học. Khoá chính cuả bảng "Học Viên Mon Hoc" là Mã học viên, Mã môn học.
4. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại) Môn học(Mã môn học, tên môn học, thời lượng, Mã học viên) Với: khoá chính cuả bảng học viên là Mã học viên và khoá chính cuả bảng môn học là Mã môn học.

Gốc: **3**. 🖼

### Câu 5 · C

_____ của một thực thể trở thành các cột trong một bảng cơ sở dữ liệu.

1. Các thuộc tính
2. Các bộ (tuple)
3. Các file dữ liệu
4. Các biểu đồ E-R

Gốc: **1**. ✔

### Câu 6 · A

_____ là sự ngăn chặn người dùng không có quyền được truy cập cơ sở dữ liệu.

1. Tính độc lập của dữ liệu
2. Ràng buộc về tính nguyên vẹn
3. Tình trạng dư thừa
4. Bảo mật

Gốc: **4**. ✔

### Câu 7 · A

_____ phổ biến bao gồm Access, Oracle, DB2, và SQL Server.

1. Các biểu đồ E-R
2. Các DBA
3. Các file dữ liệu
4. Các DBMS

Gốc: **4**. ✔

### Câu 8 · B

Ba loại quan hệ 2 ngôi là:

1. 1:1, 1:N, N:M
2. Entity, class, instance.
3. Unique, non-unique, associated.
4. Tất cả đều sai.

Gốc: **1**. ✔

### Câu 9 · B

Bạn đang thiết kế một mô hình cơ sở dữ liệu để quản lý sinh viên. Mỗi sinh viên có thể học nhiều hơn một lớp, mỗi lớp có nhiều sinh viên nhưng chỉ được 1 giáo viên dạy. Bạn có 3 thực thể Lớp, Sinh viên, giáo viên trong cơ sở dữ liệu. Dạng quan hệ nào sau đây phải có trong quan hệ giữa Sinh viên và lớp học?

1. Một - Nhiều
2. Nhiều - Nhiều
3. Một - Một
4. Không - Nhiều

Gốc: **2**. ✔

### Câu 10 · A

Các bảng tính, tài liệu, và trang Web được lưu trong _____.

1. Cơ sở dữ liệu
2. Các file
3. Các thực thể
4. Các thuộc tính

Gốc: **2**. ✔

### Câu 11 · C

Các bộ dữ liệu trong một quan hệ phải có tính chất:

1. Tất cả các bộ dữ liệu phải khác nhau
2. Với hai bộ dữ liệu bất kỳ, chúng phải khác nhau trên một hoặc nhiều cột
3. Mỗi quan hệ phải có khóa
4. Tất cả các phương án trên.

Gốc: **4**. ✔

### Câu 12 · B

Các mối kết hợp có trong mô hình là (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. NHÂN VIÊN, QUẢN LÝ TRỰC TIẾP, QUẢN LÝ, THAM GIA, THUỘC
2. NHÂN VIÊN, LĨNH VỰC,QUẢN LÝ, THAM GIA, THUỘC
3. QUẢN LÝ, QUẢN LÝ TRỰC TIẾP, THAM GIA, THUỘC
4. Tất cả đều sai

Gốc: **3**. 🖼

### Câu 13 · B

Các yếu tố cơ bản nào được sử dụng trong mô hình E-R?

1. Thực thể
2. Các thuộc tính tương ứng của thực thể
3. Các mối kết hợp giữa các thực thể
4. Tất cả các phương án trên.

Gốc: **4**. ✔

### Câu 14 · B

Các yếu tố liên quan đến thuộc tính của đối tượng là?

1. Tên gọi của thuộc tính
2. Miền giá trị của thuộc tính
3. Kiểu dữ liệu của thuộc tính
4. Tất cả các phương án trên.

Gốc: **4**. ✔

### Câu 15 · H

Cách nhanh nhất để xác định số dòng trong một bảng là:

1. Tạo một kịch bản đưa ra danh sách và hiển thị mỗi dòng.
2. Dựa vào số lớn nhất của ID có trong bảng.
3. Sử dụng hàm count để đếm trong câu truy vấn.
4. Dựa vào thuộc tính trong bảng.

Gốc: 2. ❌ Sai, đáp án đúng **3**. Đếm số dòng dùng `COUNT(*)`. Mã lớn nhất chỉ bằng số dòng khi mã đánh liên tục và chưa xóa dòng nào.

### Câu 16 · I

Câu lệnh nào sau đây sẽ tước quyền của người dùng đối với cơ sở dữ liệu?

1. SELECT
2. INDEX
3. GRANT
4. REVOKE

Gốc: **4**. ✔ GRANT/REVOKE thuộc phần an toàn dữ liệu, ngoài chương trình mới.

### Câu 17 · G

Câu lệnh SQL sau đây làm gì?  
Select * From Customer Where Cust_Type = "Best"

1. Danh sách gồm tất cả các cột trong bảng Customer mà mỗi dòng đều có nhãn khách hàng(Cust_Type) là "best".
2. Danh sách gồm cột có cột tên là "*" trong bảng Customer mà mỗi dòng đều có nhãn khách hàng là "best".
3. Danh sách gồm tất cả các cột có một dấu "*" trong bảng Customer.
4. Danh sách gồm tất cả các cột trong bảng Customer mà mỗi dòng đều có nhãn khách hàng là "*".

Gốc: **1**. ✔

### Câu 18 · G

Câu lệnh truy vấn nào sau đây cho kết quả là cột ProductID trong Table Oder_detail, mỗi ProductID chỉ hiễn thị một lần?

1. SELECT DISTINCT ProductID FROM order_details
2. SELECT UNIQUE ProductID FROM order_details
3. SELECT ProductID FROM order_details
4. SELECT ProductID FROM order_details ONLY ONCE

Gốc: **1**. ✔

### Câu 19 · G

Câu lệnh truy vấn nào sau đây dùng để xác định các Productname có ProductID là 10, 11 hoặc 42?

1. SELECT ProductName FROM products WHERE ProductID IN (10,11,42)
2. SELECT ProductName FROM products WHERE ProductID = (10,11,42)
3. SELECT ProductName FROM products WHERE ProductID IS (10,11,42)
4. SELECT ProductName FROM products WHERE ProductID IN 10 OR 11 OR 42

Gốc: **1**. ✔

### Câu 20 · H

Câu lệnh truy vấn nào sau đây dùng để xác định standard prices nhỏ nhất trong table product_v

1. select standard_price from min(product_v)
2. select standard_price from product_v where standard_price = min
3. select min(standard_price) from product_v
4. select min(standard_price) from product_v where standard_price = min(standard_price)

Gốc: **3**. ✔

### Câu 21 · G

Câu lệnh truy vấn nào sau đây là sai cú pháp?

1. SELECT ProductName FROM products WHERE (UnitPrice < 10) , (UnitsInStock > 5)
2. SELECT ProductName FROM products WHERE (UnitPrice < 10) OR NOT (UnitsInStock > 5)
3. SELECT ProductName FROM products WHERE UnitPrice < 10 OR UnitsInStock > 5
4. SELECT ProductName FROM products WHERE UnitPrice < 10 AND UnitsInStock > 5

Gốc: **1**. ✔

### Câu 22 · G

Câu lệnh truy vấn nào sau đây là sai?

1. SELECT * FROM emp WHERE empid = 493945
2. SELECT empid FROM emp
3. SELECT empid FROM emp WHERE empid= 493945
4. SELECT empid WHERE empid = 56949 AND lastname = 'SMITH'

Gốc: **4**. ✔

### Câu 23 · A

Câu nào dưới đây đúng?

1. Trong một môi trường hướng file, phi cơ sở dữ liệu, dữ liệu thường bị tách thành một vài hệ thống rời rạc, mỗi hệ thống có một tập hợp các file riêng.
2. Dữ liệu người dùng không thể được kết hợp và chia sẻ giữa những người dùng có quyền.
3. Những người dùng cơ sở dữ liệu không nên truy cập cùng thông tin.
4. Thường có thể loại bỏ tình trạng dư thừa.

Gốc: **1**. ✔

### Câu 24 · I

Câu nào sau đây dùng để xoá bảng KhachHang ra khỏi một lược đồ cơ sở dữ liệu?

1. Delete table Khachhang
2. Drop table Khachhang
3. Cả 2 phương án: 1 và 2
4. Remove table KhachHang

Gốc: **2**. ✔

### Câu 25 · C

Cấu trúc của một mô hình quan hệ được định nghĩa bởi:

1. Quan hệ, bộ và thuộc tính
2. Bảng, dòng và cột
3. Tập tin, mẫu tin và trường.
4. Tất cả đều đúng.

Gốc: **4**. ✔

### Câu 26 · G

Câu truy vấn nào sau đây chứa một lỗi?

1. SELECT * FROM emp WHERE empid = 493945;
2. SELECT empid FROM emp WHERE empid= 493945;
3. SELECT empid WHERE empid = 56949 AND lastname = 'SMITH';
4. SELECT empid FROM emp;

Gốc: **3**. ✔

### Câu 27 · E

Cho lược đồ quan hệ D(H, K, I, Y, Z) và tập phụ thuộc hàm C={H K->I Z, K->Y , Y->H }. Phụ thuộc hàm nào sau đây không được suy diễn từ C:

1. H Y->I Z
2. K Z->H I
3. H K->Y H
4. K->H

Gốc: **1**. ✔ máy

### Câu 28 · G

Cho 1 bảng với cấu trúc sau: NhanVien(MaNV, TenNV, Luong, NgayBatDauVaoLam), Tạo câu truy vấn SQL để tìm nhân viên có lương cao nhất.

1. SELECT * FROM NhanVien ORDER BY Luong DESC;
2. SELECT top 1 * FROM NhanVien ORDER BY Luong;
3. SELECT top 1 * FROM NhanVien ORDER BY Luong DESC;
4. SELECT top 1 * FROM NhanVien;

Gốc: **3**. ✔ `TOP` là cú pháp SQL Server; MariaDB/MySQL dùng `LIMIT 1`.

### Câu 29 · G

Cho 1 bảng với cấu trúc sau: NhanVien(MaNV, TenNV, Luong, NgayBatDauVaoLam), Tạo câu truy vấn SQL để tìm tất cả các nhân viên bắt đầu vào làm việc trong năm 2005?

1. SELECT * FROM NhanVien WHERE NgayBatDauVaoLam=2005;
2. SELECT * FROM NhanVien WHERE NgayBatDauVaoLam>='01/01/2005';
3. SELECT * FROM NhanVien WHERE year(NgayBatDauVaoLam)=2005;
4. SELECT * FROM NhanVien WHERE NgayBatDauVaoLam< '01/01/2006';

Gốc: **3**. ✔

### Câu 30 · G

Cho 1 bảng với cấu trúc sau: NhanVien(MaNV, TenNV, Luong, NgayBatDauVaoLam). Tạo câu truy vấn SQL để tìm tất cả các nhân viên mà có ký tự đầu cuả tên là 'S'?

1. SELECT * FROM NhanVien WHERE TenNV IN ['S'];
2. SELECT * FROM NhanVien WHERE TenNV LIKE 'S%';
3. SELECT * FROM TenNV WHERE NhanVien LIKE 'S*';
4. SELECT EmpNo FROM NhanVien WHERE TenNV LIKE 'S';

Gốc: **2**. ✔

### Câu 31 · G

Cho 2 bảng sau:  
PhongBan(MaPB,TenPB,TruongPhong,DonVi, ViTri)  
NhanVien(MaNV, HoTen, MaPB,CongViec, NamSinh,Luong)  
Tạo truy vấn để liệt kê danh sách các phòng ban và họ tên trưởng phòng cuả phòng ban đó. Danh sách gồm MaPB, MaNV, HoTen.

1. Select n.MaPB, MaNV, Tennv From nhanvien n,phongban p Where n.manv=p.truongphong
2. Select n.MaPB, MaNV, Tennv From nhanvien n,phongban p Where n.mapb=p.mapb
3. Select n.MaPB, MaNV, Tennv From nhanvien n,phongban p Where n.mapb=p.mapb Group by n.MaPB, MaNV, Tennv
4. Select n.MaPB, MaNV, Tennv From nhanvien n,phongban p Where n.mapb=p.mapb Order by n.MaPB

Gốc: **1**. ✔

### Câu 32 · H

Cho bảng SanPham(MaSP, TenSP, DonGia) có khóa chính là [MaSP]. Tạo câu truy vấn để xem giá thấp nhất trong bảng SanPham là bao nhiêu?

1. Select DonGia from SanPham where DonGia = min;
2. Select min(DonGia) from SanPham;
3. Select min(DonGia) from SanPham where DonGia = min(DonGia);
4. Select DonGia from SanPham where DonGia = min(DonGia);

Gốc: **2**. ✔

### Câu 33 · I

Cho bảng sau:  
DonHang(MaDH,MaSP,SoLuong,GiaBan)  
Để tạo khoá chính cho bảng Donhang (khoá chính gồm 2 Field là MaDH và MaSP). Câu nào sau đây là đúng?

1. Alter table DonHang Add Primary Key (MaDH,MaSP)
2. Alter table DonHang Add Primary Key (DonHang,MaDH,MaSP)
3. Alter table DonHang Add Primary (MaDH,MaSP)
4. Alter table DonHang Add Key (MaDH,MaSP)

Gốc: **1**. ✔

### Câu 34 · H

Cho bảng sau:  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc, SoLuongTon)  
Cho biết có bao nhiêu sản phẩm thuộc nhóm hàng 'HW'?

1. Select sum(MaSP) From SanPham Where NhomHang='HW'
2. Select Count(*) From SanPham Where NhomHang='HW'
3. Select Count From SanPham Where NhomHang='HW'
4. Select Count * From SanPham Where NhomHang='HW'

Gốc: **2**. ✔

### Câu 35 · G

Cho bảng sau:  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc, SoLuongTon)  
Liệt kê danh sách các sản phẩm chưá trong kho số 3 và có Số Lượng Tồn lớn hơn 30?

1. Select * From SanPham
2. Select * From SanPham Where KhoHang=3 and SoLuongTon>30
3. Select * From SanPham Where KhoHang=3 or SoLuongTon>30
4. Select sum(MaSP) as SLTon From SanPham Where KhoHang=3 Group by MaSP Having SLTon>30

Gốc: **2**. ✔

### Câu 36 · G

Cho bảng sau:  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc, SoLuongTon)  
Liệt kê danh sách các sản phẩm không chưá trong kho số 3?

1. Select * From SanPham Where KhoHang<>3
2. Select * From SanPham Where KhoHang!=3
3. Cả 2 phương án: 1 và 2
4. Select * From SanPham here KhoHang not in 3

Gốc: **3**. ✔

### Câu 37 · G

Cho bảng sau:  
SinhVien(MaSV,MaKhoaHoc,SoDu)  
Liệt kê danh sách các sinh viên có số dư trong tài khoản lớn hơn bằng 100000 và nhỏ hơn bằng 500000?

1. Select * From SinhVien Where SoDu like 100000 and 500000
2. Select * From SinhVien Where SoDu Between 100000 and 500000
3. Select * From SinhVien Where SoDu in 100000 and 500000
4. Select * From SinhVien Where SoDu Having 100000 and 500000

Gốc: **2**. ✔

### Câu 38 · H

Cho bảng SinhVien(MaSV,TenSV,ChuyenNganh) với khóa chính là [Masv, ChuyenNganh]. Các sinh viên có thể học nhiều chuyên ngành khác nhau. Tạo câu truy vấn liệt kê danh sách các sinh viên không thuộc chuyên ngành CNTT.

1. SELECT * FROM SinhVien HAVING ChuyenNganh <> 'CNTT"
2. SELECT * FROM SinhVien GROUP BY ChuyenNganh HAVING ChuyenNganh <> 'CNTT"
3. SELECT * FROM SinhVien WHERE MaSV NOT IN (SELECT MaSV FROM SinhVien WHERE ChuyenNganh = 'CNTT')
4. SELECT * FROM SinhVien WHERE MaSV NOT IN (SELECT MaSV FROM SinhVien Having ChuyenNganh = 'CNTT')

Gốc: **3**. ✔

### Câu 39 · H

Cho bảng SinhVien(MaSV,TenSV,ThanhPho,ChuyenNganh) với khóa chính là [Masv, ChuyenNganh]. Các sinh viên có thể học nhiều chuyên ngành khác nhau. Cho câu lệnh SELECT của SQL sau:  
Select MaSV, ChuyenNganh From SinhVien GROUP BY MaSV, ChuyenNganh HAVING ThanhPho='VungTau' Chọn câu trả lời đúng?

1. Câu lệnh trên bị lỗi.
2. Trả về danh sách gồm MaSV, ChuyenNganh của các sinh viên có thành phố là VungTau.
3. Trả về một bảng gồm các chuyên ngành của từng sinh viên.
4. Trả về 1 dòng gồm MaSV, ChuyenNganh của sinh viên có thành phố là VungTau.

Gốc: **1**. ✔

### Câu 40 · F

Cho bảng T(P,O,C) và các phụ thuộc hàm sau: P->O, P->C, C->O. Loại phụ thuộc hàm tồn tại trong lược đồ CSDL trên:

1. Phụ thuộc bắc cầu.
2. Phụ thuộc riêng phần.
3. Phụ thuộc đầy đủ.
4. Phụ thuộc hàm hiển nhiên.

Gốc: **1**. ✔ máy

### Câu 41 · E

Cho bảng TT {Q , I , C , E , B } và tập phụ thuộc hàm sau:Q-> E,B; E-> I,C; Q,C-> I; Bao đóng của {I E B} là:

1. {I C E B}
2. {B E C Q}
3. {Q E I C}
4. {Q I C E}

Gốc: **1**. ✔ máy

### Câu 42 · E

Cho bảng TT {Q , K , J , U , H } và tập phụ thuộc hàm sau: Q-> U,H; U-> K,J; Q,J-> K; Bao đóng của {Q U} là:

1. {Q K J U H}
2. {K J U H}
3. {Q K U H}
4. {Q K J U}

Gốc: **1**. ✔ máy

### Câu 43 · E

Cho bảng TT {V , S , J , A , E , D , N } và tập phụ thuộc hàm sau: V, S-> D, N; E-> V , S, J; J, D-> A, N; A, N,J-> D; V, N, S-> E; Bao đóng của {V S} là:

1. {V S J A N E D}
2. {V S J N E D}
3. {V S J A N E}
4. {V J A N E D}

Gốc: **1**. ✔ máy

### Câu 44 · E

Cho bảng Z(U, B, Q, T, A) và tập phụ thuộc hàm sau: H={ U->B Q; Q T->A; U Q-A; B->T; A->U B } Có 4 khóa dự tuyển trong Z là:

1. U; BQ; Q T; A
2. T; Q U; T U; Q
3. Q; U B; Q T ; A
4. T; B Q U; Q T ; U A

Gốc: **1**. ✔ máy

### Câu 45 · G

Cho bảng:

```
NhanVien
MaNV  TenNV
1     An
2     Hoa
```

Cho câu truy vấn sau SELECT * FROM NhanVien, thứ tự các dòng trả về sẽ dựa trên?

1. Không có thứ tự.
2. Thứ tự dựa trên khóa chính.
3. Theo giá trị của cột MaNV, rồi đến cột TenNV
4. Dựa vào thứ tự của các dòng khi chèn vào bảng, dòng nào chèn trước sẽ xếp trước.

Gốc: 2. ❌ Sai, đáp án đúng **1**. Không có `ORDER BY` thì SQL **không đảm bảo thứ tự** dòng; quan hệ là tập hợp, các bộ không có thứ tự. Đáp án gốc dựa vào thói quen của SQL Server (thường trả theo khóa chính).

### Câu 46 · G

Cho biết kết quả của câu truy vấn bằng SQL sau ?  
Select customer_name, telephone from customers where city in (‘Boston’,’New York’,’Denver’);

1. Danh sách các customer_name và telephone của tất cả các khách hàng có trong bảng customers.
2. Danh sách các customer_name và telephone của tất cả các khách hàng đang sống ở Boston, New York hoặc Denver.
3. Danh sách các customer_name của tất cả các khách hàng đang sống ở Boston, New York hoặc Denver.
4. Danh sách các customer_name và telephone của tất cả các khách hàng đang sống ở Boston và New York và Denver.

Gốc: **2**. ✔

### Câu 47 · G

Cho biết kết quả của câu truy vấn bằng SQL sau ?  
Select item_no, description from item where weight > 100 and weight < 200;

1. Danh sách các item_no và description của tất cả các món mà có trọng lượng (weight) nhỏ hơn 100.
2. Danh sách các item_no của tất cả các món mà có trọng lượng từ 101 đến 199..
3. Danh sách của tất cả các món mà có trọng lượng lớn hơn 200.
4. Danh sách các item_no và description của tất cả các món mà có trọng lượng từ 101 đến 199..

Gốc: **4**. ✔

### Câu 48 · H

Cho biết kết quả của câu truy vấn bằng SQL sau ?  
Select min(MoTaSanPham) from SanPham;

1. Trả về giá trị nhỏ nhất của cột MoTaSanPham.
2. Câu lệnh trên bị lỗi.
3. Không có câu nào đúng.
4. Trả về dòng có ký tự chữ cái đầu tiên theo thứ tự abc của cột MoTaSanPham trong bảng SanPham.

Gốc: 4. ❌ Sai, đáp án đúng **1**. `MIN` trên cột chuỗi trả về **một giá trị** nhỏ nhất theo thứ tự từ điển, không trả về cả dòng.

### Câu 49 · H

Cho biết kết quả của câu truy vấn bằng SQL sau ?  
Select sum(DonGia) as TongDonGia from SanPham where LoaiSanPham = ‘Cotton’;

1. Trả về tổng đơn giá của tất cả các sản phẩm mà có lọai sản phẩm là Cotton.
2. Trả về tổng đơn giá của tất cả các sản phẩm.
3. Trả về đơn giá của bất kỳ sản phẩm nào có trong bảng SanPham.
4. Trả về đơn giá của sản phẩm đầu tiên mà có lọai sản phẩm là "Cotton" trong bảng SanPham.

Gốc: **1**. ✔

### Câu 50 · H

Cho các bảng sau:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho câu truy vấn SQL sau:  
SELECT TenSV, AVG(Diem) FROM SinhVien s,KetQua k WHERE s.MaSV=k.MaSV GROUP BY TenSV HAVING avg(Diem) >70 Kết quả nào sau đây là đúng cho câu truy vấn trên?

1. Câu truy vấn trên không đúng cú pháp.
2. Câu truy vấn trên trả về tên sinh viên và điểm trung bình cuả sinh viên đó.
3. Câu truy vấn trên trả về Tên của những sinh viên có điểm trung bình lớn hơn 70.
4. Tất cả đều sai.

Gốc: **3**. ✔

### Câu 51 · I

Cho các bảng sau:  
KhachHang (MaKH, TenKH, ThanhPho)  
SanPham(MaSP, TenSP, SoLuong, DonGia)  
DaiLy (MaDL, TenDL, ThanhPho, HueHong)  
DatHang (MaDH, NgayDH, MaKH, MaDL, MaSP, SoLuong, ThanhTien). Chọn câu lệnh SQL để giải quyết câu truy vấn sau:  
Tăng giá cuả mỗi sản phẩm trong bảng SanPham lên 10% cho tất cả các sản phẩm mà khách hàng 'C01' đặt mua.

1. Update SanPham set DonGia= DonGia * 1.1 where DatHang.MaKH = 'C01';
2. Update SanPham, DatHang set SanPham.DonGia = SanPham.DonGia * 10% where DatHang.MaKH = 'C01';
3. Update SanPham set DonGia = 1.1 * DonGia where MaSP in (select MaSP from DatHang where MaKH = 'C01');
4. Update SanPham set DonGia = 0.1 * DonGia where MaSP in (select MaSP from DatHang where MaKH = 'C01');

Gốc: **3**. ✔

### Câu 52 · H

Cho các bảng sau:  
KhachHang (MaKH, TenKH, ThanhPho)  
SanPham(MaSP, TenSP, SoLuong, DonGia)  
DaiLy (MaDL, TenDL, ThanhPho, HueHong)  
DatHang (MaDH, NgayDH, MaKH, MaDL, MaSP, SoLuong, ThanhTien)  
Chọn câu lệnh SQL để giải quyết câu query sau. Liệt kê danh sách tên các khách hàng đặt mua sản phẩm 'P02' hoặc đặt mua thông qua đaị lý 'A04'.

1. Select TenKH from KhachHang where MaKH in (select MaKH from DatHang where MaSP = 'P02' OR MaDL = 'A04')
2. Select TenKH from KhachHang where MaKH in (select o1.MaKH from DatHang o1, DatHang o2 Where o1.MaSP = 'P02' and o2.MaDL = 'A04' and o1.MaSP = o2.MaSP);
3. Select TenKH from KhachHang c, DatHang o1, DatHang o2 where c.MaKH = o1.MaKH and c.MaKH = o2.MaKH and MaSP = 'P02' and MaDL = 'A04';
4. Select TenKH from KhachHang c, DatHang o1, DatHang o2 where MaSP = 'P02' and MaDL = 'A04';

Gốc: **1**. ✔

### Câu 53 · H

Cho các lựơc đồ quan hệ sau:  
NhaCungCap(MaNCC,TenNCC,ThanhPho)  
SanPham(MaSP,TenSP,Mau)  
CungCap(MaNCC,MaSP,SoLuong)  
Hãy cho biết ý nghĩa của lệnh truy vấn sau:  
Select TenNCC From NhaCungCap X Where Not Exists (Select * From CungCap Y Where X.MaNCC = Y.MaNCC)

1. Trả về tên cuả nhà cung cấp mà không tồn tại trong cơ sở dữ liệu.
2. Trả về tên cuả nhà cung cấp mà không cung cấp bất kỳ sản phẩm nào.
3. Trả về tên cuả nhà cung cấp mà không cung cấp tất cả các sản phẩm.
4. Không có phương án nào.

Gốc: **2**. ✔

### Câu 54 · E

Cho các phụ thuộc hàm (H I-> D, D-> P) của lược đồ quan hệ N(H I D P), phụ thuộc hàm H-> P có thể được suy ra nhờ vào:

1. Luật phản xạ
2. Luật thêm vào
3. Luật bắc cầu
4. Tất cả điều sai.

Gốc: **4**. ✔ máy

### Câu 55 · E

Cho các phụ thuộc hàm sau F= (Z Q-> A N C, Z-> C), của lược đồ quan hệ B = (Z,Q,A,N,C) ta có thể suy ra:

1. Z là khóa của lược đồ quan hệ B
2. Không có câu nào đúng.
3. Q C là khóa của lược đồ quan hệ B
4. Z Q là khóa của lược đồ quan hệ B

Gốc: **4**. ✔ máy

### Câu 56 · E

Cho các phụ thuộc hàm{B Q-> L, L-> H} của lược đồ quan hệ S(B Q L H), phụ thuộc hàm B-> H có thể được suy ra nhờ vào:

1. Luật phản xạ
2. Luật thêm vào
3. Luật bắc cầu
4. Tất cả điều sai.

Gốc: **4**. ✔ máy

### Câu 57 · H

Cho CSDL gồm các bảng sau:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho câu truy vấn SQL sau:  
SELECT TenMH FROM MonHoc s,KetQua k WHERE s.MaMH=k.MaMH GROUP BY TenMH HAVING Diem >70 Chọn câu trả lời đúng?

1. Câu truy vấn trên bị lỗi.
2. Câu truy vấn trên trả về danh sách tất cả các tên môn học.
3. Câu truy vấn trên trả về danh sách tất cả các tên môn học mà sinh viên học có điểm lớn hơn 70.
4. Câu truy vấn trên trả về danh sách tất cả các tên môn học mà sinh viên học có điểm trung bình lớn hơn 70.

Gốc: **1**. ✔

### Câu 58 · G

Cho CSDL gồm các bảng sau:  
KhachHang(MaKH, TenKH, ThanhPho)  
SanPham(MaSP, TenSP, SoLuong, DonGia)  
DaiLy (MaDL, TenDL, ThanhPho, HueHong)  
DatHang (MaDH, NgayDH, MaKH, MaDL, MaSP, SoLuong, ThanhTien)  
Chọn câu lệnh SQL để giải quyết câu truy vấn sau:  
Liệt kê danh sách tên các khách hàng mua sản phẩm 'P02'

1. Select TenKH from KhachHang c, DatHang o where o.MaSP = 'P02';
2. Select TenKH from KhachHang c where DatHang.MaSP = 'P02';
3. Select TenKH from KhachHang c, DatHang o where c.MaKH = o.MaKH and o.MaSP = 'P02';
4. Select TenKH from SanPham where MaSP = 'P02';

Gốc: **3**. ✔

### Câu 59 · H

Cho CSDL gồm các bảng sau:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho 2 câu truy vấn SQL sau:  
SELECT MaSV FROM SinhVien WHERE MaSV not in (Select MaSV from KetQua where MaMH='CSDL') SELECT MaSV FROM SinhVien s WHERE not exists (Select MaSV from KetQua d where MaMH='CSDL' and s.masv=d.masv) Chọn câu trả lời đúng?

1. Câu truy vấn thứ nhất sẽ trả về số bộ nhiều hơn câu truy vấn thứ hai.
2. Câu truy vấn thứ nhất sẽ trả về số bộ ít hơn câu truy vấn thứ hai.
3. Cả hai câu truy vấn trên cho cùng một kết quả.
4. Câu truy vấn thứ hai bị lỗi.

Gốc: **3**. ✔

### Câu 60 · G

Cho CSDL gồm các bảng sau:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho câu truy vấn SQL sau:  
SELECT TenSV FROM SinhVien s,KetQua k WHERE s.MaSV =k.MaSV and Diem is null Chọn câu trả lời đúng?

1. Câu truy vấn trên không hợp lệ.
2. Nếu sinh viên nào bị trùng tên thì không in ra được kết quả.
3. Câu truy vấn trên trả về danh sách các tên sinh viên mà chưa có cho điểm của một hoặc vài môn học nào đó.
4. Câu truy vấn trên trả về danh sách các tên sinh viên mà chưa có cho điểm tất cả các môn học nào đó.

Gốc: **3**. ✔

### Câu 61 · H

Cho CSDL gồm các bảng sau:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho câu truy vấn SQL sau:  
SELECT TenSV,Avg(Diem) FROM SinhVien s,KetQua k WHERE s.MaSV =k.MaSV Chọn câu trả lời đúng?

1. Câu truy vấn trên bị lỗi, không thể thực hiện được.
2. Câu truy vấn trên trả về danh sách các tên sinh viên và điểm trung bình của từng sinh viên đó.
3. Câu truy vấn trên trả về danh sách các tên sinh viên và điểm của từng môn học.
4. Tất cả đều sai.

Gốc: **1**. ✔

### Câu 62 · H

Cho CSDL gồm các bảng:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho 2 câu truy vấn SQL sau:  
SELECT MaSV FROM SinhVien WHERE MaSV not in (Select MaSV from KetQua where MaMH='CSDL') SELECT MaSV FROM SinhVien WHERE not exists (Select MaSV from KetQua where MaMH='CSDL' ) Chọn câu trả lời đúng?

1. Câu truy vấn thứ nhất sẽ trả về số bộ nhiều hơn câu truy vấn thứ hai.
2. Câu truy vấn thứ nhất sẽ trả về số bộ ít hơn câu truy vấn thứ hai.
3. Cả hai câu truy vấn trên cho cùng một kết quả.
4. Câu truy vấn thứ hai bị lỗi, không thể thực thi được.

Gốc: **1**. ✔ Nói chặt là "nhiều hơn hoặc bằng": nếu không ai học CSDL thì hai câu cho cùng kết quả.

### Câu 63 · H

Cho CSDL gồm các bảng:  
SinhVien(MaSV,TenSV,DiaChi,MaKhoaHoc)  
KetQua(MaSV,MaMH,Diem)  
MonHoc(MaMH,TenMH)  
Cho câu truy vấn SQL sau:  
SELECT TenMH, count(*) FROM MonHoc s,KetQua k WHERE s.MaMH=k.MaMH And Diem>40 And k.MaMH in(Select MaMH From KetQua Group by MaMH Having count(*)>5) GROUP BY TenMH Chọn câu trả lời đúng?

1. Danh sách các tên môn học có trên 5 sinh viên học.
2. Trả về tên môn học và số sinh viên tham gia học. Mỗi môn học có nhiều hơn 5 sinh viên học và có điểm lớn hơn 40.
3. Câu truy vấn trên bị lỗi.
4. Danh sách các tên môn học có trên 5 sinh viên học mà có điểm lớn hơn 40.

Gốc: **2**. ✔

### Câu 64 · H

cho hai quan hệ C (N, W) và A (W, D) và các câu query sau:  
P:  
SELECT N FROM C, A WHERE C.W=A.W; và T:  
SELECT N FROM C WHERE W in (SELECT W From A); Câu nào sau đây là đúng?

1. P và T trả về kết quả như nhau.
2. P và T trả về kết quả khác nhau
3. Kết quả cuả P luôn luôn chứa kết quả cuả T.
4. Kết quả cuả T luôn luôn chứa kết quả cuả P.

Gốc: **3**. ✔ P lặp N theo số dòng khớp ở A; T cho mỗi bộ của C một lần. Xét như tập hợp thì hai kết quả bằng nhau.

### Câu 65 · F

Cho lược đồ B(P, Z, X, E) đạt BCNF, có khóa chính là P. Phụ thuộc hàm nào sau đây không là của B?

1. {P} -->{Z, X, E}
2. {Z} -->{Z}
3. {E}-->{Z}
4. {P} --> {P}

Gốc: **3**. ✔

### Câu 66 · G

Cho lược đồ Cơ Sở Dữ liệu sau:  
NhanVien ( MaNV, HoNV, TenNV, DiaChi, ThanhPho )  
KhachHang( MaKH, TenKH, DiaChi, ThanhPho, SoDu, GioiHanTinDung)  
HoaDon( MaHD, NgayLapHoaDon, MaKH, MaNV)  
ChiTietHoaDon (MaHD, MaSP, SoLuong,GiaBan )  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc)  
Dựa vào lược đồ Cơ Sở Dữ liệu trên,Hãy liệt kê tất cả các thông tin Khách hàng có giới hạn tín dụng là 7500.

1. SELECT MaNV WHERE GioiHanTinDung=7500
2. SELECT KhachHang WHERE GioiHanTinDung=’7500’
3. SELECT * From KhachHang WHERE GioiHanTinDung=7500
4. SELECT MaKH WHERE GioiHanTinDung=7500

Gốc: **3**. ✔

### Câu 67 · H

Cho lược đồ Cơ sở dữ liệu sau:  
SinhVien(MaSV, HoSV, TenSV, Phai, NgaySinh, DiaChi, DienThoai, MaLop)  
Lop(MaLop, TenLop, MaKhoa, GVCN)  
KetQua(MaSV, MaMH, LanThi, Diem)  
MonHoc(MaMH, TenMH, SoTinChi)  
Liệt kê danh sách các sinh viên có điểm điểm trung bình cao nhất. Danh sách gồm (MaSV, HoSV, TenSV,DiemTrungBinh)?

1. Select Top 1 K.MaSV, HoSV, TenSV,DiemTrungBinh=Avg(Diem) From SinhVien S, KetQua K Where S.MASV=K.MASV Group by K.MaSV, HoSV, TenSV
2. Select K.MaSV, HoSV, TenSV,DiemTrungBinh=Avg(Diem) From SinhVien S, KetQua K Where S.MASV=K.MASV And DiemTrungBinh>=ALL(Select Avg(Diem) From KetQua Group by MaSV )
3. Select K.MaSV, HoSV, TenSV,DiemTrungBinh=Avg(Diem) From SinhVien S, KetQua K Where S.MASV=K.MASV And DiemTrungBinh>=ALL(Select Avg(Diem) From KetQua Group by MaSV ) Group by K.MaSV, HoSV, TenSV
4. Select K.MaSV, HoSV, TenSV,DiemTrungBinh=Avg(Diem) From SinhVien S, KetQua K Where S.MASV=K.MASV Group by K.MaSV, HoSV, TenSV Having avg(diem)>=ALL(Select Avg(Diem) From KetQua Group by MaSV )

Gốc: **4**. ✔ `DiemTrungBinh=Avg(Diem)` là cách đặt tên cột của SQL Server; chuẩn SQL viết `AVG(Diem) AS DiemTrungBinh`.

### Câu 68 · H

Cho lược đồ Cơ sở dữ liệu sau:  
SinhVien(MaSV, HoSV, TenSV, Phai, NgaySinh, DiaChi, DienThoai, MaLop)  
Lop(MaLop, TenLop, MaKhoa, GVCN)  
KetQua(MaSV, MaMH, LanThi, Diem)  
MonHoc(MaMH, TenMH, SoTinChi)  
Tạo query để tính sỉ số thực trên từng lớp. Danh sách bao gồm: MaLop, TenLop và SiSo ?

1. Select S.Malop,TenLop,SiSo=Sum(MaSV) From Lop L, SinhVien S Group by S.Malop,TenLop
2. Select S.Malop,TenLop,SiSo=Sum(MaSV) From Lop L, SinhVien S Where L.Malop=S.MaLop Group by S.Malop,TenLop
3. Select S.Malop,TenLop,SiSo=Count(MaSV) From Lop L, SinhVien S Where L.Malop=S.MaLop Group by S.Malop,TenLop
4. Select S.Malop,TenLop,SiSo=Count(SinhVien) From Lop L, SinhVien S Where L.Malop=S.MaLop Group by S.Malop,TenLop

Gốc: **3**. ✔ `SiSo=Count(MaSV)` là cú pháp SQL Server, chuẩn SQL viết `COUNT(MaSV) AS SiSo`.

### Câu 69 · H

Cho lược đồ Cơ sở dữ liệu sau:  
SinhVien(MaSV, HoSV, TenSV, Phai, NgaySinh, DiaChi, DienThoai, MaLop)  
Lop(MaLop, TenLop, MaKhoa, GVCN)  
KetQua(MaSV, MaMH, LanThi, Diem)  
MonHoc(MaMH, TenMH, SoTinChi)  
Liệt kê danh sách các sinh viên gồm (MaSV, HoSV, TenSV) đăng ký ít nhất là 3 môn học.

1. Select K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MASV=K.MASV And count(MaMH)>=3
2. Select K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MaSV=K.MaSV Having count(MaMH)>=3
3. Select K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MaSV=K.MaSV Group by K.MaSV, HoSV, TenSV Having count(MaMH)>=3
4. Select K.MaSV, HoSV, TenSV From SinhVien S, KetQua K Where S.MASV=K.MASV And count(MaMH)>=3 Group by K.MaSV, HoSV, TenSV

Gốc: **3**. ✔

### Câu 70 · G

Cho lược đồ CSDL gồm các bảng sau:  
KhachHang(MaKH, TenKH, ThanhPho)  
SanPham(MaSP, TenSP, SoLuong, DonGia)  
DaiLy (MaDL, TenDL, ThanhPho, HueHong)  
DatHang(MaDH, NgayDH, MaKH, MaDL, MaSP, SoLuong, ThanhTien)  
Chọn câu lệnh SQL để giải quyết câu truy vấn sau. Liệt kê tên các sản phẩm mà có từ hai khách hàng trở lên đặt hàng.

1. Select TenSP from SanPham where MaSP in (select MaSP from DatHang where MaKH = 'c01' and MaKH = 'c02');
2. Select TenSP from SanPham where MaSP in (select o1.MaSP from DatHang o1, DatHang o2 where o1.MaKH = 'c01' and o2.MaKH = 'c02' and o1.MaSP = o2.MaSP);
3. Select TenSP from SanPham p, DatHang o1, DatHang o2 where p.MaSP = o1.MaSP and p.MaSP = o2.MaSP;
4. Select distinct TenSP from SanPham p, DatHang o1, DatHang o2 where p.MaSP = o1.MaSP and p.MaSP = o2.MaSP and o1.MaKH <> o2.MaKH;

Gốc: **4**. ✔

### Câu 71 · H

Cho lược đồ CSDL sau:  
NhanVien ( MaNV, HoNV, TenNV, DiaChi, ThanhPho )  
KhachHang( MaKH, TenKH, DiaChi, ThanhPho, SoDu, GioiHanTinDung)  
HoaDon( MaHD, NgayLapHoaDon, MaKH, MaNV)  
ChiTietHoaDon (MaHD, MaSP, SoLuong,GiaBan )  
SanPham(MaSP,MoTa, NhomHang, KhoHang,GiaGoc)  
Dựa vào lược đồ Cơ Sở Dữ liệu trên, Liệt kê ra sản phẩm có giá lớn nhất?

1. Select * From SanPham Where GiaGoc=Max(GiaGoc)
2. Select * From SanPham Where GiaGoc=(Select Max(GiaGoc) From SanPham)
3. Select Top 1 * From SanPham Order by GiaGoc
4. Tất cả các phương án trên là đúng.

Gốc: **2**. ✔

### Câu 72 · F

Cho lược đồ quan hệ R(patient, consultant, hospital, address, date, time) với Khoa chính: (patient, consultant). Xác định dạng chuẩn cao nhất của R?

1. Dạng chuẩn 3 (3NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 1(1NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: 2. ⚠ Đề không cho tập phụ thuộc hàm nên không xác định được dạng chuẩn.

### Câu 73 · H

Cho lược đồ quan hệ gồm:  
NhaCungCap(MaNCC,TenNCC,ThanhPho)  
HangHoa(MaHang,TenHang,MauSac)  
CungUng(MaNCC,MaHang,SoLuong)  
Dùng SQL để tạo câu truy vấn sau: Liệt kê danh sách gồm MaHang,TenHang và số nhà cung cấp đến từ Atlanta mà cung cấp các sản phẩm có số lượng >100?

1. Select Y.MaHang, Y.TenHang, Count(*) From NhaCungCap X, HangHoa Y, CungUng Z Where X.MaNCC = Z.MaNCC and Z.MaHang = Y.MaHang and X.ThanhPho= 'Atlanta' and Z.SoLuong > 100;
2. Select Y.MaHang, Y.TenHang, Count(*) From NhaCungCap X, HangHoa Y, CungUng Z Where X.MaNCC = Z.MaNCC and Z.MaHang = Y.MaHang and X.ThanhPho= 'Atlanta' Group by Y.MaHang, Y.TenHang Having Count(*) > 100 Order by Y.MaHang ;
3. Select Y.MaHang, Y.TenHang, Count(*) From NhaCungCap X, HangHoa Y, CungUng Z Where X.MaNCC = Z.MaNCC and Z.MaHang = Y.MaHang and X.ThanhPho= 'Atlanta' and Z.SoLuong > 100 Group by Y.MaHang, Y.TenHang Order by Y.MaHang ;
4. Select Y.MaHang, Y.TenHang, Count(*) From NhaCungCap X, HangHoa Y, CungUng Z Where X.MaNCC = Z.MaNCC and Z.MaHang = Y.MaHang and X.ThanhPho= 'Atlanta' and Z.SoLuong > 100 Order by Y.MaHang ;

Gốc: **3**. ✔

### Câu 74 · H

Cho lược đồ quan hệ gồm:  
NhaCungCap(MaNCC,TenNCC,ThanhPho)  
HangHoa(MaHang,TenHang,MauSac)  
CungUng(MaNCC,MaHang,SoLuong)  
Tạo câu truy vấn SQL để tìm các sản phẩm được cung ứng bởi tất cả các nhà cung cấp.

1. Select MaHang From CungUng Group By MaHang Having Count(*) = (Select Max(Count(*)) From CungUng Group By MaHang)
2. Select Max(X.MaHang) From CungUng X, NhaCungCap Y Where X.MaNCC = Y.MaNCC
3. Select P.MaHang From HangHoa P, CungUng S Where P.MaHang = S.MaHang
4. Select MaHang From CungUng Group By MaHang Having Count(*) = (Select Count(*) From NhaCungCap)

Gốc: **4**. ✔

### Câu 75 · H

Cho lược đồ quan hệ gồm:  
NhaCungCap(MaNCC,TenNCC,ThanhPho)  
HangHoa(MaHang,TenHang,MauSac)  
CungUng(MaNCC,MaHang,SoLuong)  
Tạo câu truy vấn SQL để tính tổng số lượng của từng sản phẩm đã cung ứng?

1. Select MaHang,sum(SoLuong) From CungUng Group By MaHang;
2. Select MaNCC, MaHang, sum(SoLuong) From HangHoa H, CungUng C Where H.MaHang = C.MaHang Group by MaNCC, MaHang;
3. Select MaHang,SoLuong From CungUng;
4. Select sum(SoLuong) From CungUng;

Gốc: **1**. ✔

### Câu 76 · H

Cho lược đồ quan hệ gồm:  
PhongBan(MaPB,TenPB,NganSach)  
NhanVien(MaNV,TenNV,ThanhPho,Luong,MaPB)  
Sùng SQL để tạo câu truy vấn sau: Liệt kê tên các phòng ban có ngân sách ít hơn tổng tiền lương cuả các nhân viên làm việc trong phòng ban đó?

1. Select TenPB From PhongBan P, NhanVien N Where N.MaPB=P.MaPB AND NganSach <Luong
2. Select TenPB From PhongBan P Where NganSach< (Select sum(Luong) From NhanVien N Where N.MaPB = P.MaPB)
3. Select TenPB From PhongBan Where NganSach< (Select sum(Luong) From NhanVien)
4. Select TenPB From PhongBan P, NhanVien N Where N.MaPB=P.MaPB AND NganSach <(Select sum(Luong) From NhanVien Group By MaPB)

Gốc: **2**. ✔

### Câu 77 · F

Cho lược đồ quan hệ Q(A,B,C,D) và tập phụ thuộc hàm F={AB->C, B->D,BC->A}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **1**. ✔ máy

### Câu 78 · F

Cho lược đồ quan hệ Q(A,B,C,D) và tập phụ thuộc hàm F={AB->C, D->B,C->ABD}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **3**. ✔ máy

### Câu 79 · E

Cho lược đồ quan hệ Q(A,B,C,D) và tập phụ thuộc hàm F={AB->CD, B->C,C->D}. Phụ thuộc hàm nào là dư thưà?

1. AB->CD
2. B->C
3. C->D
4. Không có phụ thuộc hàm dư thưà.

Gốc: **1**. ✔ máy

### Câu 80 · F

Cho lược đồ quan hệ Q(A,B,C,D,E,G) và tập phụ thuộc hàm F={A->BC, C->DE,E->G}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: 1. ❌ Sai, đáp án đúng **2**. Khóa là A (một thuộc tính) nên không có phụ thuộc riêng phần → đạt 2NF; C→DE, E→G bắc cầu nên chưa đạt 3NF.

### Câu 81 · F

Cho lược đồ quan hệ Q(A,B,C,D,E,G,H) và tập phụ thuộc hàm F={A->BC,D->E,H->G}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **1**. ✔ máy

### Câu 82 · F

Cho lược đồ quan hệ Q(A,B,C,D,E,G,H) và tập phụ thuộc hàm F={C->AB,D->E,B->G}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **1**. ✔ máy

### Câu 83 · F

Cho lược đồ quan hệ Q(A,B,C,D,E,I) và tập phụ thuộc hàm F={ACD->EBI, CE->AD}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **4**. ✔ máy

### Câu 84 · F

Cho lược đồ quan hệ Q(C,S,Z) và tập phụ thuộc hàm F={CS->Z,Z->C}. Hỏi Q đạt dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **3**. ✔ máy

### Câu 85 · E

Cho lược đồ quan hệ R và tập các phụ thuộc hàm F={AB->E, AG->I, BE->I, E->G, GI->H}. Phụ thuộc hàm nào sau đây được suy ra từ F?

1. AB->GH
2. A->G
3. B->I
4. A->I

Gốc: **1**. ✔ máy

### Câu 86 · E

Cho lược đồ quan hệ R(A,B,C,D) và tập phụ thuộc hàm F={A->BC, B->D,AB->D}. Phụ thuộc hàm nào là dư thưà?

1. A->BC
2. B->D
3. AB->D
4. Không có phụ thuộc hàm dư thưà.

Gốc: **3**. ✔ máy

### Câu 87 · E

Cho lược đồ quan hệ R(B,K,Q,A,O) với tập phụ thuộc hàm F={BK->QO, K->A, A->B}. Phụ thuộc hàm nào sau đây không được dẫn xuất ra từ F?

1. K->AQO
2. B->KQO
3. A->QO
4. K->B

Gốc: 2. ⚠ Cả 2 (B→KQO) và 3 (A→QO) đều không suy ra được, vì A⁺ = {A, B}. Đề có hai đáp án.

### Câu 88 · E

Cho lược đồ quan hệ R(Emp#,Dept#,City) và khóa K(Emp#,Dept#), tập phụ thuộc hàm F:  
F = {Emp#-> City, Emp#-> Dept#, Dept#-> City, Emp#,Dept#-> City}, Tập phụ thuộc hàm nào sau đây là phủ tối thiểu của F?

1. {Emp#, Dept#-> City, Emp#-> Dept}
2. {Emp#-> Dept#, Dept#-> City}
3. {Emp#-> City, Dept#-> City}
4. {Emp#-> City, Emp#-> Dept#}

Gốc: **2**. ✔ máy

### Câu 89 · E

Cho lược đồ quan hệ R(I,V,H,P,O,F,M) với tập phụ thuộc hàm F={IV->FM, O->IVH, HF->PM, HPM->F, IVM->O}. Bao đóng của {I V} là:

1. {I H P M O F}
2. {I V H P M O F}
3. {I V H M O F}
4. {I V H P M O}

Gốc: **2**. ✔ máy

### Câu 90 · E

Cho lược đồ quan hệ R(J, F, Z, G) với tập phụ thuộc hàm F={J F->Z G, F Z->J G}. Bao đóng của {J F} là:

1. {J F Z}
2. {G J Z}
3. {J F G}
4. {F Z J G}

Gốc: **4**. ✔ máy

### Câu 91 · E

Cho lược đồ quan hệ R(N,W,R,B,C) với tập phụ thuộc hàm F={N->W, W->R, N->B, C->N, B->C}. Tập thuộc tính nào sau đây không phải là khóa?

1. B
2. W, R
3. N
4. C

Gốc: **2**. ✔ máy

### Câu 92 · E

Cho lược đồ quan hệ R(P, G, I, F, O) với tập phụ thuộc hàm F={P->G, G->I, GI->P, P->F, O->P, F->O}. Tập thuộc tính nào sau đây không phải là khóa?

1. G, I
2. F
3. P
4. O

Gốc: **1**. ✔ máy

### Câu 93 · E

Cho lược đồ quan hệ R(V,Z,W,Y,F) với tập phụ thuộc hàm F={UX->VB, X->N, N->U}. Phụ thuộc hàm nào sau đây không được suy diễn từ F:

1. VZ->V
2. VY->WZ
3. ZW->YF
4. Z->F

Gốc: 2. ⚠ Tập F (có U, X, N, B) không khớp lược đồ R(V,Z,W,Y,F). Với F này thì 2, 3, 4 đều không suy ra được; chỉ VZ→V (hiển nhiên) suy ra được.

### Câu 94 · E

Cho lược đồ quan hệ R(W,B,F,K,A) với tập phụ thuộc hàm F={WB->F, FK->A, F->W, A->K}. Bao đóng của tập thuộc tính {W, B, A} đối với F là:

1. {W B A}
2. {W B A K}
3. {W B F K A}
4. {W B A F}

Gốc: **3**. ✔ máy

### Câu 95 · E

Cho lược đồ quan hệ sau: Sach(TenSach,TacGia,NamXB,NhaXB) Chúng ta có thể suy ra phụ thuộc hàm:

1. TacGia,NhaXB-> NhaXB
2. TacGia-> NhaXB
3. TenSach-> TacGia
4. NamXB-> NhaXB

Gốc: **1**. ✔

### Câu 96 · C

Cho mô hình thực thể kết hợp (Mô hình ER) như hình bên. Hãy chuyển từ mô hình ER sang lược đồ Cơ sở dữ liệu?

*(Hình bên bị mất trong bản PDF nén.)*

1. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học, mã môn học) Môn học(Mã môn học, tên môn học, thời lượng) Khoá chính là Mã môn học Với: khoá chính cuả bảng học viên là Mã học viên và khoá chính cuả bảng môn học là Mã môn học.
2. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học,Mã môn học) Môn học(Mã môn học, tên môn học, thời lượng, Mã học viên) Với: khoá chính cuả bảng học viên là Mã học viên, Mã môn học và khoá chính cuả bảng môn học là Mã môn học, Mã học viên.
3. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học) Môn học(Mã môn học, tên môn học, thời lượng) GhiDanh(Mã học viên, Mã môn học) Với: khoá chính cuả bảng học viên là Mã học viên và khoá chính cuả bảng môn học là Mã môn học.
4. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học) Môn học(Mã học viên, tên môn học, thời lượng, Mã học viên) Với: khoá chính cuả bảng học viên là Mã học viên và khoá chính cuả bảng môn học là Mã môn học.

Gốc: **1**. 🖼

### Câu 97 · F

Cho quan hệ student(sno, sname, cname, cno) với tập các khóa của student K={ (sno, cno),(sname, cname)}. Xác định dạng chuẩn cao nhất của student:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. BCNF
4. 3NF

Gốc: **4**. ✔

### Câu 98 · F

Cho quan hệ (A,B,C), nếu A-> B, A-> C, và B-> C , câu nào sau đây đúng?

1. Quan hệ không ở dạng chuẩn 2NF
2. B là 1 khóa chính
3. C là 1 định danh
4. Quan hệ giữa A và B là 1 khóa chính

Gốc: 1. ❌ Sai, không phương án nào đúng. Không phương án nào đúng. Khóa A một thuộc tính nên quan hệ **đạt 2NF**; A→B→C bắc cầu nên **không đạt 3NF**. Có lẽ đề định viết "không ở dạng chuẩn 3NF".

### Câu 99 · D

Cho quan hệ CungUng(MaNCC,MaHang,SoLuong) câu truy vấn SQL nào sao đây tương đương với phép chiếu (project) trong đại số quan hệ dựa trên cột MaNCC?

1. Select MaNCC From CungUng;
2. Select MaNCC From CungUng Order by MaNCC;
3. Select * From CungUng;
4. Select Distinct MaNCC From CungUng;

Gốc: **4**. ✔

### Câu 100 · D

Cho quan hệ CungUng(MaNCC,MaHang,SoLuong) Câu truy vấn SQL nào sao đây tương ứng với phép chiếu (project) và phép chọn (selection) trong đại số quan hệ ?

1. Select MaNCC From CungUng;
2. Select * From CungUng;
3. Select Distinct S1.MaNCC From CungUng S1, CungUng S2 Where S1.SoLuong > S2.SoLuong;
4. Select Distinct MaNCC From CungUng Where SoLuong> 35;

Gốc: **4**. ✔

### Câu 101 · F

Cho quan hệ R([F,Z],C,K,S) ít nhất là đạt dạng chuẩn 3. Phụ thuộc hàm nào sau đây bị vi phạm?

1. FC->S
2. CK->S
3. FZ->C
4. FZ->K

Gốc: 2. ⚠ Khóa là FZ. Cả FC→S (1) và CK→S (2) đều vi phạm 3NF: vế trái không phải siêu khóa, S không phải thuộc tính khóa. Đề có hai đáp án.

### Câu 102 · G

Để giới hạn số dòng bị trùng trong câu truy vấn, Từ khóa nào nào sao đây được sử dụng trong câu lệnh Select?

1. Check
2. Alter
3. Distinct
4. Specific

Gốc: **3**. ✔

### Câu 103 · D

Để lấy tất cả các dòng trong hai Table A và B ta dùng toán tử?

1. product
2. intersection
3. union
4. difference

Gốc: **3**. ✔

### Câu 104 · I

Để sửa đổi cấu trúc của bảng ta sử dụng lệnh:

1. ALTER DATABASE
2. ALTER TABLE
3. ALTER COLUMN
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 105 · I

Để tạo bảng CSDL ta sử dụng lệnh:

1. CREATE DATABASE
2. CREATE TABLE
3. ALTER TABLE
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 106 · I

Để thay đổi dữ liệu hiện thời trong một bảng, bạn sẽ sử dụng lệnh _____.

1. DELETE
2. CHANGE
3. SELECT
4. UPDATE

Gốc: **4**. ✔

### Câu 107 · H

Đếm (Count), Tổng (Sum), Trung bình (Avg), Tối đa (Max), và Tối thiểu (Min) là một số trong các hàm thống kê (statistics) sẵn có hoặc các hàm _____ có thể được sử dụng trong một truy vấn.

1. Accumulated (tổng)
2. Allowed (được phép)
3. Primary (chính)
4. Aggregate (gộp nhóm)

Gốc: **4**. ✔

### Câu 108 · F

Điều kiện nào sau đây trong một quan hệ luôn luôn đạt dạng chuẩn 2 (2NF)

1. Nếu có phụ thuộc bắc cầu.
2. Nếu tất cả các khóa của quan hệ này chỉ gồm một thuộc tính.
3. Nếu chỉ có một khóa.
4. Nếu tất cả các phụ thuộc hàm là riêng phần.

Gốc: **2**. ✔

### Câu 109 · G

Điều kiện để 2 bảng có thể kết (join) với nhau là:

1. Hai bảng phải có cùng số cột.
2. Hai bảng phải có chung giá trị trong các dòng.
3. Hai bảng phải có chung ít nhất một cột.
4. Hai bảng phải có khóa chính.

Gốc: **3**. ✔ Nói chặt: kết nối tự nhiên cần cột chung; kết nối theta chỉ cần điều kiện so sánh được.

### Câu 110 · C

Dữ liệu mô tả đầy đủ về một đối tượng gọi là?

1. Quan hệ
2. Bộ dữ liệu
3. Lược đồ quan hệ
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 111 · G

Gỉa sử bảng Employee có n dòng dữ liệu (n>1). Hãy cho biết kết quả lệnh truy vấn sau có bao nhiêu dòng?  
SELECT e1.name, e2.name FROM employee e1, employee e2

1. 0
2. >n
3. n
4. < n

Gốc: **2**. ✔

### Câu 112 · F

Gỉa sử lược đồ quan hệ R(A,B,C,D) đạt 3NF. Phụ thuộc hàm nào sau đây là không thuộc tâp phụ thuộc hàm F của R?

1. BC->D
2. C->D
3. C->C
4. Cả 3 lựa chọn trên

Gốc: 4. ⚠ Đề không cho khóa nên không xác định được. C→C là phụ thuộc hàm hiển nhiên, luôn suy ra được, nên đáp án "cả 3" không chặt.

### Câu 113 · F

Gỉa sử quan hệ R([K, W], U ,I, Z) đạt 3NF. Phụ thuộc hàm nào sau đây là sai?

1. K, W->U
2. U, I->Z
3. Lựa chọn khác
4. K, W->I

Gốc: **2**. ✔

### Câu 114 · C

Hai thực thể kết hợp với nhau theo mối kết hợp 1-n (không có phát sinh thuộc tính trong mối kết hợp) thì khi chuyển sang quan hệ số quan hệ sẽ là?

1. 2
2. 3
3. 1
4. Tất cả đều sai

Gốc: **1**. ✔

### Câu 115 · C

Hai thực thể kết hợp với nhau theo mối kết hợp n-n thì khi chuyển sang quan hệ số quan hệ sẽ là?

1. 2
2. 3
3. 1
4. Tất cả đều sai

Gốc: **2**. ✔

### Câu 116 · H

Hàm dùng để tính tổng các giá trị của cột kiểu number là:

1. ADD
2. TOTAL
3. AVERAGE
4. SUM

Gốc: **4**. ✔

### Câu 117 · H

Hàm nào sau đây dùng để tính tổng các giá trị của cột thuộc kiểu number?

1. TOTAL
2. SUM
3. ADD
4. AVERAGE

Gốc: **2**. ✔

### Câu 118 · C

Hãy chuyển từ mô hình ER sang lược đồ Cơ sở dữ liệu?  
Với mô hình thực thể kết hợp (Mô hình ER) như hình bên.

*(Hình bên bị mất trong bản PDF nén.)*

1. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học, mã môn học) Môn học(Mã môn học, tên môn học, thời lượng) Với: khoá chính cuả bảng học viên là Mã học viên Khoá chính cuả bảng "Môn học" là Mã môn học Khoá chính cuả bảng "Phiếu Ghi Danh" là Mã học viên, Mã môn học
2. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại) Môn học(Mã môn học, tên môn học, thời lượng) Phiếu Ghi Danh(Mã học viên,Mã môn học,Ngày nhập học ) Với: khoá chính cuả bảng "Học Viên" là Mã học viên Khoá chính cuả bảng "Môn học" là Mã môn học Khoá chính cuả bảng "Phiếu Ghi Danh" là Mã học viên, Mã môn học
3. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học, Mã môn học) Môn học(Mã môn học, tên môn học, thời lượng) GhiDanh(Mã học viên, Mã môn học) Với: khoá chính cuả bảng học viên là Mã học viên Khoá chính cuả bảng "Môn học" là Mã môn học Khoá chính cuả bảng "Phiếu Ghi Danh" là Mã học viên, Mã môn học
4. Học Viên (Mã học viên, tên học viên, điạ chỉ, ngày sinh, số điện thoại, ngày nhập học) Môn học(Mã môn học, tên môn học, thời lượng, Mã học viên) Với: khoá chính cuả bảng học viên là Mã học viên Khoá chính cuả bảng "Môn học" là Mã môn học Khoá chính cuả bảng "Phiếu Ghi Danh" là Mã học viên, Mã môn học

Gốc: **2**. 🖼

### Câu 119 · B

Họ tên, ngày sinh, số CMND của một người là ví dụ cho:

1. Thực thể
2. Thuộc tính
3. Quan hệ
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 120 · C

Khi chuyển mô hình ERD ở trên sang mô hình quan hệ thì số quan hệ là? (hình bên)

*(Hình bên bị mất trong bản PDF nén.)*

1. 5
2. 6
3. 7
4. 4

Gốc: **2**. 🖼

### Câu 121 · C

Khi chuyển sang mô hình quan hệ mối kết hợp giữa NHÂN VIÊN và DỰ ÁN thì sẽ có số quan hệ là?(Hình bên)

*(Hình bên bị mất trong bản PDF nén.)*

1. 3
2. 2
3. 4
4. 5

Gốc: **1**. 🖼

### Câu 122 · C

Khi chuyển sang mô hình quan hệ toàn bộ mô hình ERD ở trên thì sẽ có số quan hệ là (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. 3
2. 6
3. 4
4. 5

Gốc: **3**. 🖼

### Câu 123 · G

Khi hai hoặc nhiều bảng kết với nhau thì có bao nhiêu lần từ khóa WHERE được dùng?

1. Mỗi bảng 1 lần. n bảng sẽ có n từ khóa WHERE được sử dụng.
2. Hai.
3. Một.
4. Tất cả đều sai.

Gốc: **3**. ✔

### Câu 124 · F

Khi mỗi một thuộc tính không khoá đều được xác định bởi cả khoá chính, thì quan hệ này ít nhất cũng thuộc dạng chuẩn sau:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyee-Codd (BCNF)

Gốc: **2**. ✔

### Câu 125 · C

Khi ta nói đến một quan hệ gồm có n-bộ (tuple), n ở đây có nghĩa là:

1. Số bộ trong quan hệ.
2. Số byte trong một bộ.
3. Số thuộc tính trong quan hệ.
4. Số quan hệ trong Cơ sở dữ liệu.

Gốc: **1**. ✔ Đáp án gốc hiểu "gồm n bộ" là số bộ. Thuật ngữ "n-bộ" (n-tuple) lại thường chỉ bộ có n thành phần.

### Câu 126 · C

Khi tạo một khóa ngoại, chúng ta cũng tạo một?

1. Ràng buộc tham chiếu khóa ngoại
2. Ràng buộc kiểu con
3. Ràng buộc khóa ngoại
4. ràng buộc khóa chính

Gốc: **1**. ✔ Phương án 1 và 3 gần như cùng nghĩa.

### Câu 127 · I

Khi thực hiện câu lệnh SQL để xóa cấu trúc của một bảng, điều gì xảy ra đối với dữ liệu chứa trong bảng đó?

1. Nếu bảng bị xóa là bảng cha, thì dữ liệu sẽ được đưa vào bảng con tương ứng.
2. Nếu bảng bị xóa là bảng con, thì dữ liệu sẽ đưa vào bảng cha tương ứng.
3. Không thể xóa được. Chỉ xóa được cấu trúc của bảng khi tất cả dữ liệu trong bảng đó đã bị xóa.
4. Dữ liệu trong bảng đó cũng bị xóa theo.

Gốc: **4**. ✔

### Câu 128 · C

Khoá _____ của một bảng là cột hoặc một tập hợp các cột mà các cột này chỉ xác định một dòng đã cho trong bảng đó.

1. Primary (chính)
2. Secondary (phụ)
3. Foreign (ngoại)
4. Minor (nhỏ)

Gốc: **1**. ✔

### Câu 129 · E

Khoá được định nghiã trên một thuộc tính hoặc một tập thuộc tính như sau:

1. Là một tập hợp nhỏ nhất các thuộc tính
2. Bao đóng chưá tất cả các thuộc tính cuả bảng đó
3. Là tập hợp nhỏ nhất các thuộc tính mà nó xác định được tất cả các thuộc tính còn lại trong bảng đó.
4. Nó xác định giá trị cuả tất cả các thuộc tính còn lại trong bảng.

Gốc: **3**. ✔

### Câu 130 · I

Không có mệnh đề Where trong một câu lệnh Delete có ảnh hưởng gì?

1. Câu lệnh Delete sẽ lỗi do không có dòng nào được xóa.
2. Câu lệnh Delete sẽ thông báo cho người sử dụng nhập điều kiện để xóa.
3. Câu lệnh Delete sẽ xóa tất cả các mẩu tin trong bảng.
4. Câu lệnh Delete sẽ lỗi do sai cú pháp.

Gốc: **3**. ✔

### Câu 131 · E

Ký hiệu X->Y được đọc là?

1. X xác định Y
2. Y phụ thuộc X
3. Cả 2 phương án: 1 và 2
4. Lựa chọn khác

Gốc: **3**. ✔

### Câu 132 · G

Ký tự nào sau đây được dùng để thay thế cho tất cả các cột trong mệnh đề SELECT:

1. &
2. @
3. #
4. *

Gốc: **4**. ✔

### Câu 133 · I

Lệnh nào sau đây được dùng để thiết lập khóa ngoại:

1. Add foreign key MaPB to table NhanVien
2. Insert MaPB into table NhanVien
3. Create foreign key (MaPB) references NhanVien
4. Alter table NhanVien add foreign key (MaPB) references PhongBan(MaPB)

Gốc: **4**. ✔

### Câu 134 · G

Cho bảng NhanVien(MaNV, HoTenNV, MaPB, Luong). Liệt kê danh sách tất cả các nhân viên và được sắp xếp giảm dần theo lương?

1. SELECT * FROM NhanVien SORT BY Luong DESCENDING;
2. SELECT * FROM NhanVien IN ORDER OF Luong;
3. SELECT * FROM NhanVien ORDER BY Luong DESC;
4. SELECT * FROM NhanVien ORDER BY Luong;

Gốc: **3**. ✔

### Câu 135 · B

Lược đồ ER giúp chúng ta trong việc?

1. Thiết kế hàm
2. Thiết kế cơ sở dữ liệu
3. Thiết kế modul
4. Thiết kế thủ tục

Gốc: **2**. ✔

### Câu 136 · C

Lược đồ quan hệ (Relation Schema) là:

1. Một tập hợp các bộ.
2. Tập hợp tất cả các thuộc tính cần quản lý cuả một đối tượng cùng với mối quan hệ giữa chúng.
3. Một tập hợp giá trị dữ liệu.
4. Mô hình thực thể kết hợp.

Gốc: **2**. ✔

### Câu 137 · F

Lược đồ quan hệ R đạt dạng chuẩn 3 nếu:

1. R đạt dạng chuẩn 2 và mọi thuộc tính không khoá cuả R đều không phụ thuộc bắc cầu vào khoá chính.
2. Mỗi thuộc tính không khoá cuả R đều phụ thuộc đầy đủ vào khoá
3. Tất cuả các thuộc tính cuả R có miền giá trị.
4. R chứa chỉ 3 khoá.

Gốc: **1**. ✔

### Câu 138 · G

Mệnh đề FROM trong ngôn ngữ truy vấn dữ liệu SQL có tác dụng:

1. Giới hạn số dòng trong kết quả
2. Thiết lập điều kiện
3. Xác định nguồn dữ liệu trong truy vấn
4. Lựa chọn khác

Gốc: **3**. ✔

### Câu 139 · H

Mệnh đề gì để giới hạn giá trị đã thống kê của một cột nào đó cho lớn hơn một giá trị cho trước? Kết quả thống kê là các giá trị có thuộc tính là số.

1. SELECT
2. GROUP BY
3. HAVING
4. WHERE

Gốc: **3**. ✔

### Câu 140 · H

Mệnh đề nào sau đây được dùng để đặt điều kiện chọn nhóm trong câu lệnh truy vấn dữ liệu:

1. Select
2. Where
3. Find
4. Having

Gốc: **4**. ✔

### Câu 141 · I

Mệnh đề nào sau đây được dùng để nhập dữ liệu vào bảng publishers

1. insert into publishers data ('0010', 'Pragmatics', '4 4th ln.', 'Chicago', 'IL')
2. insert into publishers entities ('0010', 'Pragmatics', '4 4th ln.', 'Chicago', 'IL')
3. insert into publishers values ('0010', 'Pragmatics', '4 4th ln.', 'Chicago', 'IL')
4. insert into publishers tuples ('0010', 'Pragmatics', '4 4th ln.', 'Chicago', 'IL')

Gốc: **3**. ✔

### Câu 142 · G

Mệnh đề nào trong câu truy vấn giới hạn số cột sẽ trả về?

1. SELECT
2. ORDER BY
3. FROM
4. WHERE

Gốc: **1**. ✔

### Câu 143 · G

Mệnh đề Order By trong câu lệnh SQL dùng để sắp sếp dữ liệu kết quả truy vấn. Ta có những phương pháp sắp xếp nào?

1. ACS/DECS
2. ASC/DESC
3. ABS/DESC
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 144 · G

Mệnh đề SELECT trong ngôn ngữ truy vấn dữ liệu SQL có tác dụng:

1. Giới hạn số dòng trong kết quả
2. Giới hạn số cột trong kết quả
3. Thiết lập điều kiện
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 145 · G

Mệnh đề WHERE trong ngôn ngữ truy vấn dữ liệu SQL có tác dụng:

1. Giới hạn số cột trong kết quả
2. Thiết lập điều kiện
3. Xác định nguồn dữ liệu trong truy vấn
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 146 · A

Mô hình chuẩn để thiết kế hệ thống thông tin là mô hình nào sau đây?

1. Mô hình E-R
2. Mô hình dữ liệu quan hệ
3. Lựa chọn khác
4. Tất cả lựa chọn trên

Gốc: **1**. ✔

### Câu 147 · A

Mô hình dữ liệu sử dụng trong các hệ quản trị cơ sở dữ liệu là mô hình nào?

1. Mô hình thực thể mối kết hợp
2. Mô hình dữ liệu quan hệ
3. Cả hai mô hình trên
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 148 · B

Mối kết hợp “Quản lý trực tiếp” được gọi là (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. Mối kết hợp được sinh ra từ một mối kết hợp khác
2. Nhiều mối kết hợp khác nhau trên một cặp thực thể
3. Mối kết hợp đệ qui
4. Tất cả đều sai

Gốc: **3**. 🖼

### Câu 149 · B

Mối kết hợp “Quản lý trực tiếp” là mối kết hợp (Hình bên)

*(Hình bên bị mất trong bản PDF nén.)*

1. 1-0
2. 0-n
3. 1-1
4. 1-n

Gốc: **3**. 🖼

### Câu 150 · B

Mối kết hợp “Quản lý” là mối kết hợp (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. 0-1
2. 0-n
3. 1-1
4. 1-n

Gốc: **4**. 🖼

### Câu 151 · B

Mối kết hợp “Tham gia” là mối kết hợp (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. 1-n
2. n-1
3. 1-1
4. n-n

Gốc: **4**. 🖼

### Câu 152 · B

Mối kết hợp “Thuộc” là mối kết hợp (Hình bên)?

*(Hình bên bị mất trong bản PDF nén.)*

1. 1-1
2. 1-n
3. n-n
4. n-1

Gốc: **2**. 🖼

### Câu 153 · B

Mối kết hợp giữa hai thực thể NHÂN VIÊN và LĨNH VỰC là mối kết hợp(Hình bên)

*(Hình bên bị mất trong bản PDF nén.)*

1. 1-1
2. 1-n
3. n-n
4. Tất cả đều sai

Gốc: **4**. 🖼

### Câu 154 · B

Mối kết hợp giữa hai thực thể SINH VIÊN và MÔN HỌC được diễn giải như sau:  
mỗi sinh viên phải đăng ký ít nhất một môn học và có thể đăng ký nhiều môn. Mỗi môn học có thể có nhiều sinh viên đăng ký, nhưng có thể không có sinh viên nào đăng ký. Như vậy mối kết hợp giữa SINH VIÊN và MÔN HỌC là ?

1. 1-1
2. 1-n
3. n-n
4. 0-n

Gốc: **3**. ✔

### Câu 155 · B

Mối kết hợp giữa SÁCH và TÁC GIẢ là mối kết hợp? (hình bên)

*(Hình bên bị mất trong bản PDF nén.)*

1. 1-n
2. 1-1
3. n-1
4. n-n

Gốc: **4**. 🖼

### Câu 156 · F

Một lược đồ quan hệ đạt BCNF thì sẽ đạt chuẩn:

1. Dạng chuẩn 3 (3NF)
2. Dạng chuẩn Boyce-Codd (BCNF)
3. Cả 2 phương án: 1 và 2
4. Lựa chọn khác

Gốc: **3**. ✔

### Câu 157 · A

Một _____ có thể gán các mật khẩu cho những người dùng có quyền, và chỉ những người dùng đó mới có thể truy cập cơ sở dữ liệu khi nhập mật khẩu được chấp nhận.

1. DBA
2. người thiết kế cơ sở dữ liệu
3. Switchboard (bảng mạch chuyển đổi)
4. biểu đồ E-R

Gốc: **1**. ✔ Phân quyền, mật khẩu thuộc phần an toàn dữ liệu, ngoài chương trình mới.

### Câu 158 · G

Một bảng có một khoá duy nhất (unique key). Một câu truy vấn thực hiện một phép kết bằng trên bảng này với chính nó thông qua khoá này. Bảng này có n dòng. Một dòng có giá trị khoá là rỗng (null). Kết quả cuả câu truy vấn trả về bao nhiêu dòng?

1. ít hơn n dòng.
2. Nhiều hơn n dòng.
3. không có dòng nào cả.
4. n dòng

Gốc: **1**. ✔

### Câu 159 · G

Một bảng có một khoá duy nhất. Một câu truy vấn thực hiện thao tác kết trên bảng sử dụng khoá này. Bảng có n hàng. Một hàng có 1 giá trị cuả khoá là rỗng ('null') . Query trả về kết quả là bao nhiêu dòng?

1. Ít hơn n dòng.
2. Không có dòng nào.
3. n dòng
4. Nhiều hơn n dòng.

Gốc: **1**. ✔

### Câu 160 · F

Một bảng đạt dạng chuẩn 1 (1NF):

1. Không có sự lặp lại các thuộc tính và các nhóm trị.
2. Không rỗng.
3. Không rỗng và toàn bộ các thuộc tính cuả mọi bộ đều mang giá trị đơn.
4. Không rỗng và chỉ chứa các trị nguyên tố.

Gốc: **1**. ✔

### Câu 161 · F

Một bảng đạt dạng chuẩn 3 (3NF):

1. Toàn bộ các thuộc tính cuả mọi bộ đều mang giá trị đơn.
2. Không phụ thuộc bắc cầu.
3. tất cả các lựa chọn trên.
4. Tất cả các thuộc tính không khoá đều phụ thuộc đầy đủ vào khoá chính

Gốc: **3**. ✔

### Câu 162 · F

Một bảng đạt dạng chuẩn BC (BCNF) nếu:

1. Không có phụ thuộc hàm bắc cầu
2. Bảng này đạt dạng chuẩn 3.
3. Bảng này đạt dạng chuẩn 2.
4. Mỗi phụ thuộc hàm đều có phiá bên trái cuả phụ thuộc hàm là siêu khoá.

Gốc: **4**. ✔

### Câu 163 · F

Một bảng đạt dạng chuẩn thứ nhất (1NF) nếu _____.

1. Nó không chứa các nhóm lặp
2. Nó không chứa một khoá ngoại
3. Nó không chứa một khoá chính
4. Nó không chứa các khoá dự tuyển.

Gốc: **1**. ✔

### Câu 164 · F

Một bảng mà không có sự lặp lại ở một nhóm trị, với khoá chính chỉ có một thuộc tính, và có một phụ thuộc bắc cầu vi phạm. Vậy bảng này ở dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔

### Câu 165 · A

Một cơ sở dữ liệu có _____ nếu dữ liệu trong nó thoả mãn tất cả các ràng buộc về tính nguyên vẹn nhất định.

1. Tình trạng dư thừa
2. Tính nguyên vẹn
3. Tính độc lập của dữ liệu
4. Thiết kế cơ sở dữ liệu

Gốc: **2**. ✔

### Câu 166 · C

Một cột không là khóa chính trong lược đồ quan hệ này mà là khóa chính trong lược đồ quan hệ khác gọi là:

1. quan hệ
2. khóa
3. khóa ngoại
4. khóa dự tuyển

Gốc: **3**. ✔

### Câu 167 · C

Một cột không phải là cột khoá nếu nó _____.

1. Không phải là một phần của khoá chính.
2. Là một phần của khoá chính.
3. Nằm trong dạng chuẩn 1 (1NF)
4. Nằm trong dạng chuẩn 2 (2NF)

Gốc: **1**. ✔

### Câu 168 · C

Một field dùng để định danh 1 dòng dữ liệu trong bảng gọi là?

1. Định danh query
2. Khóa chính
3. Dòng
4. Tiêu đề

Gốc: **2**. ✔

### Câu 169 · C

Một giá trị 'null' được gán vào một thuộc tính nào đó hàm ý là:

1. Thuộc tính đó là khoá chính hoặc khoá ngoại.
2. Thuộc tính giới hạn ràng buộc cơ sở dữ liệu.
3. Giá trị thực không quan trọng ở thời điểm hiện tại.
4. Giá trị cuả thuộc tính này chỉ có người thiết kế CSDL mới biết.

Gốc: **3**. ✔

### Câu 170 · A

Một hệ quản trị cơ sở dữ liệu là phần mềm:

1. Phải quy định những đặc điểm nổi bậc cuả một từ điển dữ liệu.
2. Cung cấp các dịch vụ phục hồi và xử lý dữ liệu.
3. Tất cả điều đúng
4. Cung cấp miền giá trị để lưu trữ dữ liệu.

Gốc: **3**. ✔

### Câu 171 · B

Một kết hợp giữa các thực thể được gọi là một _____.

1. mối quan hệ
2. Ràng buộc về tính nguyên vẹn
3. Cơ sở dữ liệu
4. File dữ liệu

Gốc: **1**. ✔

### Câu 172 · C

Một khoá tối tiểu mà có thể thay thế cho khoá chính của một bảng được gọi là gì?

1. Khoá chính
2. Khoá dự tuyển
3. Khoá ngoại
4. Thuộc tính khoá.

Gốc: **2**. ✔

### Câu 173 · H

Một loại query được đặc trong mệnh đề WHERE hoặc HAVING cuả một câu Query khác được gọi là:

1. master query.
2. subquery.
3. multi-query.
4. superquery.

Gốc: **2**. ✔

### Câu 174 · F

Một lược đồ quan hệ có khóa là một thuộc tính thì ít nhất là đạt chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔

### Câu 175 · F

Một lược đồ quan hệ đạt 2NF thì sẽ đạt chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 3 (3NF)
3. BCNF
4. Các lựa chọn trên đều đúng

Gốc: **1**. ✔

### Câu 176 · F

Một lược đồ quan hệ đạt 3NF thì sẽ đạt chuẩn:

1. BCNF
2. Dạng chuẩn 2 (2NF)
3. Cả 2 phương án: 1 và 2
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 177 · C

Một lược đồ quan hệ gồm:

1. Tập hợp các giá trị
2. Tập hợp các bộ dữ liệu
3. Tên lược đồ và các thuộc tính của nó
4. Lựa chọn khác

Gốc: **3**. ✔

### Câu 178 · F

Một lược đồ quan hệ mà các thuôc tính đều mang giá trị đơn thì sẽ đạt chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **1**. ✔

### Câu 179 · F

Một lược đồ quan hệ mà các thuộc tính không khóa đều phụ thuộc đầy đủ vào khóa thì sẽ đạt chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔

### Câu 180 · F

Một lược đồ quan hệ mà các thuộc tính không khóa không phụ thuộc bắc cầu vào khóa thì sẽ đạt chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **3**. ✔

### Câu 181 · B

Một nhân viên quản lý một nhân viên khác là ví dụ tốt nhất của?

1. Thực thể phụ thuộc
2. Quan hệ ba ngôi
3. Quan hệ một ngôi
4. Quan hệ hai ngôi

Gốc: **3**. ✔

### Câu 182 · A

Một nhược điểm của một hệ thống cơ sở dữ liệu là _____.

1. một cỡ file lớn hơn
2. Khiến cho dữ liệu bị phụ thuộc
3. Tính nguyên vẹn bị giảm
4. Năng suất giảm

Gốc: **1**. ✔

### Câu 183 · A

Một số mô hình dữ liệu sử dụng cho hệ thống cơ sở dữ liệu là?

1. Mô hình E-R
2. Mô hình dữ liệu quan hệ
3. Mô hình dữ liệu mạng, phân cấp, hướng đối tượng
4. Tất cả các phương án trên.

Gốc: **4**. ✔

### Câu 184 · F

một thuộc tính nguyên tố là một thuộc tính mà:

1. Là thành phần cuả một khoá ngoại
2. Là một giá trị đơn
3. Là thành phần cuả ít nhất một khoá dự tuyển.
4. Là thành phần cuả khoá chính.

Gốc: **3**. ✔

### Câu 185 · I

Một truy vấn làm thay đổi dữ liệu là một truy vấn _____.

1. Addition (thêm)
2. Update (cập nhật)
3. Update (cập nhật)
4. Select (lựa chọn)

Gốc: 2, 3. ⚠ Phương án 2 và 3 trùng nhau trong bản gốc (cả hai tô đỏ). Đáp án: Update.

### Câu 186 · F

Nếu có các phụ thuộc hàm sau (A->B, B->C) trong lược đồ CSDL R(A,B) và S(B,C) thì phép kết giữa R và S sẽ:

1. Không bảo toàn thông tin.
2. Mất dữ liệu.
3. Bảo toàn thông tin.
4. Tất cả đều sai.

Gốc: **3**. ✔

### Câu 187 · F

Nếu không có thuộc tính không khóa nào là không phụ thuộc vào một phần của khóa chính, thì quan hệ đó phải ở dạng chuẩn:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Tất cả các câu đều sai.

Gốc: **2**. ✔

### Câu 188 · E

Nếu lược đồ R(A,B,C), có phụ thuộc hàm A->B và B->C. Thuộc tính nào mang ý nghĩa quyết định?

1. B, C
2. A, B
3. A
4. A, B, C

Gốc: **3**. ✔

### Câu 189 · E

Nếu một lược đồ quan hệ có 5 thuộc tính, khóa của lược đồ gồm 3 thuộc tính. Khi đó ta sẽ có bao nhiêu siêu khóa:

1. 2
2. 5
3. 4
4. 3

Gốc: **3**. ✔

### Câu 190 · E

Nếu NK->ME là một phụ thuộc hàm của lược đồ quan hệ H(N,K,M,E), thì:

1. NK là khóa của H
2. NK là khóa chính của H.
3. Không thể tồn tại 2 bộ trong H mà có cùng giá trị của N và K.
4. Tất cả các câu đều đúng.

Gốc: **3**. ✔

### Câu 191 · F

Nếu quan hệ R được phân rã thành {R1, R2, R3, …,Rn} và sự phân rã này bảo toàn thông tin thì:

1. Phép kết tự nhiên giữa R1, R2, ..., Rn sẽ trả về số bộ bằng với số bộ của quan hệ R ban đầu.
2. Mỗi quan hệ R1, R2, ...,Rn đều đạt dạng chuẩn 3NF.
3. Phép kết tự nhiên giữa R1, R2, ..., Rn sẽ trả về số bộ nhiều hơn số bộ của quan hệ R ban đầu.
4. Không có câu nào đúng.

Gốc: 3. ❌ Sai, đáp án đúng **1**. Phân rã bảo toàn thông tin (kết nối không mất mát) thì kết nối tự nhiên các Ri cho **đúng** R, nên số bộ bằng nhau. Ra nhiều bộ hơn là dấu hiệu mất mát.

### Câu 192 · A

Người sử dụng có thể hiểu được một cơ sở dữ liệu thông qua một tập hợp các bảng, đó gọi là mô hình gì?

1. Quan hệ
2. Phân cấp
3. Mạng
4. Hướng đối tượng

Gốc: **1**. ✔

### Câu 193 · F

Nguyên tắc chỉ đạo trong thiết kế CSDL là:

1. Giảm thiểu sự bất thường khi thêm hoặc xoá dữ liệu.
2. Giảm thiểu sự bất thường khi cập nhật dữ liệu.
3. Giảm thiểu dư thừa dữ liệu.
4. Tất cả điều đúng.

Gốc: **4**. ✔

### Câu 194 · F

Nguyên tắc chỉ đạo trong việc chuẩn hoá CSDL:

1. Giảm thiểu sự bất thường khi thêm hoặc xoá dữ liệu.
2. Giảm thiểu sự bất thường khi cập nhật dữ liệu.
3. Giảm thiểu dư thừa dữ liệu.
4. Tất cả điều đúng.

Gốc: **4**. ✔

### Câu 195 · A

Những đặc tính cơ bản để phân biệt DBMS với các hệ thống lập trình khác?

1. Khả năng quản lý dữ liệu
2. Khả năng truy xuất dữ liệu
3. Quản lý giao tác
4. Tất cả các phương án trên.

Gốc: **4**. ✔

### Câu 196 · A

Nơi có thể lưu trữ dữ liệu của các ứng dụng. Trong hệ thống CSDL gọi là:

1. DBMS
2. Database
3. CPU
4. Hard drive

Gốc: **2**. ✔

### Câu 197 · C

Phát biểu nào sau đây không phải là một lược đồ quan hệ?

1. Y(D, E, F)
2. Z(J, K(L, M))
3. X(B, C)
4. W(A)

Gốc: **2**. ✔

### Câu 198 · D

Phép toán nào sau đây trong đại số quan hệ yêu cầu tất cả các bảng phải có cùng tập thuộc tính?

1. Phép kết (Join), Phép chiếu (Projection), Phép kết tự nhiên (natural join)
2. Phép chia (Division), Phép giao (Intersection), Phép nhân(Multiplication)
3. Phép chia (Division), Phép giao (Intersection), Phép trừ (Minus)
4. Phép hợp (Union), Phép giao (Intersection), Phép trừ (Minus).

Gốc: **4**. ✔

### Câu 199 · D

Phép toán nào trong đại số học (algebra) bao gồm từ OVER, tiếp đó là một danh sách các cột?

1. DELETE (Phép Xoá)
2. PROJECT (Phép chiếu)
3. INTERSECT (Phép giao)
4. Union (Phép hợp)

Gốc: **2**. ✔

### Câu 200 · D

Phép toán nào trong đại số học quan hệ lấy một tập hợp con dọc của một bảng?

1. SELECT
2. DELETE
3. PROGRAM
4. PROJECT (Phép chiếu)

Gốc: **4**. ✔

### Câu 201 · D

Phép toán nào trong đại số quan hệ được sử dụng để lấy một tập kết hợp gồm mọi dòng trong bảng thứ nhất với mọi dòng trong bảng thứ hai.

1. Union (Phép hợp)
2. Difference (Phép trừ)
3. Product (Phép tích Descartes)
4. Intersection (Phép giao)

Gốc: **3**. ✔

### Câu 202 · C

Quan hệ (Relation), bộ (Tuple), thuộc tính (Attribute) thì đồng nghĩa tương ứng theo thứ tự sau:

1. Bảng (Table), cột(column), dòng(row)
2. Mẫu tin (Record), tập tin (File), trường(Field)
3. Tập tin (File), mẫu tin (record), trường (field)
4. Dòng(row), cột(column) và giá trị (Value).

Gốc: **3**. ✔

### Câu 203 · C

Quan hệ nhiều-nhiều (n-n) trong lược đồ ERD có thể được trình bày trong mô hình quan hệ bởi:

1. Một khoá chính
2. Một thuộc tính duy nhất
3. Một miền giá trị.
4. Một quan hệ với hai khoá ngoại.

Gốc: **4**. ✔

### Câu 204 · I

Ràng buộc CHECK có thể được cài đặt trong câu lệnh nào sau đây?

1. Create table
2. Alter table
3. Cả 2 phương án: 1 và 2
4. Drop table

Gốc: **3**. ✔

### Câu 205 · I

Ràng buộc tòan vẹn nào sao đây sẽ tự động tạo ra một chỉ mục (index) khi được định nghĩa?

1. Ràng buộc khóa ngoại (Foreign keys)
2. Ràng buộc miền giá trị (Check Constraint)
3. Ràng buộc khóa chính (Primary keys)
4. Ràng buộc NOT NULL

Gốc: **3**. ✔

### Câu 206 · G

SinhVien (MaSV, HoSV, TenSV, DiaChi, ThanhPho,MaVung)  
Dựa vào lược đồ quan hệ trên, Liệt kê danh sách các sinh viên có tên bắt đầu là N?

1. Select * From SinhVien Where TenSV like 'N%'
2. Select * From SinhVien Where left(TenSV,1)= 'N'
3. Select * From SinhVien Where TenSV in (select tensv from SinhVien Where tensv like 'N%' )
4. Tất cả các phương án trên.

Gốc: **4**. ✔ `LEFT()` có trong SQL Server và MySQL/MariaDB.

### Câu 207 · G

SinhVien (MaSV, HoSV, TenSV, DiaChi, ThanhPho,MaVung)  
Dựa vào lược đồ quan hệ trên, Liệt kê tất cả các thông tin cuả sinh viên mà có mã sinh viên từ 1100 đến 1200?

1. Select * From SinhVien
2. Select * From SinhVien Where MaSV between 1100 and 1200
3. Select SinhVien Where MaSV between 1100 and 1200
4. Select Masv From SinhVien Where MaSV >=1100

Gốc: **2**. ✔

### Câu 208 · I

SinhVien (MaSV, HoSV, TenSV, DiaChi, ThanhPho,MaVung)  
Dựa vào lược đồ quan hệ trên, thay đổi mã vùng cuả của sinh viên ở Tp.HCM thành 08?

1. Update SinhVien Set MaVung='08' Where ThanhPho='Tp.HCM'
2. Update MaVung='08' Where ThanhPho='Tp.HCM'
3. Update SinhVien Where ThanhPho='Tp.HCM' And MaVung='08'
4. Tất cả các phương án trên.

Gốc: **1**. ✔

### Câu 209 · A

Sự phân biệt giữa dữ liệu và thông tin nào sau đây là chính xác nhất?

1. Dữ liệu và thông tin về bản chất là hoàn toàn giống nhau
2. Dữ liệu được lưu trữ ở mức thô, thông tin là đã được qua xử lý
3. Không có sự phân biệt giữa dữ liệu và thông tin
4. Lựa chọn khác

Gốc: **2**. ✔

### Câu 210 · C

Sự thể hiện (Bảng hai chiều) của lược đồ quan hệ Q tại thời điểm bất kỳ gọi là?

1. Quan hệ
2. Bộ dữ liệu
3. Lược đồ quan hệ
4. Lựa chọn khác

Gốc: **1**. ✔

### Câu 211 · A

Tạo lập một Cơ Sở dữ liệu là quá trình:

1. Cấu trúc Cơ Sở dữ liệu
2. Xử lý Cơ Sở dữ liệu
3. Thiết kế Cơ Sở dữ liệu
4. Truy vấn Cơ Sở dữ liệu

Gốc: **3**. ✔

### Câu 212 · C

Tập tất cả các thuộc tính của đối tượng cùng với các mối liên hệ giữa chúng gọi là?

1. Quan hệ
2. Bộ dữ liệu
3. Lược đồ quan hệ
4. Lựa chọn khác

Gốc: **3**. ✔

### Câu 213 · H

Tất cả các hàm sau đây được xây dựng sẳn trong SQL, ngoại trừ:

1. COUNT
2. TOTAL
3. AVG
4. MIN

Gốc: **2**. ✔

### Câu 214 · D

Phép toán nào sau đây, chỉ có hiệu lực khi thực hiện trên các quan hệ trong cùng lược đồ CSDL

1. Intersection (Phép giao)
2. Không có phương án nào.
3. Equi-Join (Phép kết bằng)
4. Cartesian product (Tích Descartes)

Gốc: **1**. ✔

### Câu 215 · C

Thuộc tính mà xác định duy nhất một bộ trong một quan hệ được gọi là:

1. Khoá ngoại.
2. Khoá dự tuyển và khoá chính.
3. Khoá chính
4. Khoá dự tuyển.

Gốc: **2**. ✔

### Câu 216 · D

Phép toán nào sau đây dùng để lấy các dòng dữ liệu có trong cả hai Table A và B.

1. union (Phép hợp)
2. Intersection (Phép giao)
3. product (Phép tích)
4. difference (Phép trừ)

Gốc: **2**. ✔

### Câu 217 · G

Trong câu lệnh truy vấn dữ liệu, để đặt bí danh (alias) cho bảng, cột ta sử dụng từ khóa gì?

1. =
2. as
3. &
4. ->

Gốc: **2**. ✔

### Câu 218 · G

Trong câu lệnh truy vấn dữ liệu, mệnh đề nào dùng để giới hạn số cột?

1. Select
2. From
3. Where
4. Having

Gốc: **1**. ✔

### Câu 219 · I

Trong lệnh cập nhật dữ liệu, nếu ta không dùng mệnh đề WHERE thì:

1. Sẽ không thực hiện lệnh cập nhật
2. Chỉ một số dòng được cập nhật
3. Không có dòng nào được cập nhật
4. Tất cả các dòng sẽ được cập nhật

Gốc: **4**. ✔

### Câu 220 · C

Trong mô hình dữ liệu quan hệ, các đặc trưng riêng của đối tượng được gọi là?

1. Thuộc tính
2. đặc trưng riêng
3. quan hệ
4. Lựa chọn khác

Gốc: **1**. ✔

### Câu 221 · I

Trong SQL để định nghĩa một số DECIMAL có tối đa 7 số, có 4 chữ số thập phân. Ta khai báo:

1. DECIMAL (7,3)
2. DECIMAL (4,3)
3. DECIMAL (7,4)
4. DECIMAL (8,3)

Gốc: **3**. ✔

### Câu 222 · I

Trong SQL, tên bảng (Table Name) phải duy nhất _______________________________.

1. cho tất cả các người sử dụng.
2. trong phạm vi của một database.
3. cho tất cả các database.
4. trong tất cả các bảng mà được tạo ra bởi một người sử dụng nào đó.

Gốc: **2**. ✔

### Câu 223 · H

Xét hai quan hệ R và S. Hãy cho biết kết quả của lệnh truy vấn sau:

```sql
Select A From R Where B = ANY (Select B From S)
```

```
R                 S
A   B   C         B   C
a1  b1  c1        b1  c1
a1  b2  c2        b2  c2
a2  b1  c1        b4  c3
a2  b3  c2        b5  c2
a2  b3  c3
a4  b3  c3
```

1. Một bảng gồm 1 cột A có 3 dòng (a1), (a1) và (a2)
2. Một bảng gồm 1 cột B và 2 dòng (b1) và (b2)
3. Một bảng gồm 1 cột A có 3 dòng (a1), (a1) và (a4)
4. Một bảng gồm 1 cột A có 5 dòng (a1), (a1), (a2), (a2) và (a2)

Gốc: **1**. ✔

### Câu 224 · E

Xét lược đồ quan hệ R(T,V,X,P,K) với tập phụ hàm F={T V->X, X P->K, X->T, K->P} .Bao đóng của tậpf {T, V, K} là:

1. {T V K P}
2. {T V X P K}
3. {T V K X}
4. {T V K}

Gốc: **2**. ✔ máy

### Câu 225 · E

Xét lược đồ quan hệ R = (I ,A,N,G,X) với tập phụ thuộc hàm F= {I A-> N G X , I-> X} .Khóa của R là:

1. I
2. A X
3. I A
4. lựa chọn khác

Gốc: **3**. ✔ máy

### Câu 226 · F

Xét lược đồ quan hệ R(A,B,C,D) với tập phụ hàm F={A->BC, B->D}. Gỉa sử tập khóa K={A}. R sẽ đạt thấp nhất là dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔ máy

### Câu 227 · F

Xét lược đồ quan hệ R(A,B,C,D) với tập phụ hàm F={A->BCD}. Gỉa sử tập khóa K={A}. R sẽ đạt thấp nhất là dạng chuẩn nào?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: 3. ❌ Sai, đáp án đúng **4**. Chỉ có A→BCD với A là khóa, vế trái mọi phụ thuộc hàm đều là siêu khóa → đạt BCNF. Câu 226 cùng kiểu thì đáp án là dạng chuẩn cao nhất (2NF), nên câu này phải là BCNF.

### Câu 228 · E

Xét quan hệ R với tâp thuộc tính B C V K M. Với tập phụ thuộc hàm: B->C, C V->M và M K->B. Hãy xác định tất cả các khóa của R.

1. B V K, C V K và V K M
2. B V M, C V K và V K M
3. V K, B Kvà V K M
4. B V, C K và V M

Gốc: **1**. ✔ máy

### Câu 229 · F

Xét quan hệ R(A B C D E F H) với tập phụ thuộc hàm: A-> D, AE-> H, DF-> BC, E-> C, H-> E Phân rã R thành 3 quan hệ: (AD) (EC) (ABEFH). Phép phân rã đạt chuẩn:

1. Dạng chuẩn Boyce-Codd (BCNF)
2. Dạng chuẩn 3 (3NF)
3. Lựa chọn khác
4. Dạng chuẩn 1 (1NF)

Gốc: **4**. ✔ máy

### Câu 230 · F

Xét quan hệ student(sno, sname, cname, cno). Gỉa sử các khóa của Student là (sno, cno) , (sname, cname) . Xác định dạng chuẩn của student:

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn Boyce-Codd (BCNF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn 2 (2NF)

Gốc: **3**. ✔

### Câu 231 · E

Xét R(A,B,C) với tập phụ thuộc hàm F={A->BC; A->C; B->C}. Phụ thuộc hàm nào trrong F là dư thừa?

1. A->BC
2. A->C
3. B->C
4. Lựa chọn khác

Gốc: **2**. ✔ máy

### Câu 232 · F

Xét R(A,B,C,D) có khóa chính là A, là 2NF nhưng không đạt 3NF. Phụ thuộc hàm nào sau đây là không đúng:

1. B->C
2. A->B
3. C->A
4. A->C

Gốc: 3. ⚠ Không phương án nào chắc chắn sai: C→A chỉ làm C thành một khóa nữa. Đáp án gốc (3) hợp ý đề nhất.

### Câu 233 · E

Xét R(E,J,C,Q,G). Phụ thuộc hàm sau đây trong tập F= {E-> J; E Q-> C; Q J-> G; J-> C} là dư thừa:

1. J-> C
2. Q J-> G
3. E Q-> C
4. E-> J

Gốc: **3**. ✔ máy

### Câu 234 · E

Xét R(K,G,B,H,Z,C) Với tập phụ thuộc hàm F={K-> G, K-> B, B H-> Z, B H-> C, G-> Z}. Phụ thuộc hàm nào sau đây không được suy ra từ F?

1. K-> Z
2. B H-> Z C
3. K H-> C
4. G-> B H

Gốc: **4**. ✔ máy

### Câu 235 · F

Xét R{K , O , U , F , T } với tập phụ thuộc hàm F={ K-> F,T ;F-> O,U; K,U-> O }. Xác định dạng chuẩn của R?

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔ máy

### Câu 236 · F

Cho lược đồ quan hệ NhanVien(MaNV, HoTenNV, Luong, MaPB, NguoiQL, NgaySinh) và tập phụ thuộc hàm {MaNV->HoTenNV, Luong, MaPB, MaTruongPhong, NgaySinh; MaPB->MaTruongPhong}. Xác định dạng chuẩn cao nhất cuả bảng nhân viên.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔ Tập FD dùng tên MaTruongPhong, lược đồ ghi NguoiQL; coi là một.

### Câu 237 · F

Cho lược đồ quan hệ R(A,B,C,D) và tập phụ thuộc hàm F={AB->C,D->B,C->ABD}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **3**. ✔ máy

### Câu 238 · F

Cho lược đồ quan hệ R(A,B,C,D,E,H) và tập phụ thuộc hàm F={A->E,C->D,E->DH}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **1**. ✔ máy

### Câu 239 · F

Cho lược đồ quan hệ R(A,B,C,D,E,I) và tập phụ thuộc hàm F={ACD->EBI,CE->AD}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **4**. ✔ máy

### Câu 240 · E

Cho lược đồ quan hệ R(B,F,D,H,I) và tập phụ thuộc hàm T={B->HI,H->FD,BD->F}. Tìm bao đóng cuả tập thuộc tính {BH}.

1. {FDHI}
2. {BFDH}
3. {BFDHI}
4. {BFHI}

Gốc: **3**. ✔ máy

### Câu 241 · E

Cho lược đồ quan hệ R(B,P,V,L,H) và tập phụ thuộc hàm F={B->P, P->V, PV->B,B->L,H->B, L->H}. Tập thuộc tính nào sau đây không phải là khoá?

1. L
2. B
3. H
4. Tất cả các phương án trên đều là khoá.

Gốc: **4**. ✔ máy

### Câu 242 · E

Cho lược đồ quan hệ R(C,A,M,I,Z) và tập phụ thuộc hàm T={C->IZ,I->AM,CM->A}. Tìm bao đóng cuả tập thuộc tính {AIZ}.

1. {CAMI}
2. {AMIZ}
3. {CIAM}
4. {ZIMC}

Gốc: **2**. ✔ máy

### Câu 243 · F

Cho lược đồ quan hệ R(C,F,O,A,K) và tập phụ thuộc hàm T={C->AK,A->FO,CO->F}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔ máy

### Câu 244 · E

Cho lược đồ quan hệ R(E,S,J,W,N) và tập phụ thuộc hàm F={ES->JN, S->W, W->E}. Phụ thuộc hàm nào sau đây không được suy diễn ra từ tập F?

1. SJ->WN
2. S->N
3. ES->E
4. EW->JN

Gốc: **4**. ✔ máy

### Câu 245 · E

Cho lược đồ quan hệ R(F,B,K,C,I) và tập phụ thuộc hàm T={FB->KI, B->C, C->F}. Phụ thuộc hàm nào sau đây không được suy diễn ra từ tập T?

1. FC->KI
2. B->I
3. BK->CI
4. FB->F

Gốc: **1**. ✔ máy

### Câu 246 · F

Cho lược đồ quan hệ R(G,M,V,N,H,P) và tập phụ thuộc hàm F={G->M,G->N, G->H, G->P , M->V, NHP->M}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **2**. ✔ máy

### Câu 247 · E

Cho lược đồ quan hệ R(I,Q,N,C,H) và tập phụ thuộc hàm F={IQ->NH, Q->C, C->I}. Phụ thuộc hàm nào sau đây không được suy diễn ra từ tập F?

1. QN->CH
2. IC->NH
3. IQ->I
4. Q->H

Gốc: **2**. ✔ máy

### Câu 248 · F

Cho lược đồ quan hệ R(N,G,P,M) và tập phụ thuộc hàm F={NGP->M, M->P}. Xác định dạng chuẩn cao nhất cuả lược đồ quan hệ R.

1. Dạng chuẩn 1 (1NF)
2. Dạng chuẩn 2 (2NF)
3. Dạng chuẩn 3 (3NF)
4. Dạng chuẩn Boyce-Codd (BCNF)

Gốc: **3**. ✔ máy

### Câu 249 · E

Cho lược đồ quan hệ R(S,G,F,Y,N) và tập phụ thuộc hàm T={S->G, G->F, GF->S,S->Y,S->N,N->S}. Tập thuộc tính nào sau đây không phải là khoá?

1. N
2. GF
3. Y
4. S

Gốc: 3. ⚠ Khóa là S, N, G. Cả GF (siêu khóa, không tối thiểu) và Y đều không phải khóa. Câu 92 cùng kiểu thì đáp án gốc lại chọn siêu khóa GI.

### Câu 250 · H

SQL cung cấp một số các hàm thống kê theo nhóm. Hàm nào sau đây không có trong SQL?

1. MIN
2. MAX
3. COUNT
4. Average

Gốc: **4**. ✔
