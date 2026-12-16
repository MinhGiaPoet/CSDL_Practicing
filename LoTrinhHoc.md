# Lộ trình ôn thi kết thúc học phần CSDL

Bắt đầu: 15/12/2026. Ôn lại từ đầu, đi lần lượt A → I theo đúng thứ tự cô dạy.

Bản trước là lộ trình "học lại từ đầu" (16/10–08/12/2026), có tiến độ và nhật ký. Muốn xem lại thì mở `LoTrinhHoc.md` ở commit
`12928e9`.

## Cách ôn

- **Mỗi lượt một bài** (một dòng trong bảng). Bài nhỏ có thể gộp khi bạn xin. Mỗi bài có ba bước:
  1. **Tóm tắt**: những gì cần nhớ và hay ra đề, bám slide của cô Đỗ Thanh Hà, ghi rõ số slide.
     - Tách rõ **📄 Slide nói** (nội dung của cô, giữ đúng ý và số liệu) và **💡 Giải thích thêm** (do Claude thêm).
     - Phần ngoài slide đánh dấu **(bổ sung)**.
     - Xem trực tiếp ảnh slide trước khi tóm tắt, vì nhiều slide chỉ có hình.
  2. **Làm bài**: vài câu luyện lấy từ cột "Luyện" (hoặc biến thể của chúng). Bạn làm trước rồi mới xem đáp án.
  3. **Chữa**: chỉ ra chỗ sai và vì sao. Sai về khái niệm thì giảng lại bằng cách khác (ví dụ nhỏ hơn, có hình), không nhắc lại
     y nguyên.
- Gõ **"tiếp"** để sang bài sau. Chỗ nào chưa vững thì xin **"giảng kỹ"**: Claude giảng từng mục ngắn, có ví dụ đời thường và
  câu tự kiểm tra như lúc học mới.
- Bảng ví dụ giữ nhỏ (3–4 hàng). Bảng to thì đi từng bước.
- **Trắc nghiệm** theo thứ bậc ở đầu mục 1 `DeThi/NGUON_PRDP.md`:
  - hàng đầu là Phần A đề giữa kỳ (GK104) và hai bộ trắc nghiệm của trường (NH345, TN250);
  - Test 1–3 và nganHangA để luyện riêng từng chương.
- **Đề tổng hợp:** 10 đề trắc nghiệm luyện cuối kỳ mã 301–310 (`DeThi/DeLuyen_CuoiKy/`), 40 câu rải đều A–I. Ba đề 301–303
  phủ đủ mọi dạng câu; làm xen kẽ khi đã ôn qua vài giai đoạn, câu thuộc giai đoạn chưa ôn thì để sau.
- **Cuối mỗi giai đoạn** có một đề ngắn kiểu đề thật.
  - Nguồn đề và cách tạo đề: `DeThi/NGUON_PRDP.md`.
  - Đáp án hệ thống (đủ câu) của Test 1–3 ở `DeThi/DapAnChinhThuc/`, kèm tỉ lệ lớp làm đúng từng câu.
- Phần SQL (G, H, I) ưu tiên dạng bài của "ATTT - Final test" (đánh dấu ⭐ trong `BaiTap/SQL_DBLab/PhanLoai_SQL.md`).

**Ký hiệu**
- Trạng thái: ⬜ chưa ôn · 🟨 đang ôn · ✅ xong.
- Trong cột "Luyện", đường dẫn rút gọn theo `DeThi/NGUON_PRDP.md`:
  - "08 tr.31" là trang 31 của slide file 08;
  - "Test 1" là `DeThi/DapAnChinhThuc/Test1_EER.md` và `DeThi/NganHang_Test1_EER.md`;
  - "GK104" là đề giữa kỳ `DeThi/NganHang_GiuaKy_MaDe104.md`;
  - "nganHangA" là `DeThi/DeLuyen_GiuaKy/nguon/nganHangA.py`.
  - "NH345" và "TN250" là hai bộ **trắc nghiệm của trường** trong `DeThi/TracNghiemTruong/`. Chưa tìm thấy đề trắc nghiệm
    cuối kỳ khóa trước, nên hai bộ này xếp hàng đầu cùng Phần A đề giữa kỳ.
    - NH345: ngân hàng đề 345 câu (2007), không có đáp án, dùng thuật ngữ cũ (xem `NganHang345/GhiChu.md`).
    - TN250: bộ 250 câu có đáp án đã kiểm, `TracNghiem250/TracNghiem250_DapAn.md`. Danh sách câu theo giai đoạn ở bảng đầu
      file; bỏ câu ⚠ và 🖼, câu ❌ dùng đáp án Claude ghi.
  - "GT" là giáo trình 2006 trong `TaiLieuThamKhao/ChuongTrinhCu/`, chỉ để tham khảo (xem `GhiChu_ChuongTrinhCu.md` ở đó).

## Giai đoạn A. Chương 1: Khái niệm cơ bản (file 01, 02)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| A1 | CSDL là gì, vì sao không lưu bằng tệp thường | 01: 3–18, 22–23 | | ⬜ |
| A2 | Hệ quản trị CSDL (DBMS): 5 chức năng, hệ CSDL gồm 4 thành phần | 01: 19–20 | | ⬜ |
| A3 | Các mô hình CSDL qua thời gian: tệp, phân cấp, mạng, quan hệ, hướng đối tượng, NoSQL | 01: 21–28 | | ⬜ |
| A4 | Bên trong DBMS: lưu trữ và siêu dữ liệu, bộ quản lý lưu trữ, bộ xử lý truy vấn, giao dịch ACID | 01: 35–41 · 02: 3–8 | 02 tr.20 | ⬜ |
| A5 | Dữ liệu và thông tin; dữ liệu lưu trữ và dữ liệu dẫn xuất | 01: 42–45 · 02: 9–13 | 02 tr.20 | ⬜ |
| A6 | Con người và triển khai: DA, DBA, người dùng; ưu nhược của DBMS; On-Premise và Cloud | 02: 14–25 | 02 tr.26 | ⬜ |
| A7 | Kiến trúc 3 mức, lược đồ và thể hiện, ánh xạ giữa các mức | 02: 26–36 | | ⬜ |

Đề cuối giai đoạn: các câu Chương 1 trong Test 1. Chương này ít đề, phần lớn phải tự ra theo slide.

Trắc nghiệm của trường: NH345 câu 1–30, 157–170, 248–258 (câu 31–44, 259–264 về mô hình phân cấp/mạng chỉ cần lướt); TN250 16 câu giai đoạn A (khái niệm DBMS, dữ liệu và thông tin, DBA).

Luyện thêm (chương trình cũ): GT chương 1 trắc nghiệm tr.19.

## Giai đoạn B. Mô hình thực thể liên kết ER và EER (file 03, 04)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| B1 | Mô hình dữ liệu: 3 thành phần, phân loại, quy trình thiết kế CSDL | 03: 3–9 | | ⬜ |
| B2 | Bài toán "Công ty"; thực thể, tập thực thể, các loại thuộc tính | 03: 10–18 | ERD bài 1 | ⬜ |
| B3 | Liên kết, bản số (min, max), 1:1 / 1:N / M:N, ràng buộc tham gia | 03: 19–30 | ERD bài 4 | ⬜ |
| B4 | Thực thể yếu: thực thể định danh, khóa bộ phận | 03: 31–32 · 04: 25–28 | ERD bài 2 · 04 tr.66 bài 3 | ⬜ |
| B5 | Tỉ lệ lực lượng ảnh hưởng tới khóa; đặt thuộc tính của liên kết ở đâu | 04: 5–19 | 04 tr.19 · 04 tr.66 bài 1 | ⬜ |
| B6 | Tinh chỉnh lược đồ: thực thể hay thuộc tính, liên kết hay thực thể | 04: 20–24 | 04 tr.64 · 04 tr.66 bài 2 | ⬜ |
| B7 | ER mở rộng: cụ thể hóa, tổng quát hóa, kế thừa, 3 loại ràng buộc | 04: 29–39 | ERD bài 3 · 04 tr.66 bài 4 | ⬜ |
| B8 | Kết hợp, liên kết nhiều ngôi, ER và UML, toàn vẹn tham chiếu | 04: 40–61 | 04 tr.43–44 | ⬜ |
| B9 | Tổng kết và luyện vẽ ER từ đề bài | 04: 62–66 · 03: 33 | Test 1 | ⬜ |

ERD là `BaiTap/ERD/BaiTap_MoHinhERD.pdf` (chưa có lời giải), cô gửi 28/8 trong bài "Link tự học".

Video tự học cô gửi cùng bài đó (link cũng ở 03 tr.33): "Hai vai trò Giám sát và Bị giám sát có bị ngược nhau hay không?"
(3 phút), https://www.youtube.com/watch?v=PO7w9NnFlpo. Video nói về vai trò trong liên kết đệ quy (B3).

Trắc nghiệm của trường: NH345 câu 52–54, 178–179; TN250 17 câu giai đoạn B (8 câu cần hình đã mất).

Luyện thêm (chương trình cũ): GT chương 2 trắc nghiệm tr.40.

## Giai đoạn C. Mô hình quan hệ và ánh xạ ER → quan hệ (file 05)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| C1 | Quan hệ: định nghĩa, thuật ngữ, đặc tính, khác bảng SQL, lược đồ và thể hiện | 05: 3–15 | 05 tr.15 · 05 tr.57 câu ôn 1 | ⬜ |
| C2 | Khóa; 3 ràng buộc toàn vẹn; xử lý khi vi phạm tham chiếu | 05: 16–18 | 05 tr.57 câu ôn 4 | ⬜ |
| C3 | Ánh xạ bước 1–3: thực thể mạnh, thực thể yếu, liên kết nhị phân | 05: 19–33 | 05 tr.57 bài 2, câu ôn 2 | ⬜ |
| C4 | Ánh xạ bước 4–7: thực thể kết hợp, đệ quy, nhiều ngôi, lớp cha/lớp con | 05: 34–51 | 05 tr.57 bài 1, câu ôn 3 | ⬜ |
| C5 | Áp dụng cho bài Công ty + luyện đề kiểu Test 1 (EER) | 05: 52–58 | 05 tr.57 bài 3 · Test 1 · nganHangA (er) · GK104 Phần D | ⬜ |

Trắc nghiệm của trường: NH345 câu 45–51, 265–272; TN250 29 câu giai đoạn C (ánh xạ ER, khóa, lược đồ).

## Giai đoạn D. SQL, đại số quan hệ, ràng buộc (file 06, 07)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| D1 | Phát hiện lỗi thiết kế (ví dụ ngân hàng); SQL tạo bảng, PRIMARY KEY, UNIQUE, NULL | 06: 3–21 | 06 tr.4–8 (bài ngân hàng a–g, có gợi ý lời giải) | ⬜ |
| D2 | Vì sao cần RA; σ (chọn) và π (chiếu) | 06: 22–24, 29–31 | 06 tr.40–41 (lời giải 08 tr.4–8) | ⬜ |
| D3 | Khả hợp; ∪, ∩, − | 06: 25–28 | 06 tr.40–41 · file 07 Phần A | ⬜ |
| D4 | × (tích), ⋈ (kết tự nhiên), ⋈θ, ρ (đổi tên) | 06: 32–36 | 06 tr.40–41 · file 07 Phần A | ⬜ |
| D5 | Cây biểu thức, đối chiếu với SQL, đếm số bộ của kết quả | 06: 37–39 (+ bổ sung) | Test 2 | ⬜ |
| D6 | Phép chia ÷, các câu "tất cả", "chưa từng" | 07 (+ bổ sung) | file 07 Phần B | ⬜ |
| D7 | Bài tập Product/PC/Laptop/Printer và bài tập file 07 | 06: 40–41 · 07 | 06 tr.40–41 · file 07 | ⬜ |
| D8 | Ràng buộc bằng RA ("tập vi phạm rỗng") + luyện đề kiểu Test 2 (RA) | 06: 42–52 | 06 tr.50–51 (lời giải 08 tr.9–10) · file 07 Phần C · Test 2 · GK104 Phần E | ⬜ |

File 07 là `BaiTap/RA_NangCao/07_BaiTapNangCao_DaiSoQuanHe.pdf` (lời giải trong `LoiGiai_07_DaiSoQuanHe.docx`).

Trắc nghiệm của trường: NH345 câu 110–127, 171–177, 229–232, 297–304, 332–345 (đổi SQL ↔ RA); TN250 9 câu giai đoạn D (chỉ là câu khái niệm phép toán).

Luyện thêm (chương trình cũ): GT chương 5 bài tập tr.150–153 (viết bằng RA).

## Giai đoạn E. Phụ thuộc hàm (file 08)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| E1 | Vì sao cần FD; định nghĩa; FD tầm thường | 08: 11–17 | 08 tr.14–15 · nganHangA (fd) | ⬜ |
| E2 | Hệ tiên đề Armstrong và quy tắc suy diễn | 08: 18–22 | GiaoBai bài 3 | ⬜ |
| E3 | Khóa, siêu khóa, thuộc tính khóa | 08: 23–26 | 08 tr.26 · nganHangA (k) | ⬜ |
| E4 | Bao đóng của tập thuộc tính | 08: 27–31 | 08 tr.31 · GiaoBai bài 1 · GK104 Phần B1 | ⬜ |
| E5 | Thuật toán tìm mọi khóa (nhóm L/M/R/N) | 08: 32–37 | 08 tr.36–37 · GiaoBai bài 1, 2 · GK104 Phần B2 | ⬜ |
| E6 | Phủ tối thiểu, phép chiếu FD + bài tập slide 44 | 08: 38–45 | GiaoBai (4 bài) · GK104 Phần B3, C2 | ⬜ |

GiaoBai là `BuoiHoc/2026-10-09_PhuThuocHam/GiaoBai.md`. Đề cuối giai đoạn lấy từ Test 3 (`DeThi/DapAnChinhThuc/Test3_FD.md`) và
các đề thi thử 201–210.

Trắc nghiệm của trường: NH345 câu 55–94, 180–207, 273–284, bài tính 324–331; TN250 38 câu giai đoạn E (bao đóng, khóa, FD suy diễn, FD dư thừa; nhiều câu tính được).

Luyện thêm (chương trình cũ): GT chương 3: trắc nghiệm tr.69, khoảng 40 bài tập tr.72–77.

## Giai đoạn F. Chuẩn hóa (file 09, 10)

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| F1 | Bất thường; phân rã; kết nối không mất mát; bảo toàn phụ thuộc | 09: 4–12 | nganHangA (d) · GK104 Phần C1 | ⬜ |
| F2 | 1NF và 2NF (ví dụ hóa đơn INVOICE) | 09: 13–24 | nganHangA (n) | ⬜ |
| F3 | 3NF và BCNF; khi nào 3NF khác BCNF | 09: 25–34 | 09 tr.32–34 · nganHangA (n) | ⬜ |
| F4 | Thuật toán phân rã BCNF; ví dụ R(A,B,C,D,E); vì sao có lúc nên dừng ở 3NF | 10: 35–38 · `GhiChep` mục 1–2 | GK104 Phần F2 | ⬜ |
| F5 | Thuật toán tổng hợp 3NF; ví dụ 3NF (1) và (2) | 10: 39–47 · `GhiChep` mục 3–6 | GK104 Phần F1 | ⬜ |
| F6 | Bài tập 11 lược đồ (tìm khóa, xét BCNF/3NF, phân rã) | 10: 48 · `GhiChep` mục 7–9 | 10 tr.48 (lời giải `GhiChep` mục 7) | ⬜ |

File 10 là `10_ChuanHoa_PhanRa_BCNF_3NF.pdf` (50 trang, cô gửi 29/10). Bản PDF này không có các slide lời giải bài 1, 3, 11 mà buổi
học chiếu; lời giải đủ 11 bài ở `BuoiHoc/2026-10-23_PhanRa_BCNF_3NF/GhiChep.md`.

Đề cuối giai đoạn lấy từ:
- câu dạng chuẩn trong Test 3;
- `DeThi/NganHang_BoSung_DBLab.md`;
- một đề thi thử giữa kỳ (201–210) làm trọn.

Trắc nghiệm của trường: NH345 câu 86–109, 208–227, 285–296; TN250 49 câu giai đoạn F (xác định dạng chuẩn cao nhất, định nghĩa 1NF–BCNF).

Luyện thêm (chương trình cũ): GT chương 4: trắc nghiệm tr.94, khoảng 19 bài tách 3NF/BCNF tr.96–99.

## Giai đoạn G. SQL truy vấn cơ bản (file 11)

Có bảng tra cứu sẵn: `BaiGiang/Chuong2_MoHinhDuLieu/11_SQL_TruyVanCoBan_BangTraCuu.md` (mục 13 có câu tự kiểm tra). Bài luyện cho
từng mục G, H, I lấy theo bảng tổng hợp của `BaiTap/SQL_DBLab/PhanLoai_SQL.md`.

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| G1 | Thứ tự xử lý mệnh đề; SELECT, bí danh, DISTINCT; WHERE và các toán tử | 11: 8–18 | PhanLoai G1–G3 | ⬜ |
| G2 | Chuỗi, LIKE, ngày giờ | 11: 19–22 | PhanLoai G1–G3 | ⬜ |
| G3 | NULL và logic ba giá trị; ORDER BY | 11: 23–28 | 11 tr.25 · PhanLoai G1–G3 | ⬜ |
| G4 | Tích Đề-các, inner/theta join, outer join | 11: 29–40 | PhanLoai G4 | ⬜ |
| G5 | Tên trùng, biến bộ; UNION/INTERSECT/EXCEPT; bài tập có lời giải | 11: 41–48 | 11 tr.46–48 · PhanLoai G5 | ⬜ |

Trắc nghiệm của trường: NH345 câu 128–135, 233–235, 332–345; TN250 38 câu giai đoạn G (chọn câu SQL đúng, đoán kết quả/lỗi).

Luyện thêm (chương trình cũ): slide cũ `SlideKhoaTruoc/11`, `12`.

## Giai đoạn H. SQL truy vấn con, gom nhóm (file 12)

Luyện thêm: phần A, C, D của `BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md` (bài DB-Lab có lời giải đã chạy thử).

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| H1 | Truy vấn con là gì; truy vấn con trả về giá trị vô hướng | 12: 3–9 | 12 tr.25 (bài 1) | ⬜ |
| H2 | Điều kiện trên quan hệ: EXISTS, IN, ALL, ANY; NOT IN gặp NULL; điều kiện trên bộ | 12: 10–14 | 12 tr.27 (bài 3) · PhanLoai H1–H4 | ⬜ |
| H3 | Truy vấn con tương quan; viết lại bằng phép kết | 12: 15–21 | 12 tr.26 (bài 2) | ⬜ |
| H4 | Truy vấn con trong FROM; bài tập 1–3 | 12: 22–27 | 12 tr.25–27 | ⬜ |
| H5 | Hàm tổng hợp; GROUP BY một và nhiều cột; NULL khi gom nhóm | 12: 28–36 | 12 tr.42 (bài 4) · PhanLoai H5–H6 | ⬜ |
| H6 | HAVING; thứ tự thực thi logic; hàm tổng hợp lồng nhau; bài tập 4–8 | 12: 37–47 | 12 tr.43–46 (bài 5–8) · PhanLoai H5–H6 | ⬜ |

Trắc nghiệm của trường: NH345 câu 136–137, 236–237, 305–307; TN250 36 câu giai đoạn H (GROUP BY/HAVING, truy vấn con, IN/EXISTS/ALL).

Luyện thêm (chương trình cũ): GT chương 5 bài tập tr.150–153 (viết bằng SQL).

## Giai đoạn I. SQL cập nhật, giao dịch, ràng buộc (file 13)

Luyện thêm: phần B (DML) và E (giao dịch) của `BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md`. File 13 không có bài tập riêng; các mục
trống ở cột "Luyện" thì tự ra theo slide.

| # | Bài | Slide | Luyện | |
|---|---|---|---|---|
| I1 | Ôn DDL/DML; INSERT (hai dạng, chèn từ truy vấn con), UPDATE, DELETE theo bảng khác | 13: 4–18 | PhanLoai I1 (B ⭐, C, D ⭐) | ⬜ |
| I2 | DELETE, TRUNCATE và DROP; TRUNCATE có hoàn tác được không | 13: 19–23 | | ⬜ |
| I3 | Giao dịch, ví dụ chuyển khoản; bốn tính chất ACID | 13: 24–36 | Ngân hàng SQL mục E | ⬜ |
| I4 | Mất cập nhật, đọc bẩn, đọc không lặp lại, hàng ảo; bốn mức cô lập và cách các HQT cài đặt | 13: 37–51 | Ngân hàng SQL mục E | ⬜ |
| I5 | COMMIT, ROLLBACK, TRY…CATCH, ghi nhật ký trước (WAL), savepoint | 13: 52–59 | | ⬜ |
| I6 | NOT NULL và hai nghĩa của NULL; CHECK mức thuộc tính và mức bộ; khẳng định (assertion) | 13: 60–76 | | ⬜ |
| I7 | Khóa ngoại: hai kiểu vi phạm, ba chính sách; khóa, siêu khóa, PRIMARY KEY/UNIQUE; xóa ràng buộc | 13: 77–88 | Ngân hàng SQL D2 ⭐ (lỗi khóa ngoại 1451) · 05 tr.57 câu ôn 4 | ⬜ |
| I8 | Toàn vẹn thực thể, tham chiếu, miền; tóm tắt | 13: 89–93 | | ⬜ |

Chương trình cũ không có phần giao dịch; chỉ có ràng buộc trong `SlideKhoaTruoc/10_SQL_DDL.pdf` và INSERT/UPDATE/DELETE trong `11`.

Trắc nghiệm của trường: TN250 18 câu giai đoạn I (DDL, UPDATE/DELETE, khóa ngoại; không có giao dịch).

## Nhật ký

- 15/12/2026: chuyển sang lộ trình ôn thi kết thúc học phần, đặt lại mọi bài về ⬜. Thêm cột "Luyện" và `DeThi/NGUON_PRDP.md`.
  Bắt đầu từ A1.
- 16/12/2026: thêm tài liệu chương trình cũ (`TaiLieuThamKhao/ChuongTrinhCu/`) và dòng "Luyện thêm" dưới mỗi giai đoạn. Tiến độ
  không đổi.
- 16/12/2026: thêm bộ 250 câu có đáp án (ký hiệu TN250). Coi NH345 và TN250 là trắc nghiệm của trường, xếp hàng đầu cùng
  Phần A đề giữa kỳ; Test 1–3 chuyển sang vai trò luyện theo chương (không phải tham khảo), chuyển sang `DeThi/TracNghiemTruong/`; dòng "Trắc nghiệm của trường" dưới mỗi giai đoạn. Tiến độ không đổi.
- 16/12/2026: thêm 10 đề trắc nghiệm luyện cuối kỳ mã 301–310 (`DeThi/DeLuyen_CuoiKy/`). Tiến độ không đổi.
