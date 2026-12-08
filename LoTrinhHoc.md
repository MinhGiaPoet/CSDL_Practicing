# Lộ trình học lại CSDL từ đầu

Bắt đầu: 16/10/2026. Học chậm, hiểu chắc, không còn ôn chống cháy.

## Cách học

- Mỗi lần **một bài**, khoảng 20–30 phút. Mỗi bài chia vài mục ngắn, có ví dụ đời thường và **câu tự kiểm tra** ở cuối.
- Bám theo slide của cô Đỗ Thanh Hà, ghi rõ số slide. Phần Claude tự thêm ngoài slide được đánh dấu **(bổ sung)**.
- Mỗi mục tách rõ hai phần: **📄 Slide nói** (nội dung của cô, giữ đúng ý và số liệu, không gán ví dụ sai chỗ) và
  **💡 Giải thích thêm** (ví dụ, so sánh do Claude thêm). Xem trực tiếp ảnh slide trước khi giảng, vì nhiều slide chỉ có hình.
- Trả lời câu tự kiểm tra trước khi gõ **"tiếp"**. Chỗ nào chưa hiểu thì hỏi lại ngay, Claude giảng lại bằng cách khác
  (ví dụ nhỏ hơn, có hình), không nhắc lại y nguyên.
- Bảng ví dụ giữ nhỏ (3–4 hàng). Bảng to thì đi từng bước.
- Cuối mỗi giai đoạn có một bài luyện tập theo kiểu đề thật trong `DeThi/`. Đáp án hệ thống (đủ câu) của Test 1–3 ở
  `DeThi/DapAnChinhThuc/`, kèm tỉ lệ lớp làm đúng từng câu.

Ký hiệu trạng thái: ⬜ chưa học · 🟨 đang học · ✅ xong.

## Giai đoạn A. Chương 1: Khái niệm cơ bản (file 01, 02)

| # | Bài | Slide | |
|---|---|---|---|
| A1 | CSDL là gì, vì sao không lưu bằng tệp thường | 01: 3–18, 22–23 | ✅ |
| A2 | Hệ quản trị CSDL (DBMS): 5 chức năng, hệ CSDL gồm 4 thành phần | 01: 19–20 | ✅ |
| A3 | Các mô hình CSDL qua thời gian: tệp, phân cấp, mạng, quan hệ, hướng đối tượng, NoSQL | 01: 21–28 | 🟨 |
| A4 | Bên trong DBMS: lưu trữ và siêu dữ liệu, bộ quản lý lưu trữ, bộ xử lý truy vấn, giao dịch ACID | 01: 35–41 · 02: 3–8 | ⬜ |
| A5 | Dữ liệu và thông tin; dữ liệu lưu trữ và dữ liệu dẫn xuất | 01: 42–45 · 02: 9–13 | ⬜ |
| A6 | Con người và triển khai: DA, DBA, người dùng; ưu nhược của DBMS; On-Premise và Cloud | 02: 14–25 | ⬜ |
| A7 | Kiến trúc 3 mức, lược đồ và thể hiện, ánh xạ giữa các mức | 02: 26–36 | ⬜ |

## Giai đoạn B. Mô hình thực thể liên kết ER và EER (file 03, 04)

| # | Bài | Slide | |
|---|---|---|---|
| B1 | Mô hình dữ liệu: 3 thành phần, phân loại, quy trình thiết kế CSDL | 03: 3–9 | ⬜ |
| B2 | Bài toán "Công ty"; thực thể, tập thực thể, các loại thuộc tính | 03: 10–18 | ⬜ |
| B3 | Liên kết, bản số (min, max), 1:1 / 1:N / M:N, ràng buộc tham gia | 03: 19–30 | ⬜ |
| B4 | Thực thể yếu: thực thể định danh, khóa bộ phận | 03: 31–32 · 04: 25–28 | ⬜ |
| B5 | Tỉ lệ lực lượng ảnh hưởng tới khóa; đặt thuộc tính của liên kết ở đâu | 04: 5–19 | ⬜ |
| B6 | Tinh chỉnh lược đồ: thực thể hay thuộc tính, liên kết hay thực thể | 04: 20–24 | ⬜ |
| B7 | ER mở rộng: cụ thể hóa, tổng quát hóa, kế thừa, 3 loại ràng buộc | 04: 29–39 | ⬜ |
| B8 | Kết hợp, liên kết nhiều ngôi, ER và UML, toàn vẹn tham chiếu | 04: 40–61 | ⬜ |
| B9 | Tổng kết và luyện vẽ ER từ đề bài | 04: 62–66 · 03: 33 | ⬜ |

## Giai đoạn C. Mô hình quan hệ và ánh xạ ER → quan hệ (file 05)

| # | Bài | Slide | |
|---|---|---|---|
| C1 | Quan hệ: định nghĩa, thuật ngữ, đặc tính, khác bảng SQL, lược đồ và thể hiện | 05: 3–15 | ⬜ |
| C2 | Khóa; 3 ràng buộc toàn vẹn; xử lý khi vi phạm tham chiếu | 05: 16–18 | ⬜ |
| C3 | Ánh xạ bước 1–3: thực thể mạnh, thực thể yếu, liên kết nhị phân | 05: 19–33 | ⬜ |
| C4 | Ánh xạ bước 4–7: thực thể kết hợp, đệ quy, nhiều ngôi, lớp cha/lớp con | 05: 34–51 | ⬜ |
| C5 | Áp dụng cho bài Công ty + luyện đề kiểu Test 1 (EER) | 05: 52–58 · `DeThi/NganHang_Test1_EER.md` | ⬜ |

## Giai đoạn D. SQL, đại số quan hệ, ràng buộc (file 06, 07)

| # | Bài | Slide | |
|---|---|---|---|
| D1 | Phát hiện lỗi thiết kế (ví dụ ngân hàng); SQL tạo bảng, PRIMARY KEY, UNIQUE, NULL | 06: 3–21 | ⬜ |
| D2 | Vì sao cần RA; σ (chọn) và π (chiếu) | 06: 22–24, 29–31 | ⬜ |
| D3 | Khả hợp; ∪, ∩, − | 06: 25–28 | ⬜ |
| D4 | × (tích), ⋈ (kết tự nhiên), ⋈θ, ρ (đổi tên) | 06: 32–36 | ⬜ |
| D5 | Cây biểu thức, đối chiếu với SQL, đếm số bộ của kết quả | 06: 37–39 (+ bổ sung) | ⬜ |
| D6 | Phép chia ÷, các câu "tất cả", "chưa từng" | 07 (+ bổ sung) | ⬜ |
| D7 | Bài tập Product/PC/Laptop/Printer và bài tập file 07 | 06: 40–41 · 07 | ⬜ |
| D8 | Ràng buộc bằng RA ("tập vi phạm rỗng") + luyện đề kiểu Test 2 (RA) | 06: 42–52 · `DeThi/NganHang_Test2_RA.md` | ⬜ |

## Giai đoạn E. Phụ thuộc hàm (file 08)

| # | Bài | Slide | |
|---|---|---|---|
| E1 | Vì sao cần FD; định nghĩa; FD tầm thường | 08: 11–17 | ✅ |
| E2 | Hệ tiên đề Armstrong và quy tắc suy diễn | 08: 18–22 | ✅ |
| E3 | Khóa, siêu khóa, thuộc tính khóa | 08: 23–26 | ✅ |
| E4 | Bao đóng của tập thuộc tính | 08: 27–31 | ✅ |
| E5 | Thuật toán tìm mọi khóa (nhóm L/M/R/N) | 08: 32–37 | ✅ |
| E6 | Phủ tối thiểu, phép chiếu FD + bài tập slide 44 | 08: 38–45 | 🟨 |

## Giai đoạn F. Chuẩn hóa (file 09)

| # | Bài | Slide | |
|---|---|---|---|
| F1 | Bất thường; phân rã; kết nối không mất mát; bảo toàn phụ thuộc | 09: 4–12 | ✅ |
| F2 | 1NF và 2NF (ví dụ hóa đơn INVOICE) | 09: 13–24 | 🟨 |
| F3 | 3NF và BCNF; khi nào 3NF khác BCNF | 09: 25–34 | 🟨 |
| F4 | Thuật toán phân rã BCNF; ví dụ R(A,B,C,D,E); vì sao có lúc nên dừng ở 3NF | 10: 35–38 · `GhiChep` mục 1–2 | 🟨 |
| F5 | Thuật toán tổng hợp 3NF; ví dụ 3NF (1) và (2) | 10: 39–47 · `GhiChep` mục 3–6 | 🟨 |
| F6 | Bài tập 11 lược đồ (tìm khóa, xét BCNF/3NF, phân rã) | 10: 48 · `GhiChep` mục 7–9 | 🟨 |

F4–F6 học buổi 23/10/2026. PDF cô gửi 29/10 là `10_ChuanHoa_PhanRa_BCNF_3NF.pdf` (50 trang, không có các slide lời giải
bài 1, 3, 11 mà buổi học chiếu); lời giải đủ 11 bài ở `BuoiHoc/2026-10-23_PhanRa_BCNF_3NF/GhiChep.md`.

## Giai đoạn G. SQL truy vấn cơ bản (file 11)

Có bảng tra cứu sẵn: `BaiGiang/Chuong2_MoHinhDuLieu/11_SQL_TruyVanCoBan_BangTraCuu.md`. Bài luyện cho từng mục G1–G5, H, I
xem `BaiTap/SQL_DBLab/PhanLoai_SQL.md`.

| # | Bài | Slide | |
|---|---|---|---|
| G1 | Thứ tự xử lý mệnh đề; SELECT, bí danh, DISTINCT; WHERE và các toán tử | 11: 8–18 | ⬜ |
| G2 | Chuỗi, LIKE, ngày giờ | 11: 19–22 | ⬜ |
| G3 | NULL và logic ba giá trị; ORDER BY | 11: 23–28 | ⬜ |
| G4 | Tích Đề-các, inner/theta join, outer join | 11: 29–40 | ⬜ |
| G5 | Tên trùng, biến bộ; UNION/INTERSECT/EXCEPT; bài tập có lời giải | 11: 41–48 | ⬜ |

## Giai đoạn H. SQL truy vấn con, gom nhóm (file 12)

Luyện thêm: phần A, C, D của `BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md` (bài DB-Lab có lời giải đã chạy thử).

| # | Bài | Slide | |
|---|---|---|---|
| H1 | Truy vấn con là gì; truy vấn con trả về giá trị vô hướng | 12: 3–9 | ⬜ |
| H2 | Điều kiện trên quan hệ: EXISTS, IN, ALL, ANY; NOT IN gặp NULL; điều kiện trên bộ | 12: 10–14 | ⬜ |
| H3 | Truy vấn con tương quan; viết lại bằng phép kết | 12: 15–21 | ⬜ |
| H4 | Truy vấn con trong FROM; bài tập 1–3 | 12: 22–27 | ⬜ |
| H5 | Hàm tổng hợp; GROUP BY một và nhiều cột; NULL khi gom nhóm | 12: 28–36 | ⬜ |
| H6 | HAVING; thứ tự thực thi logic; hàm tổng hợp lồng nhau; bài tập 4–8 | 12: 37–47 | ⬜ |

## Giai đoạn I. SQL cập nhật, giao dịch, ràng buộc (file 13)

Luyện thêm: phần B (DML) và E (giao dịch) của `BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md`.

| # | Bài | Slide | |
|---|---|---|---|
| I1 | Ôn DDL/DML; INSERT (hai dạng, chèn từ truy vấn con), UPDATE, DELETE theo bảng khác | 13: 4–18 | ⬜ |
| I2 | DELETE, TRUNCATE và DROP; TRUNCATE có hoàn tác được không | 13: 19–23 | ⬜ |
| I3 | Giao dịch, ví dụ chuyển khoản; bốn tính chất ACID | 13: 24–36 | ⬜ |
| I4 | Mất cập nhật, đọc bẩn, đọc không lặp lại, hàng ảo; bốn mức cô lập và cách các HQT cài đặt | 13: 37–51 | ⬜ |
| I5 | COMMIT, ROLLBACK, TRY…CATCH, ghi nhật ký trước (WAL), savepoint | 13: 52–59 | ⬜ |
| I6 | NOT NULL và hai nghĩa của NULL; CHECK mức thuộc tính và mức bộ; khẳng định (assertion) | 13: 60–76 | ⬜ |
| I7 | Khóa ngoại: hai kiểu vi phạm, ba chính sách; khóa, siêu khóa, PRIMARY KEY/UNIQUE; xóa ràng buộc | 13: 77–88 | ⬜ |
| I8 | Toàn vẹn thực thể, tham chiếu, miền; tóm tắt | 13: 89–93 | ⬜ |

## Nhật ký

- 16/10/2026: lập lộ trình, bắt đầu A1.
- 16/10/2026: xong A1 (bạn bỏ qua câu tự kiểm tra). Tiếp theo: A2.
- 16/10/2026: xong A2 (giảng chi tiết ngay trong chat, không lưu bài giảng ra file). Tiếp theo: A3.
- 29/10/2026: thêm F4–F6 (phân rã BCNF, tổng hợp 3NF, bài tập slide 48) từ ảnh buổi 23/10. Tiến độ vẫn ở A3.
- 29/10/2026: bạn xin giảng lại file 08 từ đầu, mỗi lượt vài slide, giảng dễ hiểu, giải nghĩa từng ký hiệu. Đã giảng slide 1–3
  (mục tiêu bài, ràng buộc = "tập vi phạm phải rỗng"). Lượt sau: slide 4–10 (bài ôn RA) hoặc nhảy tới slide 11 (E1), tùy bạn chọn.
- 29/10/2026: bạn trả lời đúng 3 câu của slide 1–3; bỏ qua slide 4–10 (để dành tới giai đoạn D). Bắt đầu E1: giảng slide 11–13
  (dị thường, định nghĩa FD, hình minh họa). Lượt sau: slide 14–17.
- 29/10/2026: bạn hỏi lại định nghĩa FD (nhầm "duy nhất một giá trị Y" với "duy nhất một dòng"), đã giảng lại bằng cách gom nhóm
  và phân biệt FD với khóa. Giảng tiếp slide 14–17. Trả lời xong câu tự kiểm tra thì E1 xong, tiếp theo E2 (slide 18–22).
- 29/10/2026: xong E1 (trả lời đúng cả 3 câu; lưu ý khi kiểm tra FD "trên dữ liệu" phải gom nhóm theo vế trái, đừng chỉ suy
  theo thực tế). Tiếp theo: E2, hệ tiên đề Armstrong (slide 18–22).
- 29/10/2026: E2: đã giảng slide 18–19 (3 tiên đề, hợp/tách) và slide 19–22 (bắc cầu giả, tích lũy, tổ hợp, ba ví dụ).
  Bạn có đưa ảnh đề test 8 (FD) lên `DeThi/test8/` nhưng chọn vẫn học đủ theo lộ trình, không rút gọn. Trả lời xong câu tự
  kiểm tra thì E2 xong, tiếp theo E3.
- 29/10/2026: xong E2 (4/4 câu đúng ý; cần tập gọi tên quy tắc cho từng bước, nhất là phản xạ). Tiếp theo: E3 (slide 23–26).
- 29/10/2026: xong E3 (sai câu {title, starName}: tưởng là khóa vì bảng mẫu không có cặp trùng; câu thuộc tính khóa bạn nhờ
  Claude trả lời luôn). Đã bổ sung khái niệm thuộc tính khóa/không khóa. Bắt đầu E4: giảng slide 28–31.
- 29/10/2026: E4 bạn bỏ câu tự kiểm tra (đã quen tính bao đóng). E5 giảng gọn L/M/R/N và Claude giải mẫu 2 bài slide 36–37,
  bạn chưa tự làm bài tìm khóa nào (nên luyện ở bài 1 slide 44). Bắt đầu E6: phủ tối thiểu (slide 39, 42 + thuật toán 3 bước
  bổ sung). Còn lại: phép chiếu FD (slide 40–41), bài tập slide 44.
- 29/10/2026: E6 mới giảng phủ tối thiểu (giảng lại bằng hình "đường tắt", thêm tầm thường/không tầm thường, đối chiếu 5 câu
  test 8); bạn xin sang file 09 nên phép chiếu FD (slide 40–41) và bài tập slide 44 để lại, E6 vẫn 🟨. Bắt đầu F1: slide 1–8.
- 29/10/2026: xong F1 (giảng slide 9–12; bạn bỏ câu tự kiểm tra). Bạn xin giảng gộp 1NF/2NF/3NF/BCNF trong một lượt
  (slide 13–34, ví dụ INVOICE và R(A,B,C,D,E)). Trả lời câu tự kiểm tra thì F2, F3 xong; tiếp theo F4 (dùng GhiChep 23/10).
- 29/10/2026: bạn thấy phần giảng lý thuyết 1NF–BCNF vẫn khó, xin cách "thực dụng" để làm bài slide 48 file 10 (cô vừa gửi PDF,
  đã lưu vào repo). Chuyển sang dạy theo công thức 4 bước + bảng kiểm tra; làm mẫu bài 1, 3, 11; giao bạn tự làm bài 2 và 6.
- 30/10/2026: thêm file 11 (SQL truy vấn cơ bản) và bảng tra cứu cú pháp; thêm giai đoạn G.
- 05/12/2026: thêm file 12 (truy vấn con, gom nhóm), file 13 (cập nhật, giao dịch, ràng buộc), bài tập ERD, mẫu báo cáo
  thực hành, đáp án hệ thống Test 1–3 (`DeThi/DapAnChinhThuc/`); thêm giai đoạn H, I. Tiến độ không đổi.
- 08/12/2026: thêm đề cuộc thi CST-0684 (27/30 câu), 12 đề luyện SQL theo văn đề thi, và `PhanLoai_SQL.md` phân loại 71 bài
  SQL theo mục G/H/I và độ khó. Tiến độ không đổi.
