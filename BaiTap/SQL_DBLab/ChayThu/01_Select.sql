-- Nhóm SELECT, dữ liệu lấy từ ví dụ trong đề
DROP DATABASE IF EXISTS t1; CREATE DATABASE t1 CHARACTER SET utf8mb4; USE t1;

-- A1 Not boring movie. Mong đợi: 5 House card 9.1 ; 1 War 8.9
CREATE TABLE Cinema(id INT PRIMARY KEY, movie VARCHAR(50), description VARCHAR(50), rating FLOAT);
INSERT INTO Cinema VALUES (1,'War','great 3D',8.9),(2,'Science','fiction',8.5),(3,'irish','boring',6.2),(4,'Ice song','Fantacy',8.6),(5,'House card','Interesting',9.1);
SELECT '--A1' AS t;
SELECT * FROM Cinema WHERE id % 2 = 1 AND description != 'boring' ORDER BY rating DESC;

-- A2 Movie rating. Mong đợi: Daniel ; Frozen 2
CREATE TABLE Movies(movie_id INT PRIMARY KEY, title VARCHAR(50));
CREATE TABLE Users(user_id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE MovieRating(movie_id INT, user_id INT, rating INT, created_at DATE, PRIMARY KEY(movie_id,user_id));
INSERT INTO Movies VALUES (1,'Avengers'),(2,'Frozen 2'),(3,'Joker');
INSERT INTO Users VALUES (1,'Daniel'),(2,'Monica'),(3,'Maria'),(4,'James');
INSERT INTO MovieRating VALUES (1,1,3,'2020-01-12'),(1,2,4,'2020-02-11'),(1,3,2,'2020-02-12'),(1,4,1,'2020-01-01'),
 (2,1,5,'2020-02-17'),(2,2,2,'2020-02-01'),(2,3,2,'2020-03-01'),(3,1,3,'2020-02-22'),(3,2,4,'2020-02-25');
SELECT '--A2' AS t;
(SELECT u.name AS results FROM Users u JOIN MovieRating r ON u.user_id = r.user_id
 GROUP BY u.user_id, u.name ORDER BY COUNT(*) DESC, u.name LIMIT 1)
UNION ALL
(SELECT m.title FROM Movies m JOIN MovieRating r ON m.movie_id = r.movie_id
 WHERE r.created_at >= '2020-02-01' AND r.created_at < '2020-03-01'
 GROUP BY m.movie_id, m.title ORDER BY AVG(r.rating) DESC, m.title LIMIT 1);

-- A3 Trends. Mong đợi: Tops 5000 6000 0 3000 ; Bottoms 0 4000 3500 0 ; Shoes 2500 0 0 2000
CREATE TABLE Trends(id INT PRIMARY KEY, category VARCHAR(20), season VARCHAR(20), sales INT);
INSERT INTO Trends VALUES (1,'Tops','Spring',5000),(2,'Tops','Summer',6000),(3,'Tops','Winter',3000),(4,'Bottoms','Summer',4000),(5,'Bottoms','Fall',3500),(6,'Shoes','Spring',2500),(7,'Shoes','Winter',2000);
SELECT '--A3' AS t;
SELECT category,
       SUM(CASE WHEN season = 'Spring' THEN sales ELSE 0 END) AS spring_sales,
       SUM(CASE WHEN season = 'Summer' THEN sales ELSE 0 END) AS summer_sales,
       SUM(CASE WHEN season = 'Fall'   THEN sales ELSE 0 END) AS fall_sales,
       SUM(CASE WHEN season = 'Winter' THEN sales ELSE 0 END) AS winter_sales
FROM Trends GROUP BY category;

-- A4 Artworks (dữ liệu tự tạo). Mong đợi: Starry Night ; Wheat Field with Cypresses (mỗi tên 1 lần)
CREATE TABLE Artworks(ArtworkID INT PRIMARY KEY, Title VARCHAR(50), CreationYear INT, ArtistID INT);
CREATE TABLE Exhibitions(ExhibitionID INT, ArtworkID INT);
INSERT INTO Artworks VALUES (1,'Sunflowers',1888,1),(2,'Starry Night',1889,1),(3,'Wheat Field with Cypresses',1889,1),(4,'Mona Lisa',1503,2);
INSERT INTO Exhibitions VALUES (1,1),(1,2),(2,1),(2,3),(2,2),(3,4);
SELECT '--A4' AS t;
SELECT DISTINCT a.Title FROM Artworks a JOIN Exhibitions e ON a.ArtworkID = e.ArtworkID
WHERE e.ExhibitionID IN (SELECT e2.ExhibitionID FROM Exhibitions e2 JOIN Artworks a2 ON e2.ArtworkID = a2.ArtworkID WHERE a2.Title = 'Sunflowers')
  AND a.Title <> 'Sunflowers';

-- A6 Gender (tự tạo). Mong đợi: A 50/50 ; B 0/100 (chạy cả bản SUM và bản AVG của Gemini)
CREATE TABLE companies(company_id INT PRIMARY KEY, company_name VARCHAR(255));
CREATE TABLE departments(dept_id INT PRIMARY KEY, dept_name VARCHAR(255), company_id INT);
CREATE TABLE employees(employee_id INT PRIMARY KEY, employee_name VARCHAR(255), dept_id INT, gender VARCHAR(10));
INSERT INTO companies VALUES (1,'A'),(2,'B');
INSERT INTO departments VALUES (10,'IT',1),(11,'HR',1),(20,'IT',2);
INSERT INTO employees VALUES (1,'e1',10,'Female'),(2,'e2',10,'Male'),(3,'e3',11,'Female'),(4,'e4',11,'Male'),(5,'e5',20,'Male'),(6,'e6',20,'Male'),(7,'e7',20,'Male');
SELECT '--A6' AS t;
SELECT c.company_name,
       SUM(e.gender = 'Female') * 100.0 / COUNT(*) AS female_percentage,
       SUM(e.gender = 'Male')   * 100.0 / COUNT(*) AS male_percentage
FROM companies c JOIN departments d ON c.company_id = d.company_id
JOIN employees e ON d.dept_id = e.dept_id
GROUP BY c.company_id, c.company_name;
SELECT c.company_name, AVG(e.gender='Female')*100 AS female_percentage, AVG(e.gender='Male')*100 AS male_percentage
FROM companies c JOIN departments d ON c.company_id = d.company_id JOIN employees e ON d.dept_id = e.dept_id GROUP BY c.company_name;

-- A7 Wind Midwest Q2/2021 (tự tạo). Mong đợi: P3 900 ; P1 500 ; P2 300 (P4 ngoài Midwest, P5 Solar)
CREATE TABLE region(id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE provider(id INT PRIMARY KEY, name VARCHAR(50), region_id INT);
CREATE TABLE renewable_source(id INT PRIMARY KEY, name VARCHAR(50), provider_id INT);
CREATE TABLE power_generation(id INT PRIMARY KEY, date DATE, source_id INT, power_generated INT);
INSERT INTO region VALUES (1,'Midwest'),(2,'West');
INSERT INTO provider VALUES (1,'P1',1),(2,'P2',1),(3,'P3',1),(4,'P4',2),(5,'P5',1),(6,'P6',1);
INSERT INTO renewable_source VALUES (1,'Wind',1),(2,'Wind',2),(3,'Wind',3),(4,'Wind',4),(5,'Solar',5),(6,'Wind',6);
INSERT INTO power_generation VALUES (1,'2021-04-01',1,200),(2,'2021-06-30',1,300),(3,'2021-05-05',2,300),(4,'2021-05-05',3,900),
 (5,'2021-05-05',4,5000),(6,'2021-05-05',5,5000),(7,'2021-07-01',6,9999),(8,'2021-04-10',6,100);
SELECT '--A7' AS t;
SELECT p.name AS provider_name, SUM(pg.power_generated) AS total_power_generated
FROM provider p
JOIN region r ON p.region_id = r.id
JOIN renewable_source rs ON rs.provider_id = p.id
JOIN power_generation pg ON pg.source_id = rs.id
WHERE r.name = 'Midwest' AND rs.name = 'Wind' AND pg.date BETWEEN '2021-04-01' AND '2021-06-30'
GROUP BY p.id, p.name
ORDER BY total_power_generated DESC
LIMIT 3;

-- A5 num_revenue (tự tạo). Mong đợi: 1275 (500+300 di động tháng 3, 475 băng rộng tháng 3)
CREATE TABLE mobile_subscribers(id INT PRIMARY KEY, name VARCHAR(50), subscription_fee FLOAT, date DATE);
CREATE TABLE broadband_subscribers(id INT PRIMARY KEY, name VARCHAR(50), subscription_fee FLOAT, date DATE);
INSERT INTO mobile_subscribers VALUES (1,'a',500,'2025-03-02'),(2,'b',300,'2025-03-31'),(3,'c',999,'2025-02-28');
INSERT INTO broadband_subscribers VALUES (1,'x',475,'2025-03-15'),(2,'y',888,'2025-04-01');
SELECT '--A5' AS t;
SELECT SUM(subscription_fee) AS num_revenue FROM (
  SELECT subscription_fee FROM mobile_subscribers WHERE date >= '2025-03-01' AND date < '2025-04-01'
  UNION ALL
  SELECT subscription_fee FROM broadband_subscribers WHERE date >= '2025-03-01' AND date < '2025-04-01'
) t;

-- A8. Mong đợi: 1 Nguyen Van A 1050.00 ; 2 Tran Thi B 1000.00
CREATE TABLE Customer(CustID INT PRIMARY KEY, CustomerName VARCHAR(100), City VARCHAR(50));
CREATE TABLE SaleOrder(OrderID INT PRIMARY KEY, CustID INT, OrderDate DATE, TotalAmount DECIMAL(10,2));
INSERT INTO Customer VALUES (1,'Nguyen Van A','Ha Noi'),(2,'Tran Thi B','Da Nang'),(3,'Le Van C','HCMC'),(4,'Pham Thi D','Hai Phong');
INSERT INTO SaleOrder VALUES (101,1,'2023-12-20',400),(102,1,'2024-02-10',650),(103,2,'2024-01-05',480),(104,2,'2024-03-01',520),(105,3,'2024-05-20',450),(106,3,'2023-11-11',300),(107,4,'2024-07-15',900);
SELECT '--A8' AS t;
SELECT c.CustID, c.CustomerName, SUM(o.TotalAmount) AS TotalSpent
FROM Customer c JOIN SaleOrder o ON c.CustID = o.CustID
GROUP BY c.CustID, c.CustomerName
HAVING SUM(o.TotalAmount) >= 1000
   AND SUM(CASE WHEN YEAR(o.OrderDate) = 2024 AND o.TotalAmount >= 500 THEN 1 ELSE 0 END) > 0;

-- A9. Mong đợi: 1 Nguyen Van A 1100.00
DROP TABLE SaleOrder;
CREATE TABLE SaleOrder(OrderID INT PRIMARY KEY, CustID INT, OrderDate DATE, Status VARCHAR(20), TotalAmount DECIMAL(10,2));
INSERT INTO SaleOrder VALUES (101,1,'2024-01-10','PAID',600),(102,1,'2024-03-05','PAID',500),(103,2,'2024-02-20','CANCELLED',700),(104,2,'2024-04-01','PAID',400),(105,3,'2023-12-25','PAID',1000);
SELECT '--A9' AS t;
SELECT c.CustID, c.CustomerName, SUM(o.TotalAmount) AS TotalSpent
FROM Customer c JOIN SaleOrder o ON c.CustID = o.CustID
WHERE YEAR(o.OrderDate) = 2024
GROUP BY c.CustID, c.CustomerName
HAVING SUM(o.TotalAmount) >= 1000
   AND SUM(CASE WHEN o.Status = 'CANCELLED' THEN 1 ELSE 0 END) = 0;

-- A13 Average Selling Price (LeetCode 1251 ví dụ + 1 sản phẩm không bán). Mong đợi: 1 6.96 ; 2 16.96 ; 3 0
CREATE TABLE Prices(product_id INT, start_date DATE, end_date DATE, price INT);
CREATE TABLE UnitsSold(product_id INT, purchase_date DATE, units INT);
INSERT INTO Prices VALUES (1,'2019-02-17','2019-02-28',5),(1,'2019-03-01','2019-03-22',20),(2,'2019-02-01','2019-02-20',15),(2,'2019-02-21','2019-03-31',30),(3,'2019-02-21','2019-03-31',30);
INSERT INTO UnitsSold VALUES (1,'2019-02-25',100),(1,'2019-03-01',15),(2,'2019-02-10',200),(2,'2019-03-22',30);
SELECT '--A13' AS t;
SELECT p.product_id, IFNULL(ROUND(SUM(p.price * u.units) / SUM(u.units), 2), 0) AS average_price
FROM Prices p LEFT JOIN UnitsSold u
  ON p.product_id = u.product_id AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;

-- A11 Managers with at least 5 direct reports. Mong đợi: John
CREATE TABLE Employee(id INT PRIMARY KEY, name VARCHAR(50), department VARCHAR(10), managerId INT);
INSERT INTO Employee VALUES (101,'John','A',NULL),(102,'Dan','A',101),(103,'James','A',101),(104,'Amy','A',101),(105,'Anne','A',101),(106,'Ron','B',101);
SELECT '--A11' AS t;
SELECT m.name FROM Employee e JOIN Employee m ON e.managerId = m.id GROUP BY m.id, m.name HAVING COUNT(*) >= 5;
