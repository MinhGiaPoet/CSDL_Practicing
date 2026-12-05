-- Nhóm UPDATE / DELETE / INSERT (dữ liệu tự tạo, có ghi kết quả mong đợi). Bảng Payment của bài B5 đặt tên Payment2 vì trùng với bài B2.
DROP DATABASE IF EXISTS t2; CREATE DATABASE t2 CHARACTER SET utf8mb4; USE t2;

-- B1: nhân viên 1 (COMPLETED 60000) tăng; 2 (COMPLETED 30000 + CANCELLED 90000) giữ; 3 không đơn giữ
CREATE TABLE EMPLOYEE(EmpID INT PRIMARY KEY, FullName VARCHAR(100), Dept VARCHAR(50), Salary DECIMAL(10,2));
CREATE TABLE SALEORDER(OrderID INT PRIMARY KEY, EmpID INT, TotalAmount DECIMAL(10,2), Status ENUM('NEW','COMPLETED','CANCELLED'));
INSERT INTO EMPLOYEE VALUES (1,'A','Sales',1000),(2,'B','Sales',1000),(3,'C','IT',1000);
INSERT INTO SALEORDER VALUES (1,1,40000,'COMPLETED'),(2,1,20000,'COMPLETED'),(3,2,30000,'COMPLETED'),(4,2,90000,'CANCELLED');
UPDATE EMPLOYEE e
JOIN (SELECT EmpID FROM SALEORDER WHERE Status = 'COMPLETED' GROUP BY EmpID HAVING SUM(TotalAmount) > 50000) s
  ON e.EmpID = s.EmpID
SET e.Salary = e.Salary * 1.1;
SELECT '--B1 mong đợi 1100,1000,1000' AS t; SELECT * FROM EMPLOYEE;

-- B2: đơn 1 = 300+250 = 550 -> PAID; đơn 2 = 499 -> giữ; đơn 3 không có dòng hàng -> giữ
CREATE TABLE Product(PID INT PRIMARY KEY, Title VARCHAR(100), Price DECIMAL(10,2));
CREATE TABLE Payment(PayID INT PRIMARY KEY, OrderID INT UNIQUE, Status ENUM('PENDING','PAID','FAILED'), PaidAt DATE);
CREATE TABLE OrderItem(OrderID INT, PID INT, Qty INT, PRIMARY KEY(OrderID, PID));
INSERT INTO Product VALUES (1,'x',100),(2,'y',250),(3,'z',499);
INSERT INTO Payment VALUES (1,1,'PENDING',NULL),(2,2,'PENDING',NULL),(3,3,'FAILED',NULL);
INSERT INTO OrderItem VALUES (1,1,3),(1,2,1),(2,3,1);
UPDATE Payment
SET Status = 'PAID', PaidAt = '2025-01-01'
WHERE OrderID IN (SELECT oi.OrderID FROM OrderItem oi JOIN Product p ON oi.PID = p.PID
                  GROUP BY oi.OrderID HAVING SUM(oi.Qty * p.Price) >= 500);
SELECT '--B2 mong đợi chỉ đơn 1 PAID' AS t; SELECT * FROM Payment;

-- B3: KH1 trước 2024 = 300, không đơn 2024 -> xóa; KH2 trước 2024 = 600 -> giữ;
--      KH3 có đơn 2024 -> giữ; KH4 không có đơn nào -> xóa (bản IN/NOT IN của Gemini bỏ sót); KH5 chỉ có đơn 2024 -> giữ
CREATE TABLE Customer(CustID INT PRIMARY KEY, CustomerName VARCHAR(100), City VARCHAR(50), Tier VARCHAR(20));
CREATE TABLE SaleOrder(OrderID INT PRIMARY KEY, CustID INT, OrderDate DATE, TotalAmount DECIMAL(10,2));
CREATE TABLE CustomerArchive(ArchiveID INT PRIMARY KEY, CustID INT, ArchivedAt DATE);
INSERT INTO Customer VALUES (1,'c1','HN',NULL),(2,'c2','HN',NULL),(3,'c3','DN',NULL),(4,'c4','DN',NULL),(5,'c5','DN',NULL);
INSERT INTO SaleOrder VALUES (1,1,'2023-05-01',300),(2,2,'2023-05-01',600),(3,3,'2023-01-01',100),(4,3,'2024-02-01',50),(5,5,'2024-03-01',10);
INSERT INTO CustomerArchive VALUES (11,1,'2025-01-01'),(12,2,'2025-01-01'),(13,3,'2025-01-01'),(14,4,'2025-01-01'),(15,5,'2025-01-01');
CREATE TABLE ca_backup AS SELECT * FROM CustomerArchive;
-- (a) bản Gemini (IN trước-2024 < 500 AND NOT IN 2024): bỏ sót KH4
DELETE FROM CustomerArchive
WHERE CustID IN (SELECT CustID FROM SaleOrder WHERE OrderDate < '2024-01-01' GROUP BY CustID HAVING SUM(TotalAmount) < 500)
  AND CustID NOT IN (SELECT CustID FROM SaleOrder WHERE OrderDate >= '2024-01-01');
SELECT '--B3a (bản Gemini) còn lại: mong đợi 12,13,15 nhưng KH4 vẫn còn' AS t; SELECT * FROM CustomerArchive;
-- (b) bản đề xuất: LEFT JOIN + COALESCE
DELETE FROM CustomerArchive; INSERT INTO CustomerArchive SELECT * FROM ca_backup;
DELETE ca
FROM CustomerArchive ca
LEFT JOIN (SELECT CustID,
                  SUM(CASE WHEN OrderDate <  '2024-01-01' THEN TotalAmount ELSE 0 END) AS TotalBefore2024,
                  SUM(CASE WHEN OrderDate >= '2024-01-01' THEN 1 ELSE 0 END)            AS CountFrom2024
           FROM SaleOrder GROUP BY CustID) s ON ca.CustID = s.CustID
WHERE COALESCE(s.TotalBefore2024, 0) < 500 AND COALESCE(s.CountFrom2024, 0) = 0;
SELECT '--B3b còn lại: mong đợi 12,13,15' AS t; SELECT * FROM CustomerArchive;
-- (c) bản NOT IN phần bù (một câu, không JOIN)
DELETE FROM CustomerArchive; INSERT INTO CustomerArchive SELECT * FROM ca_backup;
DELETE FROM CustomerArchive
WHERE CustID NOT IN (SELECT CustID FROM SaleOrder WHERE CustID IS NOT NULL GROUP BY CustID
                     HAVING SUM(CASE WHEN OrderDate < '2024-01-01' THEN TotalAmount ELSE 0 END) >= 500
                         OR SUM(CASE WHEN OrderDate >= '2024-01-01' THEN 1 ELSE 0 END) > 0);
SELECT '--B3c còn lại: mong đợi 12,13,15' AS t; SELECT * FROM CustomerArchive;

-- B4: KH1 (chi 300) có 3 dòng WELCOME 100 -> giữ dòng mới nhất (H3), xóa H1,H2; dòng WELCOME 50 (H4) giữ vì không trùng;
--      KH2 (chi 2000) có 2 dòng trùng -> giữ cả; KH3 (không có đơn, tổng 0) có 2 dòng trùng -> theo đề (tổng < 1000) thì xóa dòng cũ H8
CREATE TABLE LoyaltyHistory(HistoryID INT PRIMARY KEY, CustID INT, ChangeDate DATE, PointsChange INT, Reason VARCHAR(50));
INSERT INTO SaleOrder VALUES (10,2,'2024-01-01',2000);   -- KH2 thành chi lớn (600+2000)
INSERT INTO LoyaltyHistory VALUES (1,1,'2024-01-01',100,'WELCOME_BONUS'),(2,1,'2024-02-01',100,'WELCOME_BONUS'),(3,1,'2024-03-01',100,'WELCOME_BONUS'),
 (4,1,'2024-01-15',50,'WELCOME_BONUS'),(5,1,'2024-01-01',100,'PROMO'),(6,2,'2024-01-01',100,'WELCOME_BONUS'),(7,2,'2024-02-01',100,'WELCOME_BONUS'),
 (8,3,'2024-01-01',100,'WELCOME_BONUS'),(9,3,'2024-05-01',100,'WELCOME_BONUS');
DELETE l1
FROM LoyaltyHistory l1
JOIN LoyaltyHistory l2
  ON  l1.CustID = l2.CustID
  AND l1.Reason = 'WELCOME_BONUS' AND l2.Reason = 'WELCOME_BONUS'
  AND l1.PointsChange = l2.PointsChange
  AND (l1.ChangeDate < l2.ChangeDate OR (l1.ChangeDate = l2.ChangeDate AND l1.HistoryID < l2.HistoryID))
LEFT JOIN (SELECT CustID, SUM(TotalAmount) AS Spent FROM SaleOrder GROUP BY CustID) s ON l1.CustID = s.CustID
WHERE COALESCE(s.Spent, 0) < 1000;
SELECT '--B4 còn lại: mong đợi 3,4,5,6,7,9' AS t; SELECT * FROM LoyaltyHistory;

-- B5: HN: KH1 PAID 500, KH2 PAID 500 (hòa) -> cả hai TOP_CITY; DN: KH3 PAID 100, KH4 PAID 900 nhưng 1000 PENDING -> KH4; KH5 chưa trả
CREATE TABLE Payment2(PaymentID INT PRIMARY KEY, OrderID INT, Amount DECIMAL(10,2), Status VARCHAR(10));
DELETE FROM SaleOrder;
INSERT INTO SaleOrder VALUES (1,1,'2024-01-01',0),(2,2,'2024-01-01',0),(3,2,'2024-01-02',0),(4,3,'2024-01-01',0),(5,4,'2024-01-01',0),(6,4,'2024-01-02',0),(7,5,'2024-01-01',0);
INSERT INTO Payment2 VALUES (1,1,500,'PAID'),(2,2,200,'PAID'),(3,3,300,'PAID'),(4,4,100,'PAID'),(5,5,900,'PAID'),(6,6,1000,'PENDING'),(7,7,5000,'FAILED');
UPDATE Customer c
JOIN (SELECT c2.CustID,
             RANK() OVER (PARTITION BY c2.City ORDER BY SUM(p.Amount) DESC) AS rnk
      FROM Customer c2
      JOIN SaleOrder o ON o.CustID = c2.CustID
      JOIN Payment2 p  ON p.OrderID = o.OrderID
      WHERE p.Status = 'PAID'
      GROUP BY c2.CustID, c2.City) t ON c.CustID = t.CustID
SET c.Tier = 'TOP_CITY'
WHERE t.rnk = 1;
SELECT '--B5 mong đợi KH1, KH2, KH4 TOP_CITY' AS t; SELECT * FROM Customer;

-- C1 TicketSales. Mong đợi 1100 và 1320
CREATE TABLE TicketSales(id INT, event_type VARCHAR(255), location VARCHAR(255), tickets_sold INT, price DECIMAL(5,2), ticket_type VARCHAR(50), date DATE);
INSERT INTO TicketSales VALUES (1,'Sports Game','New York',1000,50,'General Admission','2025-10-15'),(2,'Concert','Los Angeles',800,70,'VIP','2025-10-10'),
 (3,'Sports Game','Chicago',1200,60,'VIP','2025-10-20'),(4,'Theater','Boston',500,40,'General Admission','2025-10-05');
UPDATE TicketSales SET tickets_sold = tickets_sold * 1.1 WHERE event_type = 'Sports Game';
SELECT '--C1 TicketSales' AS t; SELECT * FROM TicketSales;

-- C9 Vessels: V1 có sự cố giữ; V2 không sự cố -> xóa; V3 Island Breeze không sự cố -> giữ; sự cố có VesselID NULL không được làm hỏng NOT IN
CREATE TABLE Vessels(ID INT PRIMARY KEY, Name VARCHAR(50), Type VARCHAR(50));
CREATE TABLE SafetyIncidents(ID INT PRIMARY KEY, VesselID INT, Location VARCHAR(50), IncidentType VARCHAR(50));
INSERT INTO Vessels VALUES (1,'Sea Star','Cargo'),(2,'Blue Whale','Tanker'),(3,'Island Breeze','Fishing');
INSERT INTO SafetyIncidents VALUES (1,1,'X','Fire'),(2,NULL,'Y','Collision');
DELETE FROM Vessels
WHERE Name <> 'Island Breeze'
  AND NOT EXISTS (SELECT 1 FROM SafetyIncidents s WHERE s.VesselID = Vessels.ID);
SELECT '--C9 Vessels mong đợi còn 1, 3' AS t; SELECT * FROM Vessels;

-- C5 ocean_basin (bản AC 4/4)
CREATE TABLE species(id INT PRIMARY KEY, name VARCHAR(255), habitat VARCHAR(255));
CREATE TABLE ocean_basin(id INT PRIMARY KEY, name VARCHAR(255), species_count INT);
INSERT INTO species VALUES (1,'a','Pacific'),(2,'b','Pacific'),(3,'c','Atlantic'),(4,'d',NULL);
INSERT INTO ocean_basin (id, name, species_count)
SELECT ROW_NUMBER() OVER (ORDER BY habitat), habitat, COUNT(*)
FROM species WHERE habitat IS NOT NULL GROUP BY habitat;
SELECT '--C5 ocean_basin' AS t; SELECT * FROM ocean_basin;
