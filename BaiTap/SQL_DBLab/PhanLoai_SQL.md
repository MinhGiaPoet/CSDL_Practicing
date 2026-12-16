# Phân loại bài tập SQL theo phần và độ khó

Mục lục mọi bài viết SQL trong repo, gắn với phần trong lộ trình (`LoTrinhHoc.md`, giai đoạn G, H, I) và độ khó. Dùng file
này khi cần ra đề luyện: chọn bài theo phần đang ôn, trộn độ khó, rồi viết đề mới theo văn của `DeLuyen_VanDeThi.md`.

**Nguồn**

| Mã | File | Số bài | Lời giải |
|---|---|---|---|
| A, B, C, D, F | `NganHang_SQL_DBLab.md` (chép từ chat Gemini) | 39 + 5 | Có, phần lớn đã chạy thử (`ChayThu/01`–`04`) |
| TH | `DeBai_ThucHanhSQL_CST0684.md`: đề cuộc thi "Thực hành SQL - ATTT TN" (CST-0684, 30/10/2026) | 27 có đề / 30 | Chỉ có đề; 13 câu trùng bài đã có lời giải trong ngân hàng (cột "Trùng") |
| L | `DeLuyen_VanDeThi.md`: 12 đề tự soạn theo văn đề thi | 12 | Đề không kèm lời giải; lời giải đã chạy khớp cả 12 ở `ChayThu/05_DeLuyen_VanDeThi.sql` |

**Theo cuộc thi trên DB-Lab**

| Cuộc thi | Bài trong repo | Ghi chú |
|---|---|---|
| ⭐ ATTT - Final test (CST-0778, 4–6/12/2026, 22 câu) | A1–A9, B1–B5, D1, D2, D3, D4, D6, D7, D9, D10 | Bài cuối cô cho luyện, **sát đề cuối kỳ nhất**, ưu tiên ôn. 13 SELECT + 9 UPDATE/DELETE; ★ 1, ★★ 13, ★★★ 8 |
| ATTT - Update commands (CST-0761, 27/11/2026, 35 câu) | C1–C10 | Mới có trang 1 (câu 1–10) |
| Group 03 - Select (CST-0717, 6–8/11/2026, 45 câu) | chưa có đề | A10–A12 có thể thuộc bài này, chưa rõ |
| Thực hành SQL - ATTT TN (CST-0684, 30/10/2026, 30 câu) | TH1–TH30 | A1–A9, D1 cũng xuất hiện ở câu 1–10 của bài này (DB-Lab dùng lại bài) |

Bài thuộc Final test được đánh dấu ⭐ ở cột "Bài" trong bảng A–F bên dưới.

**Độ khó**

- ★ Dễ: một bảng hoặc một phép nối, WHERE/ORDER BY, không bẫy.
- ★★ Trung bình: nối 2–4 bảng + GROUP BY/HAVING, LEFT JOIN để giữ dòng 0, CASE, truy vấn con đơn giản, UPDATE/DELETE theo bảng khác.
- ★★★ Khó: nhiều bước hoặc có bẫy: chia ("mua tất cả"), lấy top 1 có xét hòa, `NOT IN` gặp NULL, đủ mọi cặp (CROSS JOIN), khoảng
  ngày, xóa bản trùng, đề mơ hồ phải đoán cách chấm.

Độ khó do Claude đánh giá theo số bước và số bẫy, không phải số liệu chấm của lớp (DB-Lab không xuất tỉ lệ đúng cho bài thực hành).

**Phần trong lộ trình** (slide file 11–13)

| Phần | Nội dung |
|---|---|
| G1 | SELECT, WHERE, toán tử, DISTINCT |
| G2 | Chuỗi, LIKE, ngày giờ (`YEAR`, `BETWEEN`, so sánh ngày) |
| G3 | NULL (`IS NULL`, logic ba giá trị), ORDER BY |
| G4 | JOIN, outer join (LEFT JOIN giữ dòng không khớp), CROSS JOIN |
| G5 | Biến bộ, tự nối (self-join), UNION |
| H1–H4 | Truy vấn con: vô hướng, `IN`/`EXISTS`/`NOT IN`, tương quan, trong FROM |
| H5 | Hàm tổng hợp, GROUP BY, NULL khi gom nhóm |
| H6 | HAVING (kể cả điều kiện đếm/tổng có điều kiện, phép chia) |
| I1 | INSERT (cả `INSERT ... SELECT`), UPDATE, DELETE theo bảng khác |
| I7 | Khóa ngoại và chính sách khi sửa/xóa |
| (ngoài slide) | `LIMIT`/`TOP`, `CASE WHEN` xoay cột, `ROUND`, `IFNULL`, hàm cắt chuỗi: slide không dạy riêng nhưng đề hay dùng |

---

## Bảng tổng hợp theo phần

Một bài có thể thuộc nhiều phần; ở đây xếp theo **phần chính** (kỹ năng quyết định đúng sai).

| Phần chính | ★ | ★★ | ★★★ |
|---|---|---|---|
| G1–G3 (một bảng, NULL, chuỗi, ngày) | TH11, TH15, TH21, TH24, TH25, TH29, L1, L2, A1 | F3 | |
| G4 (JOIN, LEFT JOIN) | A10, A14, F1 | TH14, TH30, A7, A12, L3, L6, D1, F2 | TH20, L9, A13, L10 |
| G5 (tự nối, UNION) | | TH13, TH26, A4, A5, L7 | TH22, A2, L12 |
| H1–H4 (truy vấn con) | | D3 | D10 |
| H5–H6 (gom nhóm, HAVING) | | A3, A6, A8, A9, A11, F4, L4, L5, L11 | TH17, TH18, L8, D7, F5 |
| I1 (INSERT/UPDATE/DELETE) | D5, C8 | B1, B2, C2, C3, C4, C5, C6, C7, C9, C10, D4, D8, D9 | B3, B4, B5, C1, D2, D6, TH23 |

Các câu TH trùng bài ngân hàng không lặp lại ở bảng này (xem cột "Trùng" bên dưới).

---

## TH. Thực hành SQL - ATTT TN (CST-0684)

Cơ cấu đề thật: 30 câu, khoảng 2/3 là SELECT kiểu LeetCode (nhiều câu tiếng Anh), còn lại là bộ Class–Instructor–Teaches (dễ),
bộ Customer–SaleOrder và một câu "Đề 1 - câu 7". Chỉ 1 câu DELETE (TH23), không có UPDATE.

| Câu | Nội dung | Phần | Kỹ thuật chính | Độ khó | Trùng |
|---|---|---|---|---|---|
| 1 | Not boring movie | G1, G3 | lọc id lẻ, `<> 'boring'`, ORDER BY giảm | ★ | A1 |
| 2 | Movie rating | G5, H6 | hai truy vấn top 1 có xét hòa, nối bằng UNION ALL | ★★★ | A2 |
| 3 | Doanh số danh mục, mỗi mùa một cột | H5 | `SUM(CASE WHEN ...)` xoay cột | ★★ | A3 |
| 4 | Tác phẩm trưng bày cùng 'Sunflowers' | G5, H2 | tự nối Exhibitions hoặc `IN` | ★★ | A4 |
| 5 | Doanh thu di động + băng thông rộng tháng 3/2025 | G5, G2 | UNION ALL rồi SUM, lọc tháng | ★★ | A5 |
| 6 | Tỷ lệ nữ/nam từng công ty | H5 | nối 3 bảng, `SUM(CASE)` / `COUNT` × 100 | ★★ | A6 |
| 7 | 3 nhà cung cấp điện gió Midwest, Q2/2021 | G4, H5 | nối 4 bảng, lọc ngày, GROUP BY, LIMIT 3 | ★★ | A7 |
| 8 | Khách tổng chi ≥ 1000 và có đơn 2024 ≥ 500 | H6 | HAVING kèm điều kiện đếm có điều kiện | ★★ | A8 |
| 9 | Khách chi 2024 ≥ 1000, không có đơn hủy 2024 | H6 | HAVING `SUM(Status='CANCELLED') = 0` | ★★ | A9 |
| 10 | Đề 1 - câu 7: vật tư và tổng tiền bán 02–04/2024 | G4, H4 | LEFT JOIN truy vấn con trong FROM, `IFNULL(...,0)` | ★★ | D1 |
| 11 | Big Countries | G1 | `OR` | ★ | |
| 12 | Replace Employee ID with unique identifier | G4 | LEFT JOIN | ★ | A14 |
| 13 | Average time of process per machine | G5, H5 | tự nối start/end hoặc `SUM(CASE)`, `ROUND(...,3)` | ★★ | |
| 14 | 2 khóa học theo tên giảng viên tăng dần | G4 | nối 3 bảng, ORDER BY, LIMIT 2 | ★★ | |
| 15 | Cắt tên khóa học còn 12 ký tự | G2 | `LEFT(title, 12)` / `SUBSTRING` | ★ | |
| 16 | Giảng viên bắt đầu dạy từ 1/1 của 20 năm trước | G2 | so ngày dạng chuỗi CHAR(10), mốc thời gian mơ hồ | ★★ | F3 |
| 17 | Confirmation Rate | H5 | LEFT JOIN, `AVG(action='confirmed')`, ROUND, người không có yêu cầu = 0 | ★★★ | |
| 18 | Customer who bought all products | H6 | phép chia: `COUNT(DISTINCT) = (SELECT COUNT(*) ...)` | ★★★ | |
| 19 | Average Selling Price | G4, H5 | nối theo khoảng ngày, LEFT JOIN, ROUND, chưa bán = 0 | ★★★ | A13 |
| 20 | Students and examinations | G4, H5 | CROSS JOIN đủ mọi cặp + LEFT JOIN + COUNT | ★★★ | |
| 21 | Làm quen với LearnSQL | G1 | `SELECT *` | ★ | |
| 22 | Consecutive numbers (chỉ có tiêu đề) | G5 | tự nối 3 lần theo id liên tiếp | ★★★ | |
| 23 | Delete duplicate emails (chỉ có tiêu đề) | I1 | DELETE tự nối, giữ id nhỏ nhất | ★★★ | |
| 24 | Find customer referee | G3 | bẫy NULL: `referee_id <> 2 OR referee_id IS NULL` | ★ | |
| 25 | Recyclable and low fat products | G1 | `AND` | ★ | |
| 26 | Rising temperature | G5, G2 | tự nối ngày hôm trước (`DATEADD`/`INTERVAL 1 DAY`) | ★★ | |
| 27 | 2 khóa học theo họ giảng viên giảm dần | G4 | như câu 14, ORDER BY lname DESC | ★★ | F2 |
| 28 | Các lớp đang được mở | G4 | nối Class–Teaches, chỉ cột title | ★ | F1 |
| 29 | firstname của 'zahorjan' | G1 | WHERE đơn | ★ | |
| 30 | Khóa CSE cấp 400 đang mở | G4, G2 | nối, `number BETWEEN 400 AND 499` | ★★ | |

Phân bố: ★ 9 câu, ★★ 14 câu, ★★★ 7 câu.

## L. Đề luyện theo văn đề thi (12 câu)

Mỗi câu là "bản sao đổi ngữ cảnh" của một dạng trong đề thật.

| Câu | Nội dung | Phần | Kỹ thuật chính | Độ khó | Cùng dạng với |
|---|---|---|---|---|---|
| L1 | Thú cưng quá hạn tiêm | G3 | `< ngày OR IS NULL` | ★ | TH24 |
| L2 | Nhân viên vào làm từ 2015 | G2 | so ngày dạng chuỗi, biên `>=` | ★ | TH16 |
| L3 | 3 tuyến xe đông khách nhất, Q3/2025 | G4, H5 | nối, lọc ngày, LIMIT | ★★ | A7 |
| L4 | Sách mượn theo buổi, mỗi buổi một cột | H5 | `SUM(CASE)` xoay cột | ★★ | A3 |
| L5 | Hội viên chăm tập, không bị nhắc nhở | H6 | HAVING tổng có điều kiện | ★★ | A9 |
| L6 | Đề 2 - câu 4: món ăn và tổng tiền 05–06/2025 | G4, H4 | LEFT JOIN giữ món không bán, lọc ngày trong điều kiện nối | ★★ | D1 |
| L7 | Ngày bán vé kém hôm trước | G5 | tự nối ngày liền trước, ngày bị thiếu | ★★ | TH26 |
| L8 | Vận động viên đăng ký đủ mọi nội dung | H6 | phép chia, `COUNT(DISTINCT)` vì có dòng trùng | ★★★ | TH18 |
| L9 | Điểm danh câu lạc bộ | G4, H5 | CROSS JOIN + LEFT JOIN + COUNT | ★★★ | TH20 |
| L10 | Giá phòng trung bình | G4, H5 | nối theo khoảng ngày, chưa đặt = 0 | ★★★ | A13 |
| L11 | Tỷ lệ giao đúng hẹn | H5 | LEFT JOIN, tỷ lệ phần trăm, 0 khi chưa giao | ★★ | A6, TH17 |
| L12 | Ngôi sao quán cà phê | G5, H6 | hai top 1 có xét hòa + UNION ALL | ★★★ | A2 |

## A–F. Ngân hàng chép từ chat Gemini

| Bài | Nội dung (rút gọn) | Phần | Kỹ thuật chính | Độ khó |
|---|---|---|---|---|
| A1 ⭐ | Not boring movie | G1 | lọc, ORDER BY | ★ |
| A2 ⭐ | Movie rating | G5, H6 | hai top 1 xét hòa + UNION ALL | ★★★ |
| A3 ⭐ | Doanh số mỗi mùa một cột | H5 | `SUM(CASE)` | ★★ |
| A4 ⭐ | Trưng bày cùng 'Sunflowers' | G5 | tự nối | ★★ |
| A5 ⭐ | Doanh thu hai loại thuê bao | G5 | UNION ALL + SUM | ★★ |
| A6 ⭐ | Tỷ lệ nữ/nam | H5 | `SUM(CASE)` / COUNT | ★★ |
| A7 ⭐ | Top nhà cung cấp điện gió | G4, H5 | nối 4 bảng, LIMIT | ★★ |
| A8 ⭐ | Chi ≥ 1000 và có đơn 2024 ≥ 500 | H6 | HAVING có điều kiện | ★★ |
| A9 ⭐ | Chi 2024 ≥ 1000, không đơn hủy | H6 | HAVING có điều kiện | ★★ |
| A10 | Product Sales Analysis I | G4 | JOIN | ★ |
| A11 | Quản lý có ≥ 5 nhân viên | H5, H6 | GROUP BY managerId HAVING, rồi nối/IN | ★★ |
| A12 | Giống indica ở Massachusetts, Q4/2022 | G4, H5 | nối, lọc ngày, GROUP BY | ★★ |
| A13 | Average Selling Price | G4, H5 | nối khoảng ngày, LEFT JOIN, ROUND | ★★★ |
| A14 | Replace Employee ID | G4 | LEFT JOIN | ★ |
| B1 ⭐ | Tăng 10% lương theo doanh số | I1, H6 | UPDATE ... WHERE IN (GROUP BY HAVING) | ★★ |
| B2 ⭐ | Payment = 'PAID' khi tổng ≥ 500 | I1, H6 | UPDATE theo tổng của bảng khác | ★★ |
| B3 ⭐ | Xóa khách lưu trữ ít mua | I1, H2 | DELETE, bẫy khách chưa có đơn (tổng = 0) | ★★★ |
| B4 ⭐ | Xóa log WELCOME_BONUS trùng | I1, G5 | xóa bản trùng, giữ một bản | ★★★ |
| B5 ⭐ | Tier = 'TOP_CITY' theo thành phố | I1, H3 | UPDATE theo max của nhóm, xét hòa | ★★★ |
| C1 | Tăng vé loại sự kiện phổ biến nhất (đề lỗi) | I1, H1 | UPDATE theo kết quả gom nhóm | ★★★ |
| C2 | Xóa lô hàng Rio de Janeiro → Brazil | I1 | DELETE theo bảng khác | ★★ |
| C3 | Thêm 'CBD Tincture' (thiếu dữ kiện) | I1 | INSERT ... SELECT | ★★ |
| C4 | Đổi địa chỉ chủ hợp đồng 'Home' | I1 | UPDATE JOIN | ★★ |
| C5 | Đếm loài mỗi lưu vực, thêm vào bảng | I1, H5 | INSERT ... SELECT GROUP BY | ★★ |
| C6 | Đổi focus chiến lược Bắc Mỹ | I1 | UPDATE JOIN | ★★ |
| C7 | Đổi gene_sequence theo pressure | I1, H2 | UPDATE ... WHERE IN | ★★ |
| C8 | diversity_metrics (đề không cho giá trị) | I1 | UPDATE đơn | ★ |
| C9 | Xóa tàu không có sự cố, trừ 'Island Breeze' | I1, H2 | DELETE ... NOT IN/NOT EXISTS | ★★ |
| C10 | Nhà cung cấp có sản phẩm từ nước nguy cơ cao | I1 | UPDATE theo bảng khác, đề mơ hồ | ★★ |
| D1 ⭐ | Đề 1 câu 7: vật tư bán 02–04/2024 | G4, H4 | LEFT JOIN truy vấn con FROM | ★★ |
| D2 ⭐ | Đề 1 câu 8: thêm "O" vào mã khách | I1, I7, H2 | UPDATE khóa chính, `NOT IN` + NULL, lỗi khóa ngoại 1451 | ★★★ |
| D3 ⭐ | Đề 2 câu 7: có HĐ tháng 6, không có tháng 8 | H2 | `NOT IN` | ★★ |
| D4 ⭐ | Đề 2 câu 8: SLTON = 0 cho vật tư không bán từ 2022 | I1, H2 | UPDATE ... NOT IN | ★★ |
| D5 | Đề 3 câu 6: viết hoa sách đã được mượn | I1, H2 | UPDATE ... IN | ★ |
| D6 ⭐ | Đề 3 câu 7: thêm "O" vào tên tác giả (hai cách hiểu) | I1, H2 | UPDATE ... NOT IN, đề mơ hồ | ★★★ |
| D7 ⭐ | Đề 3 câu 8: sách **chỉ** được mượn 02–04/2024 | H6 | HAVING `SUM(điều kiện) = COUNT(*)` | ★★★ |
| D8 | Đề 4 câu 6: ngày trả cho sách quá hạn | I1 | UPDATE JOIN | ★★ |
| D9 ⭐ | Đề 4 câu 7: thêm "X" vào thành viên chưa mượn | I1, H2 | UPDATE ... NOT EXISTS | ★★ |
| D10 ⭐ | Đề 4 câu 8: thể loại chưa được mượn 02–04/2024 | H2 | `NOT IN` + chặn NULL | ★★★ |
| F1 | Lớp có giảng viên dạy | G4 | JOIN, chỉ cột cần | ★ |
| F2 | 2 lớp của giảng viên có họ lớn nhất | G4 | JOIN, ORDER BY, LIMIT | ★★ |
| F3 | Giảng viên dạy trong 20 năm gần đây | G2 | hàm ngày, mốc mơ hồ | ★★ |
| F4 | QLDA: nhân viên tham gia > 2 đề án ở TP.HCM | H6 | nối 3 bảng, HAVING COUNT(DISTINCT) | ★★ |
| F5 | QLDA: phòng lương TB > 30000, đếm đề án | H6 | nối làm nhân dòng, COUNT(DISTINCT) | ★★★ |

---

## Khi ra đề luyện SQL

1. Hỏi (hoặc đọc `LoTrinhHoc.md`) xem đang ôn phần nào; lấy bài từ bảng tổng hợp ở trên.
2. **Ưu tiên dạng của Final test (⭐)** vì sát đề cuối kỳ nhất. Trộn độ khó gần Final test: khoảng 1/2 ★★, 1/3 ★★★, ít ★;
   khoảng 60% SELECT, 40% UPDATE/DELETE. Đề cuối kỳ dạng "Đề N - câu 6/7/8" thường 1 SELECT + 2 lệnh
   UPDATE/DELETE trên một lược đồ 4–7 bảng (xem mục D của ngân hàng).
3. Viết đề **mới** (đổi ngữ cảnh, đổi tên bảng/cột, đổi dữ liệu) theo văn của `DeLuyen_VanDeThi.md`: câu dẫn, mô tả từng cột,
   yêu cầu, ví dụ bảng dữ liệu, kết quả mong muốn, giải thích các trường hợp biên. Thỉnh thoảng cho tiêu đề lệch nhẹ với yêu cầu như đề thật.
4. Kèm script tạo dữ liệu, và tự chạy lời giải trên MariaDB để chắc "kết quả mong muốn" đúng trước khi đưa cho người học.
5. Áp dụng bảng "Kinh nghiệm nộp bài" ở đầu `NganHang_SQL_DBLab.md` khi viết đáp án (đúng tên cột, không thêm ORDER BY thừa, một câu lệnh).
6. Ghi rõ trình SQL của từng câu như DB-Lab ("CSDL mặc định: MySQL" hoặc "SQL Server"). DB-Lab có cả hai trình, nên nên có
   vài câu SQL Server để luyện cú pháp riêng (`TOP`, `UPDATE ... FROM ... JOIN`, `ISNULL`). Lời giải chạy thử bằng MariaDB là
   bản MySQL; câu SQL Server thì kèm bản T-SQL, ghi là chưa chạy thử.
