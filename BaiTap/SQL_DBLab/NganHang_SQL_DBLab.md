# Ngân hàng bài tập SQL trên DB-Lab

Chép từ Phần 1 của `TaiLieuGoc/TongHop_Gemini_DeepSeek_2026-12-05.md`: 12 cuộc chat Gemini lúc làm bài trên DB-Lab
(db.ptit.edu.vn). Có **39 bài** (riêng A14 chat không chép đề, đề lấy theo LeetCode) và vài bài chỉ còn lời giải (mục F).

Claude kiểm tra lại từng lời giải: đọc lại đề, sửa chỗ Gemini sai, rồi chạy trên MariaDB 10.11 (cú pháp như MySQL).
Đề có ví dụ thì chạy bằng ví dụ. Đề không có dữ liệu vào thì tự tạo dữ liệu sao cho ra đúng output mẫu, có thêm vài
trường hợp biên. Script chạy thử nằm trong `ChayThu/`; mỗi file tự tạo database riêng (`t1`–`t4`), chạy bằng
`mysql -uroot < ChayThu/01_Select.sql`. File `03_De1_De2_BanHang.sql` cố ý kết thúc bằng lỗi khóa ngoại 1451 để minh họa bẫy ở bài D2.

Mỗi bài ghi:

- **Nguồn**: chat và lượt trong file gốc.
- **Nộp**: kết quả DB-Lab được nhắc trong chat. "không ghi" nghĩa là chat không cho biết kết quả.
- **Chạy thử**: "khớp ví dụ" (dùng ví dụ của đề), "dữ liệu tự tạo", hoặc "–" (chưa chạy).

**Theo cuộc thi:** 22 bài của chat 1 (A1–A9, B1–B5, D1, D2, D3, D4, D6, D7, D9, D10) là bài **ATTT - Final test** (CST-0778, 4–6/12/2026), bài cuối cô cho luyện,
nên sát đề cuối kỳ nhất; bạn xác nhận ngày 08/12/2026 (file gốc không ghi tên cuộc thi). Mục C là **ATTT - Update commands**
(CST-0761, 27/11/2026). Đề gốc của A1–A9, A13, A14, D1 có trong `DeBai_ThucHanhSQL_CST0684.md` (cuộc thi 30/10/2026). Phần và độ khó của từng bài:
`PhanLoai_SQL.md`.

Gemini hay đoán bừa lý do bị WA, ví dụ đổ cho bẫy NULL ở một cột NOT NULL. File này chỉ giữ những nhận xét có bằng chứng.

## Kinh nghiệm nộp bài (rút từ lịch sử nộp)

| # | Kinh nghiệm | Bằng chứng |
|---|---|---|
| 1 | Mỗi lần nộp chỉ một câu lệnh. Bài UPDATE/DELETE/INSERT chỉ nộp đúng lệnh đó, không kèm `SELECT`; hệ thống tự đọc lại bảng để chấm. | TicketSales và Đề 3 câu 6: nộp UPDATE kèm SELECT bị CE. Bài B1 nộp mỗi UPDATE được AC 4/4. |
| 2 | Tên cột kết quả phải giống output mẫu, kể cả chữ hoa chữ thường. | Đề 4 câu 8: `SELECT GenreID, GenreName` bị WA 0/4. Đổi thành `AS genreid`, `AS genrename` thì AC. |
| 3 | Đề không bảo sắp xếp thì đừng thêm `ORDER BY`. Trình chấm có vẻ so cả thứ tự dòng. | A8 bị WA 1/3 và A9 bị WA 2/3 khi thêm `ORDER BY CustID`; A9 bỏ ORDER BY thì AC 3/3. A14 bị WA 1/3 khi có ORDER BY. |
| 4 | Mỗi câu có "CSDL mặc định" (MySQL hoặc SQL Server), đổi được ở menu "Trình SQL"; chọn đúng trình trước khi nộp. `UPDATE ... JOIN`, `DELETE alias FROM ... JOIN`, `LIMIT`, `IFNULL` chỉ chạy trên MySQL. SQL Server viết `UPDATE alias SET ... FROM ... JOIN`, `TOP`, `ISNULL`. Trên SQL Server, cột kiểu `TEXT` không so sánh bằng `=` và không `GROUP BY` được. | Đề CST-0684 ghi trình mặc định từng câu (19 MySQL, 8 SQL Server). Bài A3 nộp trên SQL Server bị WA, chat Gemini bảo đổi sang trình MySQL (chưa rõ kết quả). Phần cú pháp là kiến thức chung về hai hệ quản trị, chưa có lần nộp nào chứng minh; Gemini nhắc chuyện cột TEXT ở bài A12. |
| 5 | Bảng ban đầu có thể rỗng. Đề ghi "thêm dữ liệu vào bảng" thì phải `INSERT`, không phải `UPDATE`. | ocean_basin: UPDATE bị báo "access deny", `INSERT ... SELECT` thì AC 4/4. |
| 6 | Khách không có đơn nào sẽ bị bỏ sót nếu lọc bằng `IN (SELECT ... GROUP BY ... HAVING SUM(...) < x)`: họ không thuộc nhóm nào nên không bao giờ vào danh sách. Dùng `LEFT JOIN` + `COALESCE(..., 0)`, hoặc `NOT IN` phần bù. | Bài B3, đã chạy thử. |
| 7 | `NOT IN` gặp NULL trong truy vấn con thì không trả về dòng nào. Lỗi này chỉ xảy ra khi cột trong truy vấn con có thể NULL; muốn chắc thì thêm `WHERE cột IS NOT NULL` hoặc dùng `NOT EXISTS`. | Gemini đổ WA của Đề 4 câu 7 cho NULL, nhưng `LOAN.MemberID` là NOT NULL nên không phải. |
| 8 | Có bài lỗi đề: nhiều người cùng bị WA. Đừng mất thời gian. | TicketSales (C1). |

---

## A. Truy vấn SELECT

### A1. Not boring movie (LeetCode 620)

Nguồn: chat 1 lượt 1–2; chat 12 · Nộp: không ghi · Chạy thử: khớp ví dụ

`Cinema(id INT PK, movie VARCHAR, description VARCHAR, rating FLOAT)`, rating có 2 chữ số thập phân, trong [0, 10].
Liệt kê các phim có `id` lẻ và `description` khác `"boring"`, sắp theo `rating` giảm dần.

Ví dụ: (1, War, great 3D, 8.9), (2, Science, fiction, 8.5), (3, irish, boring, 6.2), (4, Ice song, Fantacy, 8.6),
(5, House card, Interesting, 9.1) → ra hai dòng `5 House card Interesting 9.1` và `1 War great 3D 8.9`.

```sql
SELECT * FROM Cinema
WHERE id % 2 = 1 AND description <> 'boring'
ORDER BY rating DESC;
```

### A2. Movie rating (LeetCode 1341)

Nguồn: chat 1 lượt 3–4 · Nộp: không ghi · Chạy thử: khớp ví dụ

`Movies(movie_id PK, title)`, `Users(user_id PK, name UNIQUE)`, `MovieRating(movie_id, user_id, rating, created_at)`,
khóa chính (movie_id, user_id). Trả về một cột `results` gồm hai dòng:

1. Tên người đánh giá nhiều phim nhất. Nếu hòa, lấy tên nhỏ nhất theo thứ tự từ điển.
2. Tên phim có điểm trung bình cao nhất trong tháng 2/2020. Nếu hòa, lấy tên nhỏ nhất.

Ví dụ của đề cho ra `Daniel` và `Frozen 2`.

```sql
(SELECT u.name AS results
 FROM Users u JOIN MovieRating r ON u.user_id = r.user_id
 GROUP BY u.user_id, u.name
 ORDER BY COUNT(*) DESC, u.name
 LIMIT 1)
UNION ALL
(SELECT m.title
 FROM Movies m JOIN MovieRating r ON m.movie_id = r.movie_id
 WHERE r.created_at >= '2020-02-01' AND r.created_at < '2020-03-01'
 GROUP BY m.movie_id, m.title
 ORDER BY AVG(r.rating) DESC, m.title
 LIMIT 1);
```

Phải dùng `UNION ALL`: nếu tên người trùng tên phim thì `UNION` gộp mất một dòng. Mỗi nhánh có `ORDER BY ... LIMIT`
nên phải đặt trong ngoặc. Gemini viết `created_at LIKE '2020-02%'`; MySQL chấp nhận vì tự đổi ngày thành chuỗi, nhưng
lọc theo khoảng ngày thì rõ nghĩa hơn và chạy được trên mọi hệ quản trị.

### A3. Trends: doanh số từng danh mục, mỗi mùa một cột

Nguồn: chat 1 lượt 5; chat 3 lượt 6 · Nộp: WA 0/4 (bản SQL Server có `ORDER BY MIN(id)`) · Chạy thử: khớp ví dụ

`Trends(id INT, category VARCHAR(20), season VARCHAR(20), sales INT)`. Tính tổng doanh số của từng danh mục, mỗi mùa một
cột. Output: `category, spring_sales, summer_sales, fall_sales, winter_sales`.

Ví dụ: Tops (Spring 5000, Summer 6000, Winter 3000), Bottoms (Summer 4000, Fall 3500), Shoes (Spring 2500, Winter 2000)
→ Tops 5000/6000/0/3000, Bottoms 0/4000/3500/0, Shoes 2500/0/0/2000.

```sql
SELECT category,
       SUM(CASE WHEN season = 'Spring' THEN sales ELSE 0 END) AS spring_sales,
       SUM(CASE WHEN season = 'Summer' THEN sales ELSE 0 END) AS summer_sales,
       SUM(CASE WHEN season = 'Fall'   THEN sales ELSE 0 END) AS fall_sales,
       SUM(CASE WHEN season = 'Winter' THEN sales ELSE 0 END) AS winter_sales
FROM Trends
GROUP BY category;
```

Kỹ thuật xoay dòng thành cột: `GROUP BY` + `SUM(CASE ...)`. Output mẫu xếp Tops, Bottoms, Shoes (thứ tự xuất hiện).
Bản thêm `ORDER BY MIN(id)` để ra đúng thứ tự đó lại sai cả 4 test, nên đáp án của hệ thống nhiều khả năng xếp theo tên
(MariaDB chạy câu trên ra Bottoms, Shoes, Tops). Nên nộp trên MySQL, không ORDER BY; nếu vẫn sai thì thử `ORDER BY category`.

### A4. Các tác phẩm được trưng bày cùng 'Sunflowers'

Nguồn: chat 1 lượt 6; chat 3 lượt 3 · Nộp: WA 3/4 (bản có `ORDER BY a.Title`) · Chạy thử: dữ liệu tự tạo

`Artworks(ArtworkID INT, Title VARCHAR(50), CreationYear INT, ArtistID INT)`, `Exhibitions(ExhibitionID INT, ArtworkID INT)`.
Liệt kê các tác phẩm được trưng bày cùng (cùng triển lãm) với tác phẩm tên 'Sunflowers'. Output mẫu: một cột `Title`
gồm `Starry Night`, `Wheat Field with Cypresses`.

```sql
SELECT DISTINCT a.Title
FROM Artworks a JOIN Exhibitions e ON a.ArtworkID = e.ArtworkID
WHERE e.ExhibitionID IN (SELECT e2.ExhibitionID
                         FROM Exhibitions e2 JOIN Artworks a2 ON e2.ArtworkID = a2.ArtworkID
                         WHERE a2.Title = 'Sunflowers')
  AND a.Title <> 'Sunflowers';
```

Bỏ `ORDER BY` (kinh nghiệm 3). `DISTINCT` cần vì một tác phẩm có thể cùng 'Sunflowers' ở nhiều triển lãm.

### A5. Tổng doanh thu thuê bao di động và băng thông rộng tháng 3/2025

Nguồn: chat 1 lượt 9 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo

`mobile_subscribers(id, name, subscription_fee FLOAT, date)` và `broadband_subscribers` cùng cấu trúc. Tính tổng
doanh thu của cả hai loại thuê bao trong tháng 3/2025 (tiêu đề ghi "tháng trước"). Output một cột `num_revenue`
(ví dụ 1275).

```sql
SELECT SUM(subscription_fee) AS num_revenue
FROM (SELECT subscription_fee FROM mobile_subscribers
      WHERE date >= '2025-03-01' AND date < '2025-04-01'
      UNION ALL
      SELECT subscription_fee FROM broadband_subscribers
      WHERE date >= '2025-03-01' AND date < '2025-04-01') t;
```

Dùng `UNION ALL`, không dùng `UNION`: hai thuê bao cùng mức phí sẽ bị `UNION` gộp làm một.

### A6. Tỷ lệ nhân viên nữ và nam của từng công ty

Nguồn: chat 1 lượt 10–11; chat 3 lượt 9 · Nộp: WA 0/4, chưa có bản AC · Chạy thử: dữ liệu tự tạo

`companies(company_id, company_name)`, `departments(dept_id, dept_name, company_id)`,
`employees(employee_id, employee_name, dept_id, gender)`, với gender là 'Male' hoặc 'Female'. Tính tỷ lệ phần trăm
(số thực 0–100) nhân viên nữ và nam của từng công ty. Output: `company_name, female_percentage, male_percentage`.

```sql
SELECT c.company_name,
       SUM(e.gender = 'Female') * 100.0 / COUNT(*) AS female_percentage,
       SUM(e.gender = 'Male')   * 100.0 / COUNT(*) AS male_percentage
FROM companies c
JOIN departments d ON c.company_id = d.company_id
JOIN employees e   ON d.dept_id = e.dept_id
GROUP BY c.company_id, c.company_name;
```

Trong MySQL, biểu thức so sánh `e.gender = 'Female'` cho 1 hoặc 0, nên `SUM(...)` là số người thỏa điều kiện. Bản của
Gemini, `AVG(gender = 'Female') * 100`, ra cùng kết quả khi gender không NULL; nếu có NULL thì AVG bỏ qua những dòng đó
nên mẫu số khác. Chưa rõ vì sao WA. Có thể thử `ROUND(..., 2)`, hoặc dùng `LEFT JOIN` nếu đáp án giữ cả công ty không có
nhân viên.

### A7. 3 nhà cung cấp điện gió hàng đầu vùng Midwest, 01/04–30/06/2021

Nguồn: chat 1 lượt 12 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo

`region(id, name)`, `provider(id, name, region_id)`, `renewable_source(id, name, provider_id)` với name 'Wind', 'Solar'...,
`power_generation(id, date, source_id, power_generated)`. Tìm 3 nhà cung cấp điện gió có tổng sản lượng cao nhất ở vùng
Midwest từ 01/04 đến 30/06/2021, sắp giảm dần theo tổng sản lượng. Output: `provider_name, total_power_generated`.

```sql
SELECT p.name AS provider_name, SUM(pg.power_generated) AS total_power_generated
FROM provider p
JOIN region r            ON p.region_id = r.id
JOIN renewable_source rs ON rs.provider_id = p.id
JOIN power_generation pg ON pg.source_id = rs.id
WHERE r.name = 'Midwest' AND rs.name = 'Wind'
  AND pg.date BETWEEN '2021-04-01' AND '2021-06-30'
GROUP BY p.id, p.name
ORDER BY total_power_generated DESC
LIMIT 3;
```

Tiêu đề hỏi 5 nhà cung cấp nhưng phần nhiệm vụ ghi 3; làm theo nhiệm vụ.

### A8. Khách tổng chi ≥ 1000 và có đơn năm 2024 từ 500 trở lên

Nguồn: chat 1 lượt 17–18; chat 3 lượt 7 · Nộp: WA 1/3 (bản có `ORDER BY CustID`) · Chạy thử: khớp ví dụ

`Customer(CustID PK, CustomerName, City)`, `SaleOrder(OrderID PK, CustID FK, OrderDate, TotalAmount DECIMAL(10,2))`.
Liệt kê `CustID, CustomerName, TotalSpent` của khách thỏa cả hai điều kiện: tổng tiền mọi đơn ≥ 1000, và có ít nhất một
đơn năm 2024 với TotalAmount ≥ 500.

Ví dụ: KH1 có đơn 400 (2023) và 650 (2024); KH2 có 480 và 520 (2024); KH3 có 450 (2024) và 300 (2023); KH4 có 900
(2024) → `1 Nguyen Van A 1050.00`, `2 Tran Thi B 1000.00`.

```sql
SELECT c.CustID, c.CustomerName, SUM(o.TotalAmount) AS TotalSpent
FROM Customer c JOIN SaleOrder o ON c.CustID = o.CustID
GROUP BY c.CustID, c.CustomerName
HAVING SUM(o.TotalAmount) >= 1000
   AND SUM(CASE WHEN YEAR(o.OrderDate) = 2024 AND o.TotalAmount >= 500 THEN 1 ELSE 0 END) > 0;
```

Điều kiện "tồn tại ít nhất một đơn" viết thành đếm số đơn thỏa > 0. Trên MySQL viết gọn được:
`SUM(YEAR(o.OrderDate) = 2024 AND o.TotalAmount >= 500) > 0`. Không thêm ORDER BY.

### A9. Khách chi ≥ 1000 trong năm 2024 và không có đơn bị hủy năm 2024

Nguồn: chat 1 lượt 19–20; chat 3 lượt 8; chat 4 · Nộp: **AC 3/3** (bản dưới); WA 2/3 khi thêm `ORDER BY CustID` · Chạy thử: khớp ví dụ

Hai bảng như A8, `SaleOrder` có thêm `Status` ('NEW', 'PAID', 'CANCELLED'). Liệt kê `CustID, CustomerName, TotalSpent`
của khách có tổng tiền các đơn năm 2024 ≥ 1000 và không có đơn nào năm 2024 bị 'CANCELLED'.

Ví dụ: KH1 có 600 và 500 (PAID, 2024); KH2 có 700 (CANCELLED) và 400 (2024); KH3 có 1000 (2023) → `1 Nguyen Van A 1100.00`.

```sql
SELECT CustID, CustomerName, SUM(TotalAmount) AS TotalSpent
FROM Customer JOIN SaleOrder USING (CustID)
WHERE YEAR(OrderDate) = 2024
GROUP BY CustID, CustomerName
HAVING TotalSpent >= 1000 AND SUM(Status = 'CANCELLED') = 0;
```

`TotalSpent` ở đây là tổng đơn năm 2024, tính cả đơn bị hủy; với khách được chọn thì không có đơn hủy nên không ảnh hưởng.
`HAVING TotalSpent` (dùng tên bí danh) chỉ chạy trên MySQL.

### A10. Product Sales Analysis I (LeetCode 1068)

Nguồn: chat 9 lượt 1 · Nộp: không ghi · Chạy thử: –

`Sales(sale_id, product_id, year, quantity, price)`, khóa chính (sale_id, year), price là giá một đơn vị.
`Product(product_id PK, product_name)`. Với mỗi `sale_id`, báo cáo `product_name, year, price`, thứ tự tùy ý.

```sql
SELECT p.product_name, s.year, s.price
FROM Sales s JOIN Product p ON s.product_id = p.product_id;
```

### A11. Quản lý có ít nhất 5 nhân viên trực tiếp (LeetCode 570)

Nguồn: chat 9 lượt 2 · Nộp: không ghi · Chạy thử: khớp ví dụ

`Employee(id PK, name, department, managerId)`; managerId NULL nghĩa là không có quản lý. Tìm tên các quản lý có ít
nhất 5 nhân viên báo cáo trực tiếp. Ví dụ: John (101) quản lý 102–106 → `John`.

```sql
SELECT m.name
FROM Employee e JOIN Employee m ON e.managerId = m.id
GROUP BY m.id, m.name
HAVING COUNT(*) >= 5;
```

Tự nối bảng (self-join): `e` là nhân viên, `m` là quản lý. Nhóm theo `m.id` chứ không chỉ `m.name` vì có thể có hai quản
lý trùng tên.

### A12. Tổng số lượng bán từng giống indica ở Massachusetts, quý 4/2022

Nguồn: chat 9 lượt 3 · Nộp: không ghi · Chạy thử: –

`Cultivars(id, name TEXT, type TEXT)`, `Inventory(id, cultivar_id, quantity, dispensary_id)`,
`Sales(id, inventory_id, quantity, sale_date)`.

```sql
SELECT c.name, SUM(s.quantity) AS total_quantity
FROM Sales s
JOIN Inventory i ON s.inventory_id = i.id
JOIN Cultivars c ON i.cultivar_id = c.id
WHERE c.type = 'indica' AND s.sale_date BETWEEN '2022-10-01' AND '2022-12-31'
GROUP BY c.name;
```

Đề hỏi bang Massachusetts nhưng không bảng nào có cột bang (không có bảng dispensaries), nên không lọc được điều kiện
đó. Đề không cho tên cột output. Trên SQL Server, cột `TEXT` phải `CAST(... AS VARCHAR(255))` mới so sánh và GROUP BY
được, nên chọn trình MySQL.

### A13. Average Selling Price (LeetCode 1251)

Nguồn: chat 3 lượt 4; chat 10; chat 11 · Nộp: WA 2/3 nhiều lần, chưa có bản AC · Chạy thử: khớp ví dụ

`Prices(product_id, start_date, end_date, price)`, khóa (product_id, start_date, end_date), các khoảng giá của cùng sản
phẩm không chồng nhau. `UnitsSold(product_id, purchase_date, units)`. Tính giá bán trung bình của mỗi sản phẩm
= tổng (price × units) / tổng units, làm tròn 2 chữ số; sản phẩm không bán được đơn vị nào thì giá là 0.
Output: `product_id, average_price`.

Ví dụ LeetCode cho ra 1 → 6.96, 2 → 16.96.

```sql
SELECT p.product_id,
       IFNULL(ROUND(SUM(p.price * u.units) / SUM(u.units), 2), 0) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u
       ON p.product_id = u.product_id
      AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;
```

Điều kiện ngày phải nằm trong `ON` của LEFT JOIN; đặt ở `WHERE` thì mất các sản phẩm không bán được. Chưa rõ vì sao
test 3 sai. Gemini đổi `BETWEEN` thành `>=`/`<=`, nhưng hai cách viết như nhau. Hai nghi vấn còn lại: MySQL in sản phẩm
không bán được thành `0.00` trong khi đáp án có thể là `0`, hoặc đáp án sắp theo `product_id`.

### A14. Replace Employee ID With The Unique Identifier (LeetCode 1378)

Nguồn: chat 3 lượt 2 · Nộp: WA 1/3 (bản có `ORDER BY u.unique_id DESC`) · Chạy thử: –

Chat không chép đề. Theo LeetCode: `Employees(id, name)`, `EmployeeUNI(id, unique_id)`. Hiện `unique_id, name` của mọi
nhân viên; ai không có unique_id thì để NULL.

```sql
SELECT u.unique_id, e.name
FROM Employees e LEFT JOIN EmployeeUNI u ON e.id = u.id;
```

---

## B. UPDATE / DELETE trên lược đồ Customer–SaleOrder (bộ DEMO)

Các bài này dùng chung kiểu bảng `Customer(CustID, CustomerName, City)`,
`SaleOrder(OrderID, CustID, OrderDate, TotalAmount)`, mỗi bài thêm cột hoặc bảng riêng.

### B1. Tăng 10% lương cho nhân viên có doanh số đơn hoàn tất > 50000

Nguồn: chat 1 lượt 13; chat 2 lượt 19 · Nộp: **AC 4/4** · Chạy thử: dữ liệu tự tạo

`EMPLOYEE(EmpID PK, FullName, Dept, Salary DECIMAL(10,2))`,
`SALEORDER(OrderID PK, EmpID FK, TotalAmount DECIMAL(10,2), Status ENUM('NEW','COMPLETED','CANCELLED'))`.
Dùng UPDATE tăng 10% lương cho nhân viên có tổng tiền các đơn 'COMPLETED' lớn hơn 50000.

```sql
UPDATE EMPLOYEE e
JOIN (SELECT EmpID FROM SALEORDER
      WHERE Status = 'COMPLETED'
      GROUP BY EmpID
      HAVING SUM(TotalAmount) > 50000) s ON e.EmpID = s.EmpID
SET e.Salary = e.Salary * 1.1;
```

### B2. Đặt Payment thành 'PAID' cho đơn có tổng tiền hàng ≥ 500

Nguồn: chat 1 lượt 14–16; chat 2 lượt 21–22 · Nộp: WA 0/3 (bản IN và bản UPDATE JOIN); bản thứ ba không ghi · Chạy thử: dữ liệu tự tạo

`Product(PID PK, Title, Price DECIMAL(10,2))`, `Payment(PayID PK, OrderID UNIQUE, Status ENUM, PaidAt DATE)`,
`OrderItem(OrderID FK→Payment, PID FK→Product, Qty)`, khóa chính (OrderID, PID). Đặt `Status = 'PAID'`,
`PaidAt = '2025-01-01'` cho các dòng Payment có tổng tiền hàng của đơn (tổng Qty × Price theo OrderID) ≥ 500.

```sql
UPDATE Payment
SET Status = 'PAID', PaidAt = '2025-01-01'
WHERE OrderID IN (SELECT oi.OrderID
                  FROM OrderItem oi JOIN Product p ON oi.PID = p.PID
                  GROUP BY oi.OrderID
                  HAVING SUM(oi.Qty * p.Price) >= 500);
```

Ba bản Gemini đưa ra cho cùng một kết quả, nên lý do WA không nằm ở cú pháp như Gemini giải thích ("lỗi tối ưu hóa",
"ONLY_FULL_GROUP_BY"). Chưa tìm ra nguyên nhân.

### B3. Xóa khách lưu trữ ít mua hàng

Nguồn: chat 1 lượt 23–24; chat 2 lượt 23; chat 4 · Nộp: WA 0/3 (bản NOT IN của Gemini), CE (bản truy vấn con tương quan); bản dưới chưa nộp · Chạy thử: dữ liệu tự tạo

Thêm bảng `CustomerArchive(ArchiveID PK, CustID FK, ArchivedAt)`. Xóa khỏi CustomerArchive các dòng của khách thỏa cả hai:

1. Tổng tiền các đơn trước 2024-01-01 nhỏ hơn 500.
2. Không có đơn nào từ 2024-01-01 trở đi.

```sql
DELETE ca
FROM CustomerArchive ca
LEFT JOIN (SELECT CustID,
                  SUM(CASE WHEN OrderDate <  '2024-01-01' THEN TotalAmount ELSE 0 END) AS TotalBefore2024,
                  SUM(CASE WHEN OrderDate >= '2024-01-01' THEN 1 ELSE 0 END)           AS CountFrom2024
           FROM SaleOrder
           GROUP BY CustID) s ON ca.CustID = s.CustID
WHERE COALESCE(s.TotalBefore2024, 0) < 500
  AND COALESCE(s.CountFrom2024, 0) = 0;
```

**Bản của Gemini sai.** Bản đó viết
`CustID IN (SELECT ... WHERE OrderDate < '2024-01-01' GROUP BY CustID HAVING SUM(TotalAmount) < 500) AND CustID NOT IN (...)`.
Khách không có đơn nào trước 2024 (kể cả khách chưa từng mua) có tổng là 0 < 500, phải bị xóa, nhưng không có nhóm nào
trong truy vấn con nên bị bỏ sót. Chạy thử với khách KH4 không có đơn nào: bản Gemini giữ KH4, bản trên xóa đúng.

Cách viết một câu không JOIN: xóa những khách **không** thuộc nhóm "được giữ".

```sql
DELETE FROM CustomerArchive
WHERE CustID NOT IN (SELECT CustID FROM SaleOrder
                     WHERE CustID IS NOT NULL
                     GROUP BY CustID
                     HAVING SUM(CASE WHEN OrderDate < '2024-01-01' THEN TotalAmount ELSE 0 END) >= 500
                         OR SUM(CASE WHEN OrderDate >= '2024-01-01' THEN 1 ELSE 0 END) > 0);
```

### B4. Xóa log WELCOME_BONUS trùng lặp của khách chi tiêu thấp

Nguồn: chat 1 lượt 25–26; chat 2 lượt 24; chat 4 · Nộp: WA 0/3 với hai bản khác nhau, chưa có bản AC · Chạy thử: dữ liệu tự tạo

Thêm bảng `LoyaltyHistory(HistoryID PK, CustID FK, ChangeDate DATE, PointsChange INT, Reason VARCHAR(50))`. Quy tắc:

1. Xét từng khách: các dòng cùng Reason = 'WELCOME_BONUS' và cùng PointsChange, nếu nhiều hơn một dòng thì chỉ giữ dòng
   mới nhất (ChangeDate lớn nhất), xóa các dòng cũ hơn.
2. Chỉ xóa ở khách có tổng TotalAmount (mọi đơn) nhỏ hơn 1000. Khách chi ≥ 1000 giữ nguyên lịch sử.

```sql
DELETE l1
FROM LoyaltyHistory l1
JOIN LoyaltyHistory l2
  ON  l1.CustID = l2.CustID
  AND l1.Reason = 'WELCOME_BONUS' AND l2.Reason = 'WELCOME_BONUS'
  AND l1.PointsChange = l2.PointsChange
  AND (l1.ChangeDate < l2.ChangeDate
       OR (l1.ChangeDate = l2.ChangeDate AND l1.HistoryID < l2.HistoryID))
LEFT JOIN (SELECT CustID, SUM(TotalAmount) AS Spent FROM SaleOrder GROUP BY CustID) s
       ON l1.CustID = s.CustID
WHERE COALESCE(s.Spent, 0) < 1000;
```

Tự nối: dòng `l1` bị xóa nếu có dòng `l2` cùng khóa mà mới hơn. Đề không nói hai điểm sau, nên khi WA hãy thử đổi:

- Hai dòng trùng cả ngày: bản trên giữ dòng có HistoryID lớn hơn. Nếu chỉ coi ChangeDate là tiêu chí thì bỏ vế `OR (...)`,
  khi đó cả hai dòng cùng ngày mới nhất đều được giữ.
- Khách chưa có đơn nào: bản trên coi tổng là 0 (< 1000) nên vẫn xóa. Gemini đã nộp cả bản loại khách này ra
  (`IN (SELECT CustID FROM SaleOrder ...)`) và bản tính cả họ vào; cả hai đều WA, nên nguyên nhân có lẽ không nằm ở điểm này.

### B5. Gán Tier = 'TOP_CITY' cho khách có tổng thanh toán PAID cao nhất thành phố

Nguồn: chat 1 lượt 27; chat 2 lượt 25–26 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo

`Customer(CustID, CustomerName, City, Tier)`, `SaleOrder(OrderID, CustID, OrderDate)`,
`Payment(PaymentID, OrderID FK, Amount DECIMAL(10,2), Status)`. Đặt `Tier = 'TOP_CITY'` cho khách có tổng Amount của các
thanh toán 'PAID' (trên mọi đơn) lớn nhất trong thành phố của mình; nếu nhiều khách cùng đạt mức cao nhất thì gán cho tất cả.

```sql
UPDATE Customer c
JOIN (SELECT c2.CustID,
             RANK() OVER (PARTITION BY c2.City ORDER BY SUM(p.Amount) DESC) AS rnk
      FROM Customer c2
      JOIN SaleOrder o ON o.CustID = c2.CustID
      JOIN Payment p   ON p.OrderID = o.OrderID
      WHERE p.Status = 'PAID'
      GROUP BY c2.CustID, c2.City) t ON c.CustID = t.CustID
SET c.Tier = 'TOP_CITY'
WHERE t.rnk = 1;
```

`RANK()` cho các khách hòa cùng hạng 1, đúng yêu cầu 2. Hàm cửa sổ cần MySQL 8 trở lên.

---

## C. Kỳ thi 35 câu "ATTT - Update commands" (CST-0761, 27/11/2026; chat 2, trang 1: câu 1–10)

Trạng thái lấy từ màn hình lúc đó (chat 2 lượt 13): câu 5–9 đúng, câu 1–4 và 10 sai. Các câu còn lại chưa mở.
Đề bài kiểu "dịch máy", nhiều câu thiếu dữ kiện.

### C1. (Câu 1) Tăng 10% số vé cho loại sự kiện thể thao phổ biến nhất tháng qua — đề lỗi

Nguồn: chat 2 lượt 2; chat 6 · Nộp: WA 0/4, CE (nộp kèm SELECT) · Chạy thử: khớp ví dụ

`TicketSales(id, event_type, location, tickets_sold, price, ticket_type, date)`. Ví dụ: hai dòng 'Sports Game' có 1000
và 1200 vé, sau cập nhật thành 1100 và 1320; Concert, Theater giữ nguyên.

```sql
UPDATE TicketSales SET tickets_sold = tickets_sold * 1.1 WHERE event_type = 'Sports Game';
```

Câu này khớp ví dụ nhưng vẫn WA. Bạn ghi lại là nhiều người khác cũng bị như vậy, nên coi là lỗi đề.

### C2. (Câu 2) Xóa lô hàng từ kho 'Rio de Janeiro' đến 'Brazil' trước 2022-02-01 — đề mơ hồ

Nguồn: chat 2 lượt 1; chat 6 lượt 3–6 · Nộp: sai · Chạy thử: –

`warehouse(id, name, city)`, `carrier(id, name)`, `shipment(id, warehouse_id, carrier_id, pallet_count, shipped_date)`.
Không bảng nào có nơi đến, nên không biết 'Brazil' ứng với cột nào. Gemini đoán 'Brazil' là tên nhà vận chuyển:

```sql
DELETE FROM shipment
WHERE warehouse_id IN (SELECT id FROM warehouse WHERE name = 'Rio de Janeiro' OR city = 'Rio de Janeiro')
  AND carrier_id   IN (SELECT id FROM carrier WHERE name = 'Brazil')
  AND shipped_date < '2022-02-01';
```

### C3. (Câu 3) Thêm 'CBD Tincture' loại 'Relax' vào cửa hàng 'Healing Haven' — thiếu dữ kiện

Nguồn: chat 2 lượt 4 · Nộp: sai · Chạy thử: –

`products(product_id, name, type)`, `dispensaries(dispensary_id, name)`,
`inventory(inventory_id, product_id, dispensary_id, price FLOAT, quantity INT)`.

```sql
INSERT INTO inventory (product_id, dispensary_id)
SELECT p.product_id, d.dispensary_id
FROM products p, dispensaries d
WHERE p.name = 'CBD Tincture' AND p.type = 'Relax' AND d.name = 'Healing Haven';
```

Đề không cho `inventory_id`, `price`, `quantity` của dòng mới. Nếu `inventory_id` không tự tăng thì câu trên lỗi, và
trình chấm so cả bảng nên khó khớp đáp án.

### C4. (Câu 4) Cập nhật địa chỉ chủ hợp đồng có sản phẩm 'Home' thành '321 Maple St'

Nguồn: chat 2 lượt 5 · Nộp: sai (bản UPDATE JOIN) · Chạy thử: –

`Policyholder(PolicyholderID, Name TEXT, DOB, Address TEXT)`, `Policy(PolicyID, PolicyholderID FK, Product VARCHAR(10))`.
Đề yêu cầu dùng UPDATE kết hợp JOIN.

```sql
UPDATE Policyholder ph
JOIN Policy p ON ph.PolicyholderID = p.PolicyholderID
SET ph.Address = '321 Maple St'
WHERE p.Product = 'Home';
```

Câu đúng logic nhưng bị chấm sai, chưa rõ lý do. Nếu trình đang chọn là SQL Server thì cú pháp này không chạy. Bản chạy
được cả hai trình: `UPDATE Policyholder SET Address = '321 Maple St' WHERE PolicyholderID IN (SELECT PolicyholderID FROM Policy WHERE Product = 'Home');`

### C5. (Câu 5) Đếm số loài ở mỗi lưu vực đại dương và thêm vào bảng ocean_basin

Nguồn: chat 2 lượt 6; chat 7 · Nộp: **AC 4/4** · Chạy thử: dữ liệu tự tạo

`species(id, name, habitat)`, `ocean_basin(id INT PK, name, species_count)`, ban đầu rỗng, `id` không tự tăng.

```sql
INSERT INTO ocean_basin (id, name, species_count)
SELECT ROW_NUMBER() OVER (ORDER BY habitat), habitat, COUNT(*)
FROM species
WHERE habitat IS NOT NULL
GROUP BY habitat;
```

Bài học: bảng rỗng thì UPDATE không sửa được gì (ở đây còn bị chặn quyền UPDATE). `id` không tự tăng nên phải tự sinh
bằng `ROW_NUMBER()`. Dữ liệu test lưu thẳng tên lưu vực trong `habitat`, nên chỉ cần `GROUP BY habitat`.

### C6. (Câu 6) Đổi focus của 'National Security Strategy' vùng Bắc Mỹ thành 'Cyber Defense'

Nguồn: chat 2 lượt 7 · Nộp: đúng · Chạy thử: –

`region(id, name)`, `strategy(id, name, region_id FK, focus)`.

```sql
UPDATE strategy s
JOIN region r ON s.region_id = r.id
SET s.focus = 'Cyber Defense'
WHERE s.name = 'National Security Strategy'
  AND (r.name = 'Bắc Mỹ' OR r.name = 'North America');
```

### C7. (Câu 7) Đổi gene_sequence thành 'ATGCGT...' nếu mẫu liên quan có pressure > 2

Nguồn: chat 2 lượt 8 · Nộp: đúng · Chạy thử: –

`genetic_data(id, sample_id, gene_sequence TEXT)`, `bioprocess_data(id, sample_id, pressure FLOAT)`.

```sql
UPDATE genetic_data g
JOIN bioprocess_data b ON g.sample_id = b.sample_id
SET g.gene_sequence = 'ATGCGT...'
WHERE b.pressure > 2;
```

### C8. (Câu 8) Cập nhật diversity_metrics cho công ty ngành 'Green Energy' — đề không cho giá trị

Nguồn: chat 2 lượt 9 · Nộp: đúng (không rõ bản nào) · Chạy thử: –

`diversity_metrics(id, company_id, year, gender_distribution TEXT, racial_distribution TEXT)`, `company(id, name, industry)`.
Đề chỉ nói cập nhật "với dữ liệu chính xác và đầy đủ", không cho giá trị mới. Gemini đưa ba bản UPDATE JOIN với các giá
trị tự đặt, dạng:

```sql
UPDATE diversity_metrics dm
JOIN company c ON dm.company_id = c.id
SET dm.gender_distribution = '...', dm.racial_distribution = '...'
WHERE c.industry = 'Green Energy';
```

### C9. (Câu 9) Xóa các tàu không có sự cố an toàn, trừ tàu 'Island Breeze'

Nguồn: chat 2 lượt 10 · Nộp: đúng · Chạy thử: dữ liệu tự tạo

`Vessels(ID PK, Name, Type)`, `SafetyIncidents(ID PK, VesselID, Location, IncidentType)`.

```sql
DELETE FROM Vessels
WHERE Name <> 'Island Breeze'
  AND NOT EXISTS (SELECT 1 FROM SafetyIncidents s WHERE s.VesselID = Vessels.ID);
```

Viết bằng `NOT IN` thì phải thêm `WHERE VesselID IS NOT NULL` trong truy vấn con. Dữ liệu chạy thử có một sự cố
VesselID = NULL: bản `NOT EXISTS` vẫn chạy đúng.

### C10. (Câu 10) Cập nhật nhà cung cấp có sản phẩm từ quốc gia nguy cơ cao — đề mơ hồ

Nguồn: chat 2 lượt 11–12 · Nộp: sai · Chạy thử: –

`products(product_id, supplier_id, sourcing_country)`, `suppliers(supplier_id, supplier_name, ethical_rating 1–10)`.
Đề không nói quốc gia nào là "nguy cơ cao", cũng không nói cập nhật cột nào thành giá trị gì. Gemini đoán
`SET ethical_rating = 1 WHERE sourcing_country = 'High-Risk Country'`, bị chấm sai.

---

## D. Bộ đề luyện Đề 1–4 (câu 6, 7, 8)

Đề 1–2: câu 7 là SELECT, câu 8 là UPDATE. Đề 3–4: câu 6 và câu 7 là UPDATE, câu 8 là SELECT. Output mẫu của câu UPDATE
là toàn bộ bảng sau khi sửa. Chat không có Đề 1 câu 6 và Đề 2 câu 6.

**Lược đồ bán hàng (Đề 1, 2):**
`KHACHHANG(MAKH NVARCHAR(5) PK, TENKH NOT NULL, DIACHI, DT, EMAIL)`,
`VATTU(MAVT PK, TENVT NOT NULL, DVT, GIAMUA INT > 0, SLTON INT >= 0)`,
`HOADON(MAHD PK, NGAY DATE NOT NULL, MAKH FK→KHACHHANG, TONGTG INT)`,
`CHITIETHOADON(MAHD FK→HOADON, MAVT FK→VATTU, SL INT > 0, KHUYENMAI INT, GIABAN INT)`, khóa chính (MAHD, MAVT).

**Lược đồ thư viện (Đề 3, 4):**
`AUTHOR(AuthorID PK, AuthorName NOT NULL, Sex, DOB, Email)`, `GENRE(GenreID PK, GenreName NOT NULL UNIQUE)`,
`BOOK(BookID PK, Title NOT NULL, AuthorID NOT NULL FK, PublicationYear, ISBN, GenreID FK)`,
`BOOKCOPY(CopyID PK, BookID NOT NULL FK)`, `MEMBER(MemberID PK, MemberName NOT NULL, Address, Email, Sex, DOB)`,
`LOAN(LoanID PK, MemberID NOT NULL FK ON DELETE CASCADE, AuthorID (không có khóa ngoại), LoanDate, DueDate)`,
`LOANITEM(LoanItemID PK, LoanID NOT NULL FK ON UPDATE CASCADE, CopyID NOT NULL FK, ReturnDate)`.
ReturnDate NULL nghĩa là chưa trả. "Mượn sách" đi theo chuỗi BOOK → BOOKCOPY → LOANITEM → LOAN.

### D1. Đề 1 câu 7: thống kê vật tư bán từ 02/2024 đến 04/2024

Nguồn: chat 1 lượt 28 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Thống kê mọi vật tư kèm tổng tiền đã bán từ tháng 02/2024 đến 04/2024 (0 nếu chưa bán), sắp theo tên vật tư.
Output mẫu: `MAVT | TENVT | TONGTIEN_DABAN` = VT01 Balo 35000, VT03 Bàn 32000, VT02 Bút 40000, VT04 Giấy 0, VT05 Sổ 0.

```sql
SELECT v.MAVT, v.TENVT, IFNULL(t.TONG, 0) AS TONGTIEN_DABAN
FROM VATTU v
LEFT JOIN (SELECT ct.MAVT, SUM(ct.SL * ct.GIABAN) AS TONG
           FROM CHITIETHOADON ct JOIN HOADON hd ON ct.MAHD = hd.MAHD
           WHERE hd.NGAY >= '2024-02-01' AND hd.NGAY < '2024-05-01'
           GROUP BY ct.MAVT) t ON v.MAVT = t.MAVT
ORDER BY v.TENVT;
```

Lọc ngày trong bảng con rồi mới LEFT JOIN. Nếu LEFT JOIN thẳng HOADON rồi lọc ngày ở `WHERE`, các vật tư chưa bán sẽ mất.
Đề không nói có trừ KHUYENMAI không; lời giải tính SL × GIABAN.

### D2. Đề 1 câu 8: thêm "O" vào cuối mã khách địa chỉ bắt đầu bằng "H", không mua gì từ 2022

Nguồn: chat 1 lượt 29; chat 2 lượt 27 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: bảng KHACHHANG, chỉ `KH06 → KH06O` (Đỗ Phúc, Hòa Bình). KH03 ở Hải Phòng cũng bắt đầu bằng H nhưng có mua.

```sql
UPDATE KHACHHANG
SET MAKH = CONCAT(MAKH, 'O')
WHERE DIACHI LIKE 'H%'
  AND MAKH NOT IN (SELECT MAKH FROM HOADON WHERE NGAY >= '2022-01-01' AND MAKH IS NOT NULL);
```

**Bẫy khóa ngoại:** câu này sửa khóa chính MAKH, cột mà HOADON đang tham chiếu. Nếu khách cần đổi mã còn hóa đơn cũ
(trước 2022) và khóa ngoại không có `ON UPDATE CASCADE`, lệnh bị từ chối. Chạy thử với KH06 có hóa đơn năm 2021: MariaDB
báo lỗi 1451. Đây là câu hỏi lý thuyết hay về ràng buộc tham chiếu.

### D3. Đề 2 câu 7: khách có hóa đơn tháng 6 nhưng không có hóa đơn tháng 8

Nguồn: chat 1 lượt 30 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: một cột `MAKH` gồm KH01, KH03.

```sql
SELECT DISTINCT MAKH FROM HOADON
WHERE MONTH(NGAY) = 6
  AND MAKH NOT IN (SELECT MAKH FROM HOADON WHERE MONTH(NGAY) = 8 AND MAKH IS NOT NULL);
```

Đề không nói năm nào nên xét tháng của mọi năm. `DISTINCT` cần vì một khách có thể có nhiều hóa đơn tháng 6.

### D4. Đề 2 câu 8: đặt SLTON = 0 cho vật tư không được mua từ 2022

Nguồn: chat 1 lượt 31, 35; chat 2 lượt 28 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: bảng VATTU (cột viết thường), chỉ VT04 Giấy có `slton = 0`.

```sql
UPDATE VATTU SET SLTON = 0
WHERE MAVT NOT IN (SELECT ct.MAVT
                   FROM CHITIETHOADON ct JOIN HOADON hd ON ct.MAHD = hd.MAHD
                   WHERE hd.NGAY >= '2022-01-01');
```

### D5. Đề 3 câu 6: viết hoa tiêu đề các sách đã được mượn

Nguồn: chat 2 lượt 17–18 · Nộp: CE (bản SQL Server `UPDATE b ... FROM ... JOIN` nộp kèm `SELECT * FROM BOOK`); bản dưới không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: bảng BOOK, các sách 101, 102, 103, 105, 107, 108, 111 viết hoa; 104, 106, 109, 110 giữ nguyên.

```sql
UPDATE BOOK SET Title = UPPER(Title)
WHERE BookID IN (SELECT bc.BookID FROM BOOKCOPY bc JOIN LOANITEM li ON bc.CopyID = li.CopyID);
```

Viết bằng `IN` thì chạy được trên cả MySQL lẫn SQL Server.

### D6. Đề 3 câu 7: thêm "O" vào cuối tên tác giả có email bắt đầu bằng "n" và "không mượn từ 2022"

Nguồn: chat 1 lượt 32, 36 · Nộp: WA 0/4 (bản theo `LOAN.AuthorID`); bản theo chuỗi sách không ghi · Chạy thử: dữ liệu tự tạo

Output mẫu: bảng AUTHOR, `Nam Le → Nam LeO` (nam@lib.com) và `Nora Tran → Nora TranO` (nora@lib.com).

Có hai cách hiểu "tác giả không mượn":

```sql
-- Cách 1: theo cột LOAN.AuthorID (bị WA 0/4)
UPDATE AUTHOR SET AuthorName = CONCAT(AuthorName, 'O')
WHERE Email LIKE 'n%'
  AND AuthorID NOT IN (SELECT AuthorID FROM LOAN WHERE LoanDate >= '2022-01-01' AND AuthorID IS NOT NULL);

-- Cách 2: sách của tác giả không được mượn từ 2022 (Gemini đề xuất sau, chưa nộp)
UPDATE AUTHOR SET AuthorName = CONCAT(AuthorName, 'O')
WHERE Email LIKE 'n%'
  AND AuthorID NOT IN (SELECT b.AuthorID
                       FROM BOOK b
                       JOIN BOOKCOPY bc ON b.BookID = bc.BookID
                       JOIN LOANITEM li ON bc.CopyID = li.CopyID
                       JOIN LOAN l      ON li.LoanID = l.LoanID
                       WHERE l.LoanDate >= '2022-01-01');
```

**Cách 2 mâu thuẫn với output mẫu** nếu Đề 3 dùng chung một bộ dữ liệu. Output mẫu câu 8 có "Network Fundamentals"
(sách của Nam Le, AuthorID 2) là sách chỉ được mượn trong 02–04/2024, tức là sách của Nam Le có được mượn sau 2022, vậy
theo cách 2 Nam Le không được thêm "O"; output mẫu câu 7 lại có "Nam LeO". Chạy thử trên dữ liệu khớp output câu 6 và
câu 8 cũng thấy cách 2 không đổi tên ai. Cách 1 thì khớp được output mẫu nhưng đã bị WA. Chưa rõ đáp án; nên hỏi cô hoặc
xem lời giải chính thức.

### D7. Đề 3 câu 8: sách **chỉ** được mượn trong 02/2024–04/2024

Nguồn: chat 1 lượt 33, 37 · Nộp: **AC 4/4** · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: `Title | TimesLoaned` = AI Basics 1, Network Fundamentals 2, Network Security 1, Silent Sea 1.

```sql
SELECT b.Title, COUNT(*) AS TimesLoaned
FROM BOOK b
JOIN BOOKCOPY bc ON b.BookID = bc.BookID
JOIN LOANITEM li ON bc.CopyID = li.CopyID
JOIN LOAN l      ON li.LoanID = l.LoanID
GROUP BY b.Title
HAVING SUM(CASE WHEN YEAR(l.LoanDate) = 2024 AND MONTH(l.LoanDate) BETWEEN 2 AND 4 THEN 1 ELSE 0 END) = COUNT(*)
ORDER BY b.Title ASC;
```

Mẹo cho chữ "chỉ": số lượt mượn nằm trong khoảng = tổng số lượt mượn.

### D8. Đề 4 câu 6: đặt ngày trả '2025-12-27' cho sách chưa trả có hạn trước 01/05/2024

Nguồn: chat 2 lượt 15–16 · Nộp: không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: bảng LOANITEM, các dòng 3001, 3003, 3006 có `returndate = 2025-12-27`.

```sql
UPDATE LOANITEM li
JOIN LOAN l ON li.LoanID = l.LoanID
SET li.ReturnDate = '2025-12-27'
WHERE li.ReturnDate IS NULL AND l.DueDate < '2024-05-01';
```

"Chưa trả" là `ReturnDate IS NULL`, không viết `= NULL`. Hạn trả (DueDate) nằm ở LOAN nên phải nối bảng. Bản chạy được
cả hai trình: `UPDATE LOANITEM SET ReturnDate = '2025-12-27' WHERE ReturnDate IS NULL AND LoanID IN (SELECT LoanID FROM LOAN WHERE DueDate < '2024-05-01');`

### D9. Đề 4 câu 7: thêm "X" vào đầu tên thành viên chưa từng mượn sách

Nguồn: chat 1 lượt 21–22 · Nộp: WA 0/4 (bản `NOT IN`); bản LEFT JOIN không ghi · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Output mẫu: bảng MEMBER, chỉ Member F và Member G thành `XMember F`, `XMember G`.

```sql
UPDATE MEMBER SET MemberName = CONCAT('X', MemberName)
WHERE NOT EXISTS (SELECT 1 FROM LOAN l WHERE l.MemberID = MEMBER.MemberID);
```

Bản `NOT IN (SELECT MemberID FROM LOAN)` cho cùng kết quả vì `LOAN.MemberID` là NOT NULL. Lý do Gemini đưa ra (NULL làm
hỏng NOT IN) không đúng ở đây. Nếu vẫn WA, có thể đáp án hiểu "mượn sách" là phải có dòng LOANITEM (phiếu mượn rỗng không
tính). Khi đó thay truy vấn con bằng
`SELECT 1 FROM LOAN l JOIN LOANITEM li ON l.LoanID = li.LoanID WHERE l.MemberID = MEMBER.MemberID`.

### D10. Đề 4 câu 8: thể loại chưa được mượn từ 02/2024 đến 04/2024

Nguồn: chat 1 lượt 7–8 · Nộp: **AC** (sau khi đổi tên cột sang chữ thường; bản đầu WA 0/4) · Chạy thử: dữ liệu tự tạo, khớp output mẫu

Liệt kê các thể loại chưa được mượn trong khoảng đó, sắp tăng dần theo tên thể loại. Output mẫu: `genreid | genrename`
= 4 History, 5 Kids, 3 Poetry, 6 Sci-Fi.

```sql
SELECT GenreID AS genreid, GenreName AS genrename
FROM GENRE
WHERE GenreID NOT IN (
    SELECT GenreID
    FROM LOAN
    JOIN LOANITEM USING (LoanID)
    JOIN BOOKCOPY USING (CopyID)
    JOIN BOOK USING (BookID)
    WHERE YEAR(LoanDate) = 2024 AND MONTH(LoanDate) BETWEEN 2 AND 4
      AND GenreID IS NOT NULL)
ORDER BY genrename;
```

`AND GenreID IS NOT NULL` ở đây là cần: `BOOK.GenreID` được phép NULL, và chỉ một sách không có thể loại được mượn là
`NOT IN` sẽ không trả về dòng nào.

---

## E. Lý thuyết giao dịch: đọc bẩn và đọc không lặp lại (chat 8)

Gemini giảng theo slide `CSDL_Course___Vietnamese-47.pdf`, nay là
`BaiGiang/Chuong2_MoHinhDuLieu/13_SQL_CapNhat_GiaoDich_RangBuoc.pdf`: đọc bẩn ở trang 39, đọc không lặp lại trang 40,
bảng bốn mức cô lập trang 44, mức mặc định của từng HQT trang 45, từng mức một trang 47–50.

- **Đọc bẩn (dirty read):** T2 đọc giá trị T1 vừa ghi nhưng **chưa COMMIT**, sau đó T1 ROLLBACK. Giá trị T2 đã dùng chưa
  bao giờ hợp lệ. Ví dụ: T1 đổi số dư 100 thành 900; T2 đọc 900 và cho rút 500; T1 ROLLBACK về 100.
  T2 không "đọc từ T1": cả hai cùng đọc một trang dữ liệu chung trong bộ nhớ đệm, và T1 đã sửa thẳng lên trang đó.
- **Đọc không lặp lại (non-repeatable read):** trong cùng một giao dịch, đọc một dòng hai lần ra hai giá trị khác nhau,
  vì giữa hai lần đọc có giao dịch khác UPDATE dòng đó và **đã COMMIT**. Khác đọc bẩn ở chỗ cả hai giá trị đều đã commit.

| Mức cô lập | Đọc bẩn | Đọc không lặp lại | Bóng ma (phantom) |
|---|---|---|---|
| READ UNCOMMITTED | có thể xảy ra | có thể | có thể |
| READ COMMITTED (mặc định của SQL Server, PostgreSQL, Oracle) | không | có thể | có thể |
| REPEATABLE READ (mặc định của MySQL InnoDB) | không | không | có thể (theo chuẩn SQL) |
| SERIALIZABLE | không | không | không |

Chat không giảng cột "bóng ma" và mức mặc định, nhưng file 13 có cả hai: slide gọi là **hàng ảo** (phantom read), bảng ở
trang 44, mặc định ở trang 45. Slide còn lưu ý: bảng chỉ là mức đảm bảo tối thiểu của chuẩn, HQT được phép chặt hơn
(PostgreSQL không bao giờ cho đọc bẩn; Repeatable Read của PostgreSQL ngăn luôn hàng ảo, trang 44, 49); ngoài ba hiện
tượng còn **mất cập nhật** (lost update), chuẩn SQL-92 không liệt kê và Read Committed không ngăn được (trang 37–38).

Chat 5 (11 bài 3NF/BCNF ở slide 48) đã chép và giải trong `BuoiHoc/2026-10-23_PhanRa_BCNF_3NF/GhiChep.md`.

---

## F. Bài chỉ còn lời giải, không còn đề

- **Class / Teaches / Instructor** (chat 3 lượt 1, 5): bộ đề của Đại học Washington, ví dụ "tên các lớp có giảng viên
  dạy" hay "2 lớp của giảng viên có họ lớn nhất". Lần nộp bị WA vì chọn thừa cột. Bài học: chỉ SELECT đúng các cột
  output yêu cầu.
- **Instructor bắt đầu dạy trong 20 năm gần đây** (chat 3 lượt 10): ví dụ trong đề viết từ năm 2017 nên các mốc ngày
  lệch với hiện tại. Gemini thử `started_on >= DATE_SUB(CURDATE(), INTERVAL 20 YEAR)` và vài biến thể; không rõ kết quả.
- **Lược đồ QLDA** (chat 4): hai câu không có đề. Đề dưới đây là đề suy ra từ lời giải.

```sql
-- Tên nhân viên tham gia hơn 2 đề án đặt ở TP.HCM
SELECT nv.TENNV
FROM NHANVIEN nv
JOIN PHANCONG pc ON nv.MANV = pc.MA_NVIEN
JOIN DEAN da     ON pc.MADA = da.MADA
WHERE da.DDIEM_DA LIKE N'%TP.HCM%'
GROUP BY nv.MANV, nv.TENNV
HAVING COUNT(DISTINCT da.MADA) > 2;

-- Phòng có lương trung bình > 30000: tên phòng và số đề án phòng chủ trì, sắp tăng theo số đề án
SELECT pb.TENPHG, COUNT(DISTINCT da.MADA) AS SoLuongDeAn
FROM PHONGBAN pb
JOIN NHANVIEN nv ON pb.MAPHG = nv.PHG
LEFT JOIN DEAN da ON pb.MAPHG = da.PHONG
GROUP BY pb.MAPHG, pb.TENPHG
HAVING AVG(nv.LUONG) > 30000
ORDER BY COUNT(DISTINCT da.MADA) ASC;
```

Ở câu thứ hai, nối NHANVIEN với DEAN làm mỗi nhân viên lặp lại k lần (k = số đề án của phòng). Mọi nhân viên trong
phòng lặp cùng số lần nên `AVG(LUONG)` không đổi; còn đếm đề án thì phải dùng `COUNT(DISTINCT ...)`.
