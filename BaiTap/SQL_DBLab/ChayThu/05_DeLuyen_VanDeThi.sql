-- Dữ liệu (phụ lục của DeLuyen_VanDeThi.md) + LỜI GIẢI 12 đề luyện. Đã chạy trên MariaDB 10.11, khớp cả 12 "Kết quả mong muốn".
-- Tự làm trước rồi mới mở file này.
DROP DATABASE IF EXISTS t5; CREATE DATABASE t5 CHARACTER SET utf8mb4; USE t5;
-- Câu 1
CREATE TABLE Pet (pet_id INT, pet_name VARCHAR(50), species VARCHAR(20), last_vaccine DATE);
INSERT INTO Pet VALUES
  (1, 'Milo', 'Dog', '2025-03-12'),
  (2, 'Luna', 'Cat', NULL),
  (3, 'Bong', 'Dog', '2024-11-02'),
  (4, 'Mun', 'Cat', '2025-01-01'),
  (5, 'Kiki', 'Rabbit', NULL);

-- Câu 2
CREATE TABLE Staff (username VARCHAR(10), fname VARCHAR(30), lname VARCHAR(30), hired_on CHAR(10));
INSERT INTO Staff VALUES
  ('anhtt', 'Anh', 'Tran', '2012-06-15'),
  ('binhnv', 'Binh', 'Nguyen', '2015-01-01'),
  ('chile', 'Chi', 'Le', '2019-09-20'),
  ('dungpq', 'Dung', 'Pham', '2014-12-31');

-- Câu 3
CREATE TABLE BusRoute (route_id INT, route_name VARCHAR(50), city VARCHAR(30));
INSERT INTO BusRoute VALUES
  (1, 'R01', 'Da Nang'),
  (2, 'R02', 'Da Nang'),
  (3, 'R03', 'Da Nang'),
  (4, 'R04', 'Da Nang'),
  (5, 'H09', 'Ha Noi');

-- Câu 3
CREATE TABLE BusTrip (trip_id INT, route_id INT, trip_date DATE, passengers INT);
INSERT INTO BusTrip VALUES
  (1, 1, '2025-07-01', 40),
  (2, 1, '2025-08-15', 35),
  (3, 2, '2025-09-30', 90),
  (4, 2, '2025-10-01', 80),
  (5, 3, '2025-07-20', 20),
  (6, 4, '2025-08-02', 60),
  (7, 5, '2025-08-03', 200),
  (8, 3, '2025-06-30', 95);

-- Câu 4
CREATE TABLE BookLoan (id INT, genre VARCHAR(20), time_slot VARCHAR(10), qty INT);
INSERT INTO BookLoan VALUES
  (1, 'Novel', 'Morning', 12),
  (2, 'Novel', 'Evening', 30),
  (3, 'Science', 'Afternoon', 18),
  (4, 'Novel', 'Evening', 5),
  (5, 'Comic', 'Afternoon', 22),
  (6, 'Comic', 'Morning', 9);

-- Câu 5
CREATE TABLE GymMember (MemberID INT, FullName VARCHAR(100));
INSERT INTO GymMember VALUES
  (1, 'Vu Thi Hoa'),
  (2, 'Do Van Khanh'),
  (3, 'Bui Minh Long'),
  (4, 'Ly Thu Nga');

-- Câu 5
CREATE TABLE GymVisit (VisitID INT, MemberID INT, VisitDate DATE, Minutes INT, Warned CHAR(1));
INSERT INTO GymVisit VALUES
  (101, 1, '2025-02-01', 180, 'N'),
  (102, 1, '2025-03-01', 120, 'N'),
  (103, 2, '2025-04-11', 400, 'Y'),
  (104, 3, '2024-12-30', 90, 'Y'),
  (105, 3, '2025-05-05', 310, 'N'),
  (106, 4, '2025-06-01', 299, 'N');

-- Câu 6
CREATE TABLE MONAN (MAMON VARCHAR(5), TENMON VARCHAR(30));
INSERT INTO MONAN VALUES
  ('M01', 'Bun cha'),
  ('M02', 'Com rang'),
  ('M03', 'Nem ran'),
  ('M04', 'Pho bo');

-- Câu 6
CREATE TABLE PHIEU (MAPHIEU VARCHAR(5), NGAYLAP DATE);
INSERT INTO PHIEU VALUES
  ('P01', '2025-04-30'),
  ('P02', '2025-05-01'),
  ('P03', '2025-06-30');

-- Câu 6
CREATE TABLE CTPHIEU (MAPHIEU VARCHAR(5), MAMON VARCHAR(5), SL INT, DONGIA INT);
INSERT INTO CTPHIEU VALUES
  ('P01', 'M01', 5, 40000),
  ('P02', 'M04', 2, 50000),
  ('P02', 'M03', 3, 10000),
  ('P03', 'M04', 1, 50000);

-- Câu 7
CREATE TABLE TicketSale (id INT, sale_date DATE, tickets INT);
INSERT INTO TicketSale VALUES
  (1, '2025-08-01', 120),
  (2, '2025-08-02', 95),
  (3, '2025-08-03', 140),
  (4, '2025-08-05', 60),
  (5, '2025-08-06', 55);

-- Câu 8
CREATE TABLE SportEvent (event_id INT, event_name VARCHAR(30));
INSERT INTO SportEvent VALUES
  (1, 'Run 100m'),
  (2, 'Long jump'),
  (3, 'Swimming');

-- Câu 8
CREATE TABLE EventEntry (athlete_id INT, event_id INT);
INSERT INTO EventEntry VALUES
  (10, 1),
  (10, 2),
  (10, 3),
  (11, 1),
  (11, 1),
  (11, 2),
  (12, 3),
  (12, 2),
  (12, 1),
  (12, 1);

-- Câu 9
CREATE TABLE ClubMember (member_id INT, member_name VARCHAR(30));
INSERT INTO ClubMember VALUES
  (3, 'Phuc'),
  (1, 'Quynh'),
  (2, 'Son');

-- Câu 9
CREATE TABLE Workshop (topic VARCHAR(20));
INSERT INTO Workshop VALUES
  ('Linux'),
  ('Crypto');

-- Câu 9
CREATE TABLE Attendance (member_id INT, topic VARCHAR(20));
INSERT INTO Attendance VALUES
  (1, 'Linux'),
  (1, 'Linux'),
  (1, 'Crypto'),
  (3, 'Crypto');

-- Câu 10
CREATE TABLE RoomRate (room_type VARCHAR(20), from_date DATE, to_date DATE, rate INT);
INSERT INTO RoomRate VALUES
  ('Standard', '2025-01-01', '2025-05-31', 500),
  ('Standard', '2025-06-01', '2025-08-31', 800),
  ('Deluxe', '2025-01-01', '2025-08-31', 1200),
  ('Suite', '2025-01-01', '2025-08-31', 2500);

-- Câu 10
CREATE TABLE RoomBooking (booking_id INT, room_type VARCHAR(20), checkin_date DATE, nights INT);
INSERT INTO RoomBooking VALUES
  (1, 'Standard', '2025-04-10', 4),
  (2, 'Standard', '2025-07-02', 3),
  (3, 'Deluxe', '2025-03-15', 2);

-- Câu 11
CREATE TABLE Shipper (shipper_id INT, shipper_name VARCHAR(30));
INSERT INTO Shipper VALUES
  (1, 'Tai'),
  (2, 'Uyen'),
  (3, 'Vinh');

-- Câu 11
CREATE TABLE Delivery (delivery_id INT, shipper_id INT, status VARCHAR(10));
INSERT INTO Delivery VALUES
  (1, 1, 'ontime'),
  (2, 1, 'late'),
  (3, 1, 'ontime'),
  (4, 2, 'late');

-- Câu 12
CREATE TABLE Barista (barista_id INT, name VARCHAR(30));
INSERT INTO Barista VALUES
  (1, 'Yen'),
  (2, 'Xuan'),
  (3, 'An');

-- Câu 12
CREATE TABLE Drink (drink_id INT, drink_name VARCHAR(30));
INSERT INTO Drink VALUES
  (1, 'Latte'),
  (2, 'Espresso'),
  (3, 'Matcha');

-- Câu 12
CREATE TABLE DrinkSale (sale_id INT, barista_id INT, drink_id INT, stars INT, sale_date DATE);
INSERT INTO DrinkSale VALUES
  (1, 1, 1, 4, '2025-08-02'),
  (2, 1, 2, 5, '2025-08-10'),
  (3, 2, 1, 4, '2025-08-15'),
  (4, 2, 2, 3, '2025-08-31'),
  (5, 3, 3, 5, '2025-09-01'),
  (6, 3, 3, 2, '2025-07-31');
SELECT '--C1: Luna, Bong, Kiki' t;
SELECT pet_name, species FROM Pet WHERE last_vaccine < '2025-01-01' OR last_vaccine IS NULL ORDER BY pet_id;
SELECT '--C2: chile, binhnv' t;
SELECT * FROM Staff WHERE hired_on >= '2015-01-01' ORDER BY lname;
SELECT '--C3: R02 90, R01 75, R04 60' t;
SELECT r.route_name, SUM(t.passengers) total_passengers FROM BusRoute r JOIN BusTrip t ON r.route_id=t.route_id
WHERE r.city='Da Nang' AND t.trip_date BETWEEN '2025-07-01' AND '2025-09-30' GROUP BY r.route_id, r.route_name ORDER BY total_passengers DESC LIMIT 3;
SELECT '--C4: Comic 9 22 0, Novel 12 0 35, Science 0 18 0' t;
SELECT genre, SUM(CASE WHEN time_slot='Morning' THEN qty ELSE 0 END) morning_qty, SUM(CASE WHEN time_slot='Afternoon' THEN qty ELSE 0 END) afternoon_qty,
 SUM(CASE WHEN time_slot='Evening' THEN qty ELSE 0 END) evening_qty FROM BookLoan GROUP BY genre ORDER BY genre;
SELECT '--C5: 1 Hoa 300, 3 Long 310' t;
SELECT m.MemberID, m.FullName, SUM(v.Minutes) TotalMinutes FROM GymMember m JOIN GymVisit v ON m.MemberID=v.MemberID
WHERE YEAR(v.VisitDate)=2025 GROUP BY m.MemberID, m.FullName HAVING SUM(v.Minutes)>=300 AND SUM(v.Warned='Y')=0 ORDER BY m.MemberID;
SELECT '--C6: M01 0, M02 0, M03 30000, M04 150000' t;
SELECT m.MAMON, m.TENMON, IFNULL(SUM(c.SL*c.DONGIA),0) TONGTIEN FROM MONAN m LEFT JOIN
 (CTPHIEU c JOIN PHIEU p ON c.MAPHIEU=p.MAPHIEU AND p.NGAYLAP BETWEEN '2025-05-01' AND '2025-06-30') ON m.MAMON=c.MAMON
GROUP BY m.MAMON, m.TENMON ORDER BY m.TENMON;
SELECT '--C7: 2, 5' t;
SELECT a.id FROM TicketSale a JOIN TicketSale b ON b.sale_date = a.sale_date - INTERVAL 1 DAY WHERE a.tickets < b.tickets ORDER BY a.id;
SELECT '--C8: 10, 12' t;
SELECT athlete_id FROM EventEntry GROUP BY athlete_id HAVING COUNT(DISTINCT event_id)=(SELECT COUNT(*) FROM SportEvent) ORDER BY athlete_id;
SELECT '--C9: 6 dòng' t;
SELECT c.member_id, c.member_name, w.topic, COUNT(a.member_id) attended_sessions FROM ClubMember c CROSS JOIN Workshop w
LEFT JOIN Attendance a ON a.member_id=c.member_id AND a.topic=w.topic GROUP BY c.member_id, c.member_name, w.topic ORDER BY c.member_id, w.topic;
SELECT '--C10: Deluxe 1200.00, Standard 628.57, Suite 0.00' t;
SELECT t.room_type, IFNULL(ROUND(SUM(r.rate*b.nights)/SUM(b.nights),2),0) average_rate
FROM (SELECT DISTINCT room_type FROM RoomRate) t LEFT JOIN RoomBooking b ON b.room_type=t.room_type
LEFT JOIN RoomRate r ON r.room_type=b.room_type AND b.checkin_date BETWEEN r.from_date AND r.to_date GROUP BY t.room_type ORDER BY t.room_type;
SELECT '--C11: Tai 66.67, Uyen 0.00, Vinh 0.00' t;
SELECT s.shipper_name, ROUND(IFNULL(100*SUM(d.status='ontime')/COUNT(d.delivery_id),0),2) ontime_percentage
FROM Shipper s LEFT JOIN Delivery d ON s.shipper_id=d.shipper_id GROUP BY s.shipper_id, s.shipper_name ORDER BY s.shipper_id;
SELECT '--C12: An, Espresso' t;
(SELECT b.name winner FROM Barista b JOIN DrinkSale s ON b.barista_id=s.barista_id GROUP BY b.barista_id, b.name ORDER BY COUNT(*) DESC, b.name LIMIT 1)
UNION ALL
(SELECT d.drink_name FROM Drink d JOIN DrinkSale s ON d.drink_id=s.drink_id WHERE s.sale_date BETWEEN '2025-08-01' AND '2025-08-31'
 GROUP BY d.drink_id, d.drink_name ORDER BY AVG(s.stars) DESC, d.drink_name LIMIT 1);
