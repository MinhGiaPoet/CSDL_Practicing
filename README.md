# CSDL_Practicing

Tài liệu ôn tập môn **Cơ sở dữ liệu** (PTIT, cô Đỗ Thanh Hà).

## Cấu trúc

```
LoTrinhHoc.md                     Lộ trình học lại từ đầu (từ 16/10/2026), có đánh dấu tiến độ
BaiGiang/                         Slide bài giảng, xếp theo chương
├── Chuong1_KhaiNiemCoBan/
│   ├── 01_KhaiNiemCoBan_Phan1.pdf
│   └── 02_KhaiNiemCoBan_Phan2.pdf
├── Chuong2_MoHinhDuLieu/
│   ├── 03_MoHinhThucTheLienKet_ER.pdf
│   ├── 04_ER_TinhChinh_EER.pdf
│   ├── 05_MoHinhQuanHe_AnhXaER.pdf
│   └── 06_SQL_DaiSoQuanHe_RangBuoc.pdf
└── Chuong3_PhuThuocHam/
    ├── 08_PhuThuocHam.pdf         Bài 6: phụ thuộc hàm (9/10/2026)
    └── 09_ChuanHoa_CacDangChuan.pdf  Chuẩn hóa: 1NF, 2NF, 3NF, BCNF (16/10/2026)
BaiTap/
├── RA_NangCao/
│   ├── 07_BaiTapNangCao_DaiSoQuanHe.pdf
│   └── LoiGiai_07_DaiSoQuanHe.docx
└── SQL_DBLab/
    ├── NganHang_SQL_DBLab.md      39 bài SQL làm trên DB-Lab (chép từ chat Gemini), lời giải đã chạy thử
    └── ChayThu/                   Script tạo dữ liệu mẫu và chạy lời giải (MySQL/MariaDB)
BuoiHoc/                          Ghi hình và ghi chú từng buổi (YYYY-MM-DD_ChuDe)
├── 2026-10-09_PhuThuocHam/
│   ├── GhiHinh_19h13.mp4
│   └── GiaoBai.md                 Bài cô giao, nộp Classroom, hạn 12h đêm thứ 2 (12/10)
└── 2026-10-23_PhanRa_BCNF_3NF/
    ├── Anh/                       18 ảnh: slide 36–53 (bản 55 trang) và bảng phấn chữa bài
    └── GhiChep.md                 Phân rã BCNF, tổng hợp 3NF, lời giải 11 bài slide 48
DeThi/
├── HUONG_DAN_RA_DE.md            Phong cách ra đề, rút từ các đề thật
├── NganHang_Test1_EER.md          Test 1 "Chương 1 và Mô hình EER" (28/9): 43/55 câu
├── NganHang_Test2_RA.md           Test 2 "RA - ATTT" (9/10): đủ 74 câu
├── NganHang_Test3_FD.md           Test 3 "FD - ATTT" (16/10): 18/96 câu
└── AnhGoc/                       Ảnh chụp đề thật (nén)
    ├── Test1_EER_FirstTestCSDL.7z
    ├── Test2_RA_2026-10-09.rar
    └── Test3_FD_2026-10-16.7z
TaiLieuGoc/                       Tài liệu gốc tự tổng hợp, chưa chọn lọc
└── TongHop_Gemini_DeepSeek_2026-12-05.md  Chép 12 chat Gemini (Phần 1) và 64 ảnh đề gửi DeepSeek (Phần 2)
```

## Quy ước

- Slide đánh số `NN_` theo thứ tự cô phát, tên file mô tả nội dung (không dấu, không khoảng trắng).
- Mỗi buổi học có thư mục riêng trong `BuoiHoc/`, tên bắt đầu bằng ngày.
- Bài tập không gắn với buổi học cụ thể để trong `BaiTap/`; lời giải để cạnh đề.
- Tài liệu gốc tự tổng hợp (chép lại chat, ảnh) để trong `TaiLieuGoc/`; phần đã chọn lọc và kiểm tra thì chuyển sang `BaiTap/` hoặc `DeThi/`.
