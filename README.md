# CSDL_Practicing

Tài liệu ôn tập môn **Cơ sở dữ liệu** (PTIT, cô Đỗ Thanh Hà).

## Cấu trúc

```
LoTrinhHoc.md                     Lộ trình ôn thi kết thúc học phần (từ 15/12/2026): giai đoạn A–I, bài luyện từng bài, tiến độ
BaiGiang/                         Slide bài giảng, xếp theo chương
├── Chuong1_KhaiNiemCoBan/
│   ├── 01_KhaiNiemCoBan_Phan1.pdf
│   └── 02_KhaiNiemCoBan_Phan2.pdf
├── Chuong2_MoHinhDuLieu/
│   ├── 03_MoHinhThucTheLienKet_ER.pdf
│   ├── 04_ER_TinhChinh_EER.pdf
│   ├── 05_MoHinhQuanHe_AnhXaER.pdf
│   ├── 06_SQL_DaiSoQuanHe_RangBuoc.pdf
│   ├── 11_SQL_TruyVanCoBan.pdf    SQL truy vấn cơ bản: SELECT, WHERE, NULL, ORDER BY, JOIN, UNION
│   ├── 11_SQL_TruyVanCoBan_BangTraCuu.md  Bảng cú pháp + quy tắc để code SQL, lọc từ file 11
│   ├── 12_SQL_TruyVanCon_GomNhom.pdf  SQL Part 2 (6/11/2026): truy vấn con, EXISTS/IN/ALL/ANY, GROUP BY, HAVING
│   └── 13_SQL_CapNhat_GiaoDich_RangBuoc.pdf  SQL Part 3 (21/11/2026): INSERT/UPDATE/DELETE, giao dịch, ACID, mức cô lập, ràng buộc, khóa ngoại
└── Chuong3_PhuThuocHam/
    ├── 08_PhuThuocHam.pdf         Bài 6: phụ thuộc hàm (9/10/2026)
    ├── 09_ChuanHoa_CacDangChuan.pdf  Chuẩn hóa: 1NF, 2NF, 3NF, BCNF (16/10/2026)
    └── 10_ChuanHoa_PhanRa_BCNF_3NF.pdf  Bản mở rộng của 09 (50 trang, buổi 23/10): thêm phân rã BCNF, tổng hợp 3NF, bài tập slide 48
BaiTap/
├── ERD/
│   └── BaiTap_MoHinhERD.pdf       4 bài ERD: khóa, thực thể yếu, IS-A, bản số 1:1/1:M/M:N (chưa có lời giải)
├── RA_NangCao/
│   ├── 07_BaiTapNangCao_DaiSoQuanHe.pdf
│   └── LoiGiai_07_DaiSoQuanHe.docx
├── SQL_DBLab/
│   ├── PhanLoai_SQL.md            Mục lục 71 bài SQL theo phần (G/H/I của lộ trình) và độ khó, cách ra đề luyện
│   ├── NganHang_SQL_DBLab.md      39 bài SQL làm trên DB-Lab (chép từ chat Gemini), lời giải đã chạy thử
│   ├── DeBai_ThucHanhSQL_CST0684.md  Đề cuộc thi "Thực hành SQL - ATTT TN" (30/10/2026), 27/30 câu, chỉ có đề
│   ├── DeLuyen_VanDeThi.md        12 đề luyện tự soạn theo văn đề thi, có script dữ liệu
│   └── ChayThu/                   Script tạo dữ liệu mẫu và chạy lời giải (MySQL/MariaDB); 05 là lời giải 12 đề luyện
└── ThucHanh/
    └── MauBaoCao_ThucHanh.docx    Mẫu báo cáo thực hành LAB_01/02 của bộ môn
BuoiHoc/                          Ghi hình và ghi chú từng buổi (YYYY-MM-DD_ChuDe)
├── 2026-10-09_PhuThuocHam/
│   ├── GhiHinh_19h13.mp4
│   └── GiaoBai.md                 Bài cô giao, nộp Classroom, hạn 12h đêm thứ 2 (12/10)
└── 2026-10-23_PhanRa_BCNF_3NF/
    ├── Anh/                       18 ảnh: slide 36–53 (bản 55 trang chiếu trên lớp) và bảng phấn chữa bài
    └── GhiChep.md                 Phân rã BCNF, tổng hợp 3NF, lời giải 11 bài slide 48
DeThi/
├── NGUON_PRDP.md                 Danh mục mọi nguồn đề luyện (đề, bài tập, câu hỏi, trắc nghiệm, SQL) và cách tạo đề
├── HUONG_DAN_RA_DE.md            Phong cách ra đề, rút từ 4 đề thật (mục 8: đề giữa kỳ trên giấy)
├── NganHang_Test1_EER.md          Test 1 "Chương 1 và Mô hình EER" (28/9): 43/55 câu
├── NganHang_Test2_RA.md           Test 2 "RA - ATTT" (9/10): đủ 74 câu
├── NganHang_Test3_FD.md           Test 3 "FD - ATTT" (16/10): 18/96 câu
├── NganHang_GiuaKy_MaDe104.md    Đề giữa kỳ mã 104: đáp án, nhận xét bài làm, biến thể mã 103
├── NganHang_BoSung_DBLab.md      10 câu trắc nghiệm chép thêm từ DB-Lab (ER, RA, FD, dạng chuẩn), 5 câu mới
├── DapAnChinhThuc/               Đáp án của hệ thống cho đủ câu Test 1–3, trích ẩn danh từ file kết quả thi cả lớp
│   ├── Test1_EER.md               55 câu (ảnh ERD chỉ có link tới server DB-Lab)
│   ├── Test2_RA.md                73 nội dung câu (đề 74 câu, một câu lặp)
│   ├── Test3_FD.md                66 nội dung câu (đề 96 câu, nhiều câu lặp)
│   └── nguon/trichDapAn.py        Script trích từ file xlsx (file xlsx gốc không đưa lên repo)
├── GiuaKy_MaDe104/               Đề giữa kỳ dựng lại từ ảnh, chữ bôi đen được
│   ├── DeGiuaKy_CSDL_MaDe104.pdf
│   ├── DeGiuaKy_CSDL_MaDe104.docx
│   └── nguon/                     LaTeX (PDF), taoDocx.js (Word), build.sh dựng lại cả hai
├── DeLuyen_GiuaKy/               10 đề thi thử mã 201–210, cùng khung với mã 104
│   ├── DeLuyen_GiuaKy_MaDe201.pdf, .docx … DeLuyen_GiuaKy_MaDe210.pdf, .docx
│   ├── DapAn_DeLuyen_GiuaKy.md    Đáp án 10 đề (tính tự động, có lý do)
│   └── nguon/                     cacDe.py (đặc tả đề), nganHangA.py (câu trắc nghiệm), taoDe.py, taoDocx.js, build.sh
├── DeLuyen_CuoiKy/               10 đề trắc nghiệm luyện cuối kỳ mã 301–310, 40 câu rải đều giai đoạn A–I
│   ├── DeLuyen_CuoiKy_MaDe301.md, .pdf … DeLuyen_CuoiKy_MaDe310.md, .pdf
│   ├── DapAn_DeLuyen_CuoiKy.md    Đáp án, lời giải, nguồn từng câu, ba công thức đề và bảng phủ 73 dạng câu
│   └── nguon/                     congThuc.py (dạng câu, công thức), cau_A–I.txt (câu viết tay), cauTinh.py + fdgen.py
│                                  (câu FD/chuẩn hóa tính bằng fd.py), duLieu.py (bảng mẫu cho câu SQL), taoDe.py, inPdf.js, build.sh
├── TracNghiemTruong/             Trắc nghiệm của trường, xếp hàng đầu cùng Phần A đề giữa kỳ
│   ├── NganHang345/               Ngân hàng đề hệ ĐHTX (2007), 345 câu, không đáp án; GhiChu.md xếp câu theo giai đoạn
│   └── TracNghiem250/             250 câu có đáp án tô đỏ (anh chị khóa trên chia sẻ)
│       ├── GhiChu.md              Nguồn, đáp án tin được đến đâu, cách dùng
│       ├── TracNghiem250_DapAn.md Đủ 250 câu, giai đoạn A–I, đáp án gốc và kết quả Claude kiểm lại
│       ├── TracNghiem_CSDL_250cau.pdf  File gốc (hình ER đã mất do bản nén)
│       └── nguon/                 taoNganHang.py (trích PDF → .md), kiemFD.py (tính lại câu FD/dạng chuẩn)
└── AnhGoc/                       Ảnh chụp đề thật (nén)
    ├── Test1_EER_FirstTestCSDL.7z
    ├── Test2_RA_2026-10-09.rar
    ├── Test3_FD_2026-10-16.7z
    └── GiuaKy_MaDe104.7z          7 ảnh đề giữa kỳ (ảnh 04 là trang 3 mã đề 103)
TaiLieuThamKhao/                  Tài liệu ngoài bài giảng của cô, để tham khảo
└── ChuongTrinhCu/                Chương trình cũ (không phải phạm vi đề của khóa đổi mới)
    ├── GhiChu_ChuongTrinhCu.md    Nguồn, phần trùng/ngoài chương trình mới, thuật ngữ cũ ↔ mới
    ├── GiaoTrinh_CSDL_PhamTheQue_2006.pdf  Giáo trình 7 chương, trắc nghiệm + bài tập cuối chương
    └── SlideKhoaTruoc/            12 slide khóa trước (01–12), chép từ repo công khai huyinit/CSDL-PTIT
TaiLieuGoc/                       Tài liệu gốc tự tổng hợp, chưa chọn lọc
├── TongHop_Gemini_DeepSeek_2026-12-05.md  Chép 12 chat Gemini (Phần 1) và 64 ảnh đề gửi DeepSeek (Phần 2)
└── Gemini_GiaiDe_TracNghiem_2026-12-08.md  Chat Gemini giải 10 câu trắc nghiệm DB-Lab (bản gốc của NganHang_BoSung_DBLab)
```

## Quy ước

- Slide đánh số `NN_` theo thứ tự cô phát, tên file mô tả nội dung (không dấu, không khoảng trắng).
- Mỗi buổi học có thư mục riêng trong `BuoiHoc/`, tên bắt đầu bằng ngày.
- Bài tập không gắn với buổi học cụ thể để trong `BaiTap/`; lời giải để cạnh đề.
- Tài liệu gốc tự tổng hợp (chép lại chat, ảnh) để trong `TaiLieuGoc/`; phần đã chọn lọc và kiểm tra thì chuyển sang `BaiTap/` hoặc `DeThi/`.
- Tài liệu lấy từ ngoài (khóa trước, chương trình cũ, repo công khai) để trong `TaiLieuThamKhao/`, mỗi nhóm có một file ghi chú nguồn và
  cách dùng.
- Repo đã để private nhưng vẫn không đưa lên dữ liệu cá nhân của người khác (họ tên, mã sinh viên, IP, điểm từng người). Tài
  liệu có dữ liệu như vậy thì chỉ trích phần nội dung học, ẩn danh (ví dụ `DeThi/DapAnChinhThuc/`).
