-- Lược đồ thư viện (Đề 3, 4). Dữ liệu tự tạo khớp output mẫu Đề 3 câu 6, câu 8 và Đề 4 câu 6, 7, 8
DROP DATABASE IF EXISTS t4; CREATE DATABASE t4 CHARACTER SET utf8mb4; USE t4;
CREATE TABLE AUTHOR(AuthorID INT PRIMARY KEY, AuthorName NVARCHAR(50) NOT NULL, Sex NVARCHAR(10), DOB DATE, Email NVARCHAR(50));
CREATE TABLE GENRE(GenreID INT PRIMARY KEY, GenreName NVARCHAR(50) NOT NULL UNIQUE);
CREATE TABLE BOOK(BookID INT PRIMARY KEY, Title NVARCHAR(50) NOT NULL, AuthorID INT NOT NULL REFERENCES AUTHOR(AuthorID), PublicationYear INT, ISBN NVARCHAR(50), GenreID INT REFERENCES GENRE(GenreID));
CREATE TABLE BOOKCOPY(CopyID INT PRIMARY KEY, BookID INT NOT NULL REFERENCES BOOK(BookID));
CREATE TABLE MEMBER(MemberID INT PRIMARY KEY, MemberName NVARCHAR(50) NOT NULL, Address NVARCHAR(200), Email NVARCHAR(50), Sex NVARCHAR(20), DOB DATE);
CREATE TABLE LOAN(LoanID INT PRIMARY KEY, MemberID INT NOT NULL, AuthorID INT, LoanDate DATE, DueDate DATE,
  FOREIGN KEY (MemberID) REFERENCES MEMBER(MemberID) ON DELETE CASCADE);
CREATE TABLE LOANITEM(LoanItemID INT PRIMARY KEY, LoanID INT NOT NULL, CopyID INT NOT NULL REFERENCES BOOKCOPY(CopyID), ReturnDate DATE,
  FOREIGN KEY (LoanID) REFERENCES LOAN(LoanID) ON UPDATE CASCADE);
INSERT INTO AUTHOR VALUES (1,'Alice Nguyen','F','1985-05-12','alice@lib.com'),(2,'Nam Le','M','1978-09-01','nam@lib.com'),(3,'Nora Tran','F','1990-02-20','nora@lib.com'),
 (4,'Binh Pham','M','1982-11-11','binh@lib.com'),(5,'Quang Do','M','1975-01-05','quang@lib.com');
INSERT INTO GENRE VALUES (1,'Technology'),(2,'Fiction'),(3,'Poetry'),(4,'History'),(5,'Kids'),(6,'Sci-Fi');
INSERT INTO BOOK VALUES (101,'Network Fundamentals',2,2020,'ISBN-101',1),(102,'Noir Nights',3,2019,'ISBN-102',2),(103,'Database Systems',1,2021,'ISBN-103',1),
 (104,'Poems for You',4,2018,'ISBN-104',3),(105,'New Horizons',5,2022,'ISBN-105',6),(106,'Nurturing Kids',3,2017,'ISBN-106',5),(107,'AI Basics',2,2023,'ISBN-107',1),
 (108,'Silent Sea',1,2016,'ISBN-108',2),(109,'Nature Notes',3,2015,'ISBN-109',3),(110,'Old Tales',4,2014,'ISBN-110',5),(111,'Network Security',2,2024,'ISBN-111',1);
INSERT INTO BOOKCOPY VALUES (1001,101),(1002,101),(1003,107),(1004,111),(1005,108),(1006,102),(1007,103),(1008,105),(1009,104),(1010,102);
INSERT INTO MEMBER VALUES (1,'Member A','Hanoi','a@m.com','F','2000-01-01'),(2,'Member B','HCM','b@m.com','M','1999-02-02'),(3,'Member C','Danang','c@m.com','F','2001-03-03'),
 (4,'Member D','Hue','d@m.com','M','1998-04-04'),(5,'Member E','Can Tho','e@m.com','F','2002-05-05'),(6,'Member F','Hanoi','f@m.com','M','2003-06-06'),(7,'Member G','HCM','g@m.com','F','2004-07-07');
INSERT INTO LOAN VALUES (201,1,1,'2024-02-10','2024-02-24'),(202,2,1,'2024-03-05','2024-03-19'),(203,3,4,'2024-04-20','2024-05-04'),
 (204,4,2,'2021-05-01','2021-05-15'),(205,5,5,'2024-06-01','2024-06-15'),(206,1,5,'2023-07-01','2023-07-15');
INSERT INTO LOANITEM VALUES (3001,201,1001,NULL),(3002,202,1002,'2024-03-20'),(3003,202,1003,NULL),(3004,203,1004,'2024-04-28'),(3005,203,1005,'2024-05-01'),
 (3006,204,1006,NULL),(3007,205,1007,NULL),(3008,206,1008,'2023-07-10'),(3009,201,1010,'2024-02-20');

SELECT '--Đề 4 câu 8: mong đợi History, Kids, Poetry, Sci-Fi (header chữ thường)' AS t;
SELECT GenreID AS genreid, GenreName AS genrename FROM GENRE
WHERE GenreID NOT IN (
    SELECT b.GenreID FROM LOAN l
    JOIN LOANITEM li ON l.LoanID = li.LoanID
    JOIN BOOKCOPY bc ON li.CopyID = bc.CopyID
    JOIN BOOK b      ON bc.BookID = b.BookID
    WHERE l.LoanDate >= '2024-02-01' AND l.LoanDate < '2024-05-01' AND b.GenreID IS NOT NULL)
ORDER BY genrename;

SELECT '--Đề 3 câu 8: mong đợi AI Basics 1, Network Fundamentals 2, Network Security 1, Silent Sea 1' AS t;
SELECT b.Title, COUNT(*) AS TimesLoaned
FROM BOOK b
JOIN BOOKCOPY bc ON b.BookID = bc.BookID
JOIN LOANITEM li ON bc.CopyID = li.CopyID
JOIN LOAN l      ON li.LoanID = l.LoanID
GROUP BY b.Title
HAVING SUM(CASE WHEN YEAR(l.LoanDate) = 2024 AND MONTH(l.LoanDate) BETWEEN 2 AND 4 THEN 1 ELSE 0 END) = COUNT(*)
ORDER BY b.Title;

SELECT '--Đề 4 câu 7: mong đợi XMember F, XMember G' AS t;
UPDATE MEMBER SET MemberName = CONCAT('X', MemberName)
WHERE NOT EXISTS (SELECT 1 FROM LOAN l WHERE l.MemberID = MEMBER.MemberID);
SELECT * FROM MEMBER;

SELECT '--Đề 4 câu 6: mong đợi 3001, 3003, 3006 = 2025-12-27; 3007 vẫn NULL (hạn 2024-06-15)' AS t;
UPDATE LOANITEM li JOIN LOAN l ON li.LoanID = l.LoanID
SET li.ReturnDate = '2025-12-27'
WHERE li.ReturnDate IS NULL AND l.DueDate < '2024-05-01';
SELECT * FROM LOANITEM;

SELECT '--Đề 3 câu 6: mong đợi viết hoa 101,102,103,105,107,108,111' AS t;
UPDATE BOOK SET Title = UPPER(Title)
WHERE BookID IN (SELECT bc.BookID FROM BOOKCOPY bc JOIN LOANITEM li ON bc.CopyID = li.CopyID);
SELECT BookID, Title FROM BOOK;

SELECT '--Đề 3 câu 7 (hai cách hiểu). Output mẫu: Nam LeO, Nora TranO' AS t;
SELECT a.AuthorID, a.AuthorName,
  a.AuthorID NOT IN (SELECT AuthorID FROM LOAN WHERE LoanDate >= '2022-01-01' AND AuthorID IS NOT NULL) AS theo_LOAN_AuthorID,
  a.AuthorID NOT IN (SELECT b.AuthorID FROM BOOK b JOIN BOOKCOPY bc ON b.BookID = bc.BookID JOIN LOANITEM li ON bc.CopyID = li.CopyID
                     JOIN LOAN l ON li.LoanID = l.LoanID WHERE l.LoanDate >= '2022-01-01') AS theo_sach_cua_tac_gia
FROM AUTHOR a WHERE a.Email LIKE 'n%';
