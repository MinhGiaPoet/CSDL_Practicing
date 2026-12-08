# Đề bài Thực hành SQL - ATTT TN

DB-Lab PTIT, mã CST-0684, ngày 30/10/2026. Tài liệu có 27/30 câu, chỉ có đề, không có lời giải.

Tên bảng, tên cột, kiểu dữ liệu, dữ liệu mẫu và điều kiện giữ theo đề. Phần lời văn được viết lại cho gọn, không phải nguyên văn. Các dòng "Ghi chú" là của người soạn, không có trong đề. Nhãn MySQL / SQL Server là loại CSDL trang chọn sẵn cho câu đó.

## Ba câu không có đề

Chưa mở đề trước khi ca thi đóng, chỉ biết tiêu đề:

- Câu 1: Not boring movie (SELECT)
- Câu 22: Consecutive number (SELECT)
- Câu 23: Delete duplicate emails (DELETE)

## CSDL chung cho câu 14, 15, 16, 27, 28, 29, 30

- `Class` (khóa học): dept VARCHAR(6) mã phòng ban, number INTEGER số hiệu, title VARCHAR(75) tiêu đề
- `Instructor` (giảng viên): username VARCHAR(8) tài khoản, fname VARCHAR(50) tên, lname VARCHAR(50) họ, started_on CHAR(10) ngày bắt đầu làm việc
- `Teaches` (ai dạy khóa nào): username VARCHAR(8), dept VARCHAR(6), number INTEGER

Dữ liệu thấy khi chạy thử trên trang (đề không in sẵn):

**Instructor**

| username | fname | lname | started_on |
| --- | --- | --- | --- |
| djw | David | Wetherall | 1999-07-01 |
| levy | Hank | Levy | 1988-04-01 |
| tom | Tom | Anderson | 1997-10-01 |
| zahorjan | John | Zahorjan | 1985-01-01 |

**Class**

| dept | number | title |
| --- | --- | --- |
| CSE | 378 | Machine Organization and Assembly Language |
| CSE | 451 | Introduction to Operating Systems |
| CSE | 461 | Introduction to Computer Communication Networks |

## Câu 2. Movie rating

*CSDL mặc định: MySQL*

- `Movies`: movie_id int (khóa chính), title varchar
- `Users`: user_id int (khóa chính), name varchar (không trùng)
- `MovieRating`: movie_id int, user_id int, rating int, created_at date. Khóa chính (movie_id, user_id)

**Yêu cầu:**

1. Tên người dùng đánh giá nhiều phim nhất; nếu bằng nhau lấy tên nhỏ hơn theo thứ tự từ điển.
2. Tên phim có điểm trung bình cao nhất trong tháng 2/2020; nếu bằng nhau lấy tên nhỏ hơn theo thứ tự từ điển.

Trả về một cột duy nhất `results` (dòng 1 là người dùng, dòng 2 là phim).

**Movies**

| movie_id | title |
| --- | --- |
| 1 | Avengers |
| 2 | Frozen 2 |
| 3 | Joker |

**Users**

| user_id | name |
| --- | --- |
| 1 | Daniel |
| 2 | Monica |
| 3 | Maria |
| 4 | James |

**MovieRating**

| movie_id | user_id | rating | created_at |
| --- | --- | --- | --- |
| 1 | 1 | 3 | 2020-01-12 |
| 1 | 2 | 4 | 2020-02-11 |
| 1 | 3 | 2 | 2020-02-12 |
| 1 | 4 | 1 | 2020-01-01 |
| 2 | 1 | 5 | 2020-02-17 |
| 2 | 2 | 2 | 2020-02-01 |
| 2 | 3 | 2 | 2020-03-01 |
| 3 | 1 | 3 | 2020-02-22 |
| 3 | 2 | 4 | 2020-02-25 |

**Output**

| results |
| --- |
| Daniel |
| Frozen 2 |

## Câu 3. Tổng doanh số bán hàng của từng danh mục, mỗi mùa một cột riêng

*CSDL mặc định: SQL Server*

- `Trends`: id INT, category VARCHAR(20), season VARCHAR(20), sales INT

**Yêu cầu:** Tính tổng doanh số của từng danh mục, tách thành 4 cột theo mùa. Mùa không có doanh số thì ghi 0.

**Trends**

| id | category | season | sales |
| --- | --- | --- | --- |
| 1 | Tops | Spring | 5000 |
| 2 | Tops | Summer | 6000 |
| 3 | Tops | Winter | 3000 |
| 4 | Bottoms | Summer | 4000 |
| 5 | Bottoms | Fall | 3500 |
| 6 | Shoes | Spring | 2500 |
| 7 | Shoes | Winter | 2000 |

**Output**

| category | spring_sales | summer_sales | fall_sales | winter_sales |
| --- | --- | --- | --- | --- |
| Tops | 5000 | 6000 | 0 | 3000 |
| Bottoms | 0 | 4000 | 3500 | 0 |
| Shoes | 2500 | 0 | 0 | 2000 |

## Câu 4. Tìm các tác phẩm nghệ thuật được trưng bày

*CSDL mặc định: MySQL*

- `Artworks`: ArtworkID INT, Title VARCHAR(50), CreationYear INT, ArtistID INT
- `Exhibitions`: ExhibitionID INT, ArtworkID INT

**Yêu cầu:** Liệt kê các tác phẩm được trưng bày cùng với tác phẩm tên 'Sunflowers'.

**Output ví dụ**

| Title |
| --- |
| Starry Night |
| Wheat Field with Cypresses |

> **Ghi chú:** Đề không cho dữ liệu đầu vào mẫu.

## Câu 5. Tổng doanh thu từ thuê bao di động và băng thông rộng trong tháng trước

*CSDL mặc định: MySQL*

- `mobile_subscribers`: id INT (khóa chính), name VARCHAR(50), subscription_fee FLOAT, date DATE
- `broadband_subscribers`: id INT (khóa chính), name VARCHAR(50), subscription_fee FLOAT, date DATE

`subscription_fee` là phí hàng tháng, `date` là ngày bắt đầu đăng ký dịch vụ.

**Yêu cầu:** Tính tổng doanh thu của cả hai loại thuê bao trong tháng 3/2025.

**Output**

| num_revenue |
| --- |
| 1275 |

> **Ghi chú:** Tiêu đề ghi "tháng trước" nhưng phần yêu cầu ghi rõ tháng 3/2025.

## Câu 6. Hiển thị số liệu giới tính cho từng công ty, bao gồm tỷ lệ nhân viên nữ và nam

*CSDL mặc định: MySQL*

- `companies`: company_id INT (khóa chính), company_name VARCHAR(255)
- `departments`: dept_id INT (khóa chính), dept_name VARCHAR(255), company_id INT → companies
- `employees`: employee_id INT (khóa chính), employee_name VARCHAR(255), dept_id INT → departments, gender VARCHAR(10) (ví dụ 'Male', 'Female')

**Yêu cầu:** Tính phần trăm nhân viên nữ và nam của từng công ty, là số thực từ 0 đến 100.

Cột output: `company_name`, `female_percentage`, `male_percentage`.

> **Ghi chú:** Đề không có output mẫu và không nói làm tròn mấy chữ số.

## Câu 7. 5 nhà cung cấp năng lượng gió hàng đầu khu vực Midwest, Quý 2 năm 2021

*CSDL mặc định: MySQL*

- `region`: id INT (khóa chính), name VARCHAR(50)
- `provider`: id INT (khóa chính), name VARCHAR(50), region_id INT (vùng hoạt động)
- `renewable_source`: id INT (khóa chính), name VARCHAR(50) ("Solar", "Wind"...), provider_id INT
- `power_generation`: id INT (khóa chính), date DATE, source_id INT, power_generated INT (kWh hoặc tương đương)

**Yêu cầu:** Tìm 3 nhà cung cấp điện gió có tổng lượng điện cao nhất ở vùng Midwest, từ 01/04 đến 30/06/2021. Sắp xếp giảm dần theo tổng lượng điện.

Cột output: `provider_name`, `total_power_generated`.

> **Ghi chú:** Tiêu đề ghi 5 nhà cung cấp nhưng phần nhiệm vụ yêu cầu 3.

## Câu 8. Khách hàng có tổng chi tiêu lớn và có đơn giá trị cao trong năm 2024

*CSDL mặc định: MySQL*

- `Customer`: CustID INT (khóa chính), CustomerName VARCHAR(100), City VARCHAR(50)
- `SaleOrder`: OrderID INT (khóa chính), CustID INT → Customer, OrderDate DATE, TotalAmount DECIMAL(10,2)

Liệt kê `CustID`, `CustomerName`, `TotalSpent` của khách thỏa cả hai điều kiện:

**Yêu cầu:**

1. Tổng tiền tất cả đơn hàng (mọi năm) ≥ 1000.
2. Có ít nhất một đơn trong năm 2024 với TotalAmount ≥ 500.

**Customer**

| CustID | CustomerName | City |
| --- | --- | --- |
| 1 | Nguyen Van A | Ha Noi |
| 2 | Tran Thi B | Da Nang |
| 3 | Le Van C | HCMC |
| 4 | Pham Thi D | Hai Phong |

**SaleOrder**

| OrderID | CustID | OrderDate | TotalAmount |
| --- | --- | --- | --- |
| 101 | 1 | 2023-12-20 | 400.00 |
| 102 | 1 | 2024-02-10 | 650.00 |
| 103 | 2 | 2024-01-05 | 480.00 |
| 104 | 2 | 2024-03-01 | 520.00 |
| 105 | 3 | 2024-05-20 | 450.00 |
| 106 | 3 | 2023-11-11 | 300.00 |
| 107 | 4 | 2024-07-15 | 900.00 |

**Output**

| CustID | CustomerName | TotalSpent |
| --- | --- | --- |
| 1 | Nguyen Van A | 1050.00 |
| 2 | Tran Thi B | 1000.00 |

## Câu 9. Khách hàng chi tiêu lớn nhưng không có đơn bị hủy

*CSDL mặc định: MySQL*

- `Customer`: CustID INT (khóa chính), CustomerName VARCHAR(100), City VARCHAR(50)
- `SaleOrder`: OrderID INT (khóa chính), CustID INT → Customer, OrderDate DATE, Status ENUM/VARCHAR ('NEW', 'PAID', 'CANCELLED'), TotalAmount DECIMAL(10,2)

Liệt kê `CustID`, `CustomerName`, `TotalSpent` của khách thỏa cả hai điều kiện:

**Yêu cầu:**

1. Tổng tiền các đơn trong năm 2024 ≥ 1000.
2. Không có đơn nào trong năm 2024 có Status = 'CANCELLED'.

**Customer**

| CustID | CustomerName | City |
| --- | --- | --- |
| 1 | Nguyen Van A | Ha Noi |
| 2 | Tran Thi B | Da Nang |
| 3 | Le Van C | HCMC |

**SaleOrder**

| OrderID | CustID | OrderDate | Status | TotalAmount |
| --- | --- | --- | --- | --- |
| 101 | 1 | 2024-01-10 | PAID | 600.00 |
| 102 | 1 | 2024-03-05 | PAID | 500.00 |
| 103 | 2 | 2024-02-20 | CANCELLED | 700.00 |
| 104 | 2 | 2024-04-01 | PAID | 400.00 |
| 105 | 3 | 2023-12-25 | PAID | 1000.00 |

**Output**

| CustID | CustomerName | TotalSpent |
| --- | --- | --- |
| 1 | Nguyen Van A | 1100.00 |

## Câu 10. Đề 1 - câu 7

*CSDL mặc định: MySQL*

- `KHACHHANG`: MAKH NVARCHAR(5), TENKH NVARCHAR(30) NOT NULL, DIACHI NVARCHAR(50), DT NVARCHAR(10), EMAIL NVARCHAR(30)
- `VATTU`: MAVT NVARCHAR(5), TENVT NVARCHAR(30) NOT NULL, DVT NVARCHAR(20), GIAMUA INT (> 0), SLTON INT (≥ 0)
- `HOADON`: MAHD NVARCHAR(10), NGAY DATE NOT NULL, MAKH NVARCHAR(5) → KHACHHANG, TONGTG INT
- `CHITIETHOADON`: MAHD NVARCHAR(10) → HOADON, MAVT NVARCHAR(5) → VATTU, SL INT (> 0), KHUYENMAI INT, GIABAN INT

**Yêu cầu:** Thống kê các vật tư kèm tổng tiền đã bán trong khoảng tháng 02/2024 đến 04/2024 (ghi 0 nếu chưa bán), sắp xếp theo tên vật tư.

**Output ví dụ**

| MAVT | TENVT | TONGTIEN_DABAN |
| --- | --- | --- |
| VT01 | Balo | 35000 |
| VT03 | Bàn | 32000 |
| VT02 | Bút | 40000 |
| VT04 | Giấy | 0 |
| VT05 | Sổ | 0 |

> **Ghi chú:** Đề không cho dữ liệu đầu vào mẫu và không nói cách tính KHUYENMAI.

## Câu 11. Big Countries

*CSDL mặc định: SQL Server*

- `World`: name varchar (khóa chính), continent varchar, area int, population int, gdp bigint

**Yêu cầu:** Nước "lớn" là nước có diện tích ≥ 3.000.000 km² hoặc dân số ≥ 25.000.000 người. Tìm `name`, `population`, `area` của các nước lớn, thứ tự bất kỳ.

Theo lời giải thích trong đề, output mẫu gồm Afghanistan (dân số 25.500.100) và Algeria (dân số 37.100.000, diện tích 2.381.741).

**Dữ liệu thấy khi chạy thử trên trang**

| name | continent | area | population | gdp |
| --- | --- | --- | --- | --- |
| Bhutan | Asia | 38394 | 754394 | 2660500000 |
| Fiji | Oceania | 18274 | 926276 | 5498000000 |
| Iceland | Europe | 103000 | 364134 | 24120000000 |
| Malta | Europe | 316 | 514564 | 15386000000 |
| Monaco | Europe | 2 | 39242 | 6960000000 |

> **Ghi chú:** Bảng input/output mẫu trên trang là ảnh nên không lấy được.

## Câu 12. Replace Employee ID with unique identify

*CSDL mặc định: SQL Server*

- `Employees`: id int (khóa chính), name varchar
- `EmployeeUNI`: id int, unique_id int. Khóa chính (id, unique_id)

**Yêu cầu:** Hiển thị `unique_id` của mỗi nhân viên, ai không có thì hiện null. Thứ tự bất kỳ.

**Output (theo lời giải thích)**

| unique_id | name |
| --- | --- |
| null | Alice |
| null | Bob |
| 2 | Meir |
| 3 | Winston |
| 1 | Jonathan |

> **Ghi chú:** Bảng input/output mẫu trên trang là ảnh; kết quả trên ghép từ lời giải thích và lần chạy thử.

## Câu 13. Average time of process per machine

*CSDL mặc định: SQL Server*

- `Activity`: machine_id, process_id, activity_type ENUM('start', 'end'), timestamp float (giây). Khóa chính (machine_id, process_id, activity_type)

Các máy chạy cùng số lượng tiến trình. Thời gian của một tiến trình = timestamp lúc 'end' − timestamp lúc 'start'.

**Yêu cầu:** Tìm thời gian trung bình mỗi máy chạy xong một tiến trình. Trả về `machine_id` và `processing_time`, làm tròn 3 chữ số thập phân.

**Dữ liệu mẫu (gộp start/end trên một dòng)**

| machine_id | process_id | start | end |
| --- | --- | --- | --- |
| 0 | 0 | 0.712 | 1.520 |
| 0 | 1 | 3.140 | 4.120 |
| 1 | 0 | 0.550 | 1.550 |
| 1 | 1 | 0.430 | 1.420 |
| 2 | 0 | 4.100 | 4.512 |
| 2 | 1 | 2.500 | 5.000 |

**Output**

| machine_id | processing_time |
| --- | --- |
| 0 | 0.894 |
| 1 | 0.995 |
| 2 | 1.456 |

> **Ghi chú:** Bảng mẫu trên trang là ảnh; số liệu trên ghép từ lời giải thích. Trong bảng thật, start và end là hai dòng riêng.

## Câu 14. Liệt kê 2 khóa học theo tên giảng viên (sắp xếp tăng dần)

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Liệt kê 2 khóa học, sắp xếp theo tên giảng viên tăng dần.

**Output ví dụ**

| username | dept | number | title |
| --- | --- | --- | --- |
| djw | CSE | 461 | Introduction to Computer Communication Networks |
| levy | CSE | 451 | Introduction to Operating Systems |

## Câu 15. Chuẩn hóa tên các khóa học

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Cắt tên mỗi khóa học còn 12 ký tự.

**Output**

| dept | number | short_title |
| --- | --- | --- |
| CSE | 378 | Machine Orga |
| CSE | 451 | Introduction |
| CSE | 461 | Introduction |

## Câu 16. Những instructors bắt đầu dạy vào hoặc sau ngày 1 tháng 1 của 20 năm trước

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Tìm các giảng viên bắt đầu dạy từ ngày 1/1 của 20 năm trước trở đi.

**Output**

| username | fname | lname | started_on |
| --- | --- | --- | --- |
| djw | David | Wetherall | 1999-07-01 |
| tom | Tom | Anderson | 1997-10-01 |

> **Ghi chú:** Đề không nói "20 năm trước" tính từ năm nào.

## Câu 17. Confirmation Rate

*CSDL mặc định: MySQL*

- `Signups`: user_id (không trùng), time_stamp (thời điểm đăng ký)
- `Confirmations`: user_id → Signups, time_stamp, action ENUM('confirmed', 'timeout'). Khóa chính (user_id, time_stamp)

Tỷ lệ xác nhận = số yêu cầu 'confirmed' / tổng số yêu cầu xác nhận. Người không có yêu cầu nào thì tỷ lệ là 0.

**Yêu cầu:** Tính tỷ lệ xác nhận của mỗi người dùng, làm tròn 2 chữ số thập phân.

**Kết quả mẫu (theo lời giải thích)**

| user_id | Số yêu cầu | confirmed | timeout | Tỷ lệ |
| --- | --- | --- | --- | --- |
| 6 | 0 | 0 | 0 | 0.00 |
| 3 | 2 | 0 | 2 | 0.00 |
| 7 | 3 | 3 | 0 | 1.00 |
| 2 | 2 | 1 | 1 | 0.50 |

> **Ghi chú:** Bảng input/output mẫu trên trang là ảnh, nên không có tên cột output chính xác.

## Câu 18. Customer who bought all product

*CSDL mặc định: MySQL*

- `Customer`: customer_id int (NOT NULL), product_key int → Product. Có thể có dòng trùng lặp
- `Product`: product_key int (khóa chính)

**Yêu cầu:** Tìm các `customer_id` đã mua tất cả sản phẩm trong bảng Product. Thứ tự bất kỳ.

**Customer**

| customer_id | product_key |
| --- | --- |
| 1 | 5 |
| 2 | 6 |
| 3 | 5 |
| 3 | 6 |
| 1 | 6 |

**Product**

| product_key |
| --- |
| 5 |
| 6 |

**Output**

| customer_id |
| --- |
| 1 |
| 3 |

## Câu 19. Average Selling Price

*CSDL mặc định: MySQL*

- `Prices`: product_id int, start_date date, end_date date, price int. Khóa chính (product_id, start_date, end_date); các khoảng ngày của cùng sản phẩm không chồng nhau
- `UnitsSold`: product_id int, purchase_date date, units int. Có thể có dòng trùng lặp

**Yêu cầu:** Tính `average_price` của mỗi sản phẩm = tổng tiền bán / tổng số lượng bán, làm tròn 2 chữ số thập phân. Sản phẩm chưa bán được thì ghi 0. Thứ tự bất kỳ.

**Prices**

| product_id | start_date | end_date | price |
| --- | --- | --- | --- |
| 1 | 2019-02-17 | 2019-02-28 | 5 |
| 1 | 2019-03-01 | 2019-03-22 | 20 |
| 2 | 2019-02-01 | 2019-02-20 | 15 |
| 2 | 2019-02-21 | 2019-03-31 | 30 |

**UnitsSold**

| product_id | purchase_date | units |
| --- | --- | --- |
| 1 | 2019-02-25 | 100 |
| 1 | 2019-03-01 | 15 |
| 2 | 2019-02-10 | 200 |
| 2 | 2019-03-22 | 30 |

**Output**

| product_id | average_price |
| --- | --- |
| 1 | 6.96 |
| 2 | 16.96 |

## Câu 20. Students and examinations

*CSDL mặc định: MySQL*

- `Students`: student_id int (khóa chính), student_name varchar
- `Subjects`: subject_name varchar (khóa chính)
- `Examinations`: student_id int, subject_name varchar. Không có khóa chính, có thể trùng; mỗi dòng là một lần dự thi

**Yêu cầu:** Đếm số lần mỗi học sinh dự thi từng môn, gồm cả trường hợp 0 lần. Sắp xếp theo student_id rồi subject_name.

**Students**

| student_id | student_name |
| --- | --- |
| 1 | Alice |
| 2 | Bob |
| 13 | John |
| 6 | Alex |

**Subjects**

| subject_name |
| --- |
| Math |
| Physics |
| Programming |

**Examinations**

| student_id | subject_name |
| --- | --- |
| 1 | Math |
| 1 | Physics |
| 1 | Programming |
| 2 | Programming |
| 1 | Physics |
| 1 | Math |
| 13 | Math |
| 13 | Programming |
| 13 | Physics |
| 2 | Math |
| 1 | Math |

**Output**

| student_id | student_name | subject_name | attended_exams |
| --- | --- | --- | --- |
| 1 | Alice | Math | 3 |
| 1 | Alice | Physics | 2 |
| 1 | Alice | Programming | 1 |
| 2 | Bob | Math | 1 |
| 2 | Bob | Physics | 0 |
| 2 | Bob | Programming | 1 |
| 6 | Alex | Math | 0 |
| 6 | Alex | Physics | 0 |
| 6 | Alex | Programming | 0 |
| 13 | John | Math | 1 |
| 13 | John | Physics | 1 |
| 13 | John | Programming | 1 |

## Câu 21. Làm quen với LearnSQL

*CSDL mặc định: MySQL*

**Yêu cầu:** Lấy ra các hướng dẫn từ bảng `learnsql`.

> **Ghi chú:** Đề không mô tả cấu trúc bảng. Khi chạy thử thấy 2 cột `id`, `description` và 7 dòng.

## Câu 24. Find custom referee

*CSDL mặc định: SQL Server*

- `Customer`: id int (khóa chính), name varchar, referee_id int (id của người giới thiệu khách này)

**Yêu cầu:** Tìm tên các khách hàng không do khách có id = 2 giới thiệu. Thứ tự bất kỳ.

**Customer**

| id | name | referee_id |
| --- | --- | --- |
| 1 | Will | null |
| 2 | Jane | null |
| 3 | Alex | 2 |
| 4 | Bill | null |
| 5 | Zack | 1 |
| 6 | Mark | 2 |

**Output**

| name |
| --- |
| Will |
| Jane |
| Bill |
| Zack |

> **Ghi chú:** Đề gốc câu này viết bằng tiếng Anh.

## Câu 25. Recycle and low fat product

*CSDL mặc định: SQL Server*

- `Products`: product_id (khóa chính), low_fats ENUM('Y', 'N'), recyclable ENUM('Y', 'N')

**Yêu cầu:** Tìm ID các sản phẩm vừa ít béo vừa tái chế được. Thứ tự bất kỳ.

Output mẫu trong đề: sản phẩm 1 và 3.

**Dữ liệu thấy khi chạy thử trên trang**

| product_id | low_fats | recyclable |
| --- | --- | --- |
| 10 | N | N |
| 11 | Y | N |
| 12 | N | Y |
| 13 | Y | N |
| 14 | Y | Y |

> **Ghi chú:** Bảng input mẫu trên trang là ảnh nên không lấy được.

## Câu 26. Rising temperature

*CSDL mặc định: SQL Server*

- `Weather`: id (không trùng), recordDate (không trùng), temperature

**Yêu cầu:** Tìm `id` của những ngày có nhiệt độ cao hơn ngày hôm trước. Thứ tự bất kỳ.

**Weather (theo lời giải thích)**

| id | recordDate | temperature |
| --- | --- | --- |
| 1 | 2015-01-01 | 10 |
| 2 | 2015-01-02 | 25 |
| 3 | 2015-01-03 | 20 |
| 4 | 2015-01-04 | 30 |

**Output**

| id |
| --- |
| 2 |
| 4 |

> **Ghi chú:** Bảng mẫu trên trang là ảnh; số liệu trên ghép từ lời giải thích.

## Câu 27. Liệt kê 2 khóa học theo tên giảng viên (sắp xếp theo tên giảm dần)

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Liệt kê 2 khóa học, sắp xếp theo họ giảng viên (`lname`) giảm dần.

> **Ghi chú:** Tiêu đề ghi "tên" nhưng yêu cầu ghi "họ". Phần output ví dụ không có nội dung chữ.

## Câu 28. Tìm các lớp học đang được mở

*CSDL mặc định: SQL Server*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Liệt kê tất cả khóa học đang có giảng viên dạy. Chỉ hiển thị cột `title`.

**Output**

| title |
| --- |
| Machine Organization and Assembly Language |
| Introduction to Operating Systems |
| Introduction to Computer Communication Net |

> **Ghi chú:** Dòng cuối bị cắt ngắn ngay trong đề.

## Câu 29. Tìm firstname của Instructor

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Tìm tên (first name) của giảng viên có tên đăng nhập 'zahorjan'.

**Output**

| fname |
| --- |
| John |

## Câu 30. Các khóa học cấp độ 400 (4xx) của CSE đang mở là gì

*CSDL mặc định: MySQL*

Dùng CSDL chung Class – Instructor – Teaches (xem đầu tài liệu).

**Yêu cầu:** Tìm các khóa học cấp độ 400 (số hiệu 4xx) của CSE đang được mở.

**Output**

| dept | number | title |
| --- | --- | --- |
| CSE | 451 | Introduction to Operating Systems |
| CSE | 461 | Introduction to Computer Communic |

> **Ghi chú:** Dòng cuối bị cắt ngắn ngay trong đề.
