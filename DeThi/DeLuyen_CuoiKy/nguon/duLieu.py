# Dữ liệu mẫu cho các câu SQL / đại số quan hệ. Trong đề, {{bang TEN.Bang}} được thay bằng bảng markdown,
# và taoDe.py chạy các câu SQL trên đúng dữ liệu này (SQLite, thêm MariaDB nếu có cờ --mariadb) để kiểm đáp án.
N = None
DL = {
    # Nhân viên, phòng ban, dự án
    'NV': [
        ('PhongBan', ['MaPB', 'TenPB'], [
            ('P1', 'Kỹ thuật'), ('P2', 'Kinh doanh'), ('P3', 'Nhân sự'), ('P4', 'Pháp chế')]),
        ('NhanVien', ['MaNV', 'HoTen', 'Luong', 'MaPB', 'MaQL'], [
            ('NV01', 'An', 1500, 'P1', N),
            ('NV02', 'Bình', 1200, 'P1', 'NV01'),
            ('NV03', 'Chi', N, 'P2', 'NV04'),
            ('NV04', 'Dũng', 2000, 'P2', N),
            ('NV05', 'Hà', 900, N, 'NV01'),
            ('NV06', 'Khoa', 1200, 'P3', 'NV04')]),
        ('DuAn', ['MaDA', 'TenDA', 'MaPB'], [
            ('DA1', 'Website', 'P1'), ('DA2', 'App', 'P1'), ('DA3', 'CRM', 'P2')]),
        ('ThamGia', ['MaNV', 'MaDA', 'SoGio'], [
            ('NV01', 'DA1', 10), ('NV01', 'DA2', 5), ('NV02', 'DA1', 20),
            ('NV03', 'DA3', N), ('NV04', 'DA3', 8), ('NV06', 'DA1', 4)]),
    ],
    # Sinh viên, môn học, đăng ký
    'SV': [
        ('SinhVien', ['MaSV', 'HoTen', 'Lop', 'NamSinh'], [
            ('SV1', 'An', 'AT1', 2005), ('SV2', 'Bình', 'AT1', 2004), ('SV3', 'Chi', 'AT2', 2005),
            ('SV4', 'Dương', 'AT2', N), ('SV5', 'Hải', N, 2005)]),
        ('MonHoc', ['MaMH', 'TenMH', 'SoTC'], [
            ('CSDL', 'Cơ sở dữ liệu', 3), ('MMT', 'Mạng máy tính', 3), ('ATTT', 'An toàn thông tin', 2),
            ('TRR', 'Toán rời rạc', 4)]),
        ('DangKy', ['MaSV', 'MaMH', 'Diem'], [
            ('SV1', 'CSDL', 8), ('SV1', 'MMT', 6), ('SV2', 'CSDL', 9), ('SV2', 'ATTT', N),
            ('SV3', 'CSDL', 5), ('SV3', 'MMT', 7), ('SV3', 'ATTT', 9), ('SV4', 'MMT', 4)]),
    ],
    # Khách hàng, đơn hàng
    'BH': [
        ('KhachHang', ['MaKH', 'TenKH', 'ThanhPho'], [
            ('K1', 'Lan', 'Hà Nội'), ('K2', 'Minh', 'Đà Nẵng'), ('K3', 'Nga', 'Hà Nội'), ('K4', 'Phúc', N), ('K5', 'Quân', 'Hà Nội'),
            ('K6', 'Sơn', 'Hà Nội')]),
        ('DonHang', ['MaDH', 'MaKH', 'NgayDat', 'TongTien'], [
            ('D1', 'K1', '2026-10-02', 500), ('D2', 'K1', '2026-11-15', 300), ('D3', 'K2', '2026-11-20', 700),
            ('D4', 'K3', '2026-12-01', N), ('D5', 'K2', '2026-12-03', 200),
            ('D6', 'K3', '2026-12-05', 900), ('D7', 'K6', '2026-12-08', 1200)]),
    ],
    # Quan hệ trừu tượng cho đại số quan hệ
    'RS': [
        ('R', ['A', 'B'], [(1, 'x'), (2, 'y'), (3, 'x'), (4, 'z')]),
        ('S', ['B', 'C'], [('x', 10), ('y', 20), ('w', 30)]),
        ('T', ['A', 'B'], [(1, 'x'), (2, 'w'), (5, 'y')]),
    ],
}
