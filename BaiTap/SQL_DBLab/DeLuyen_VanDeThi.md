# Đề luyện SQL theo văn đề thi

12 đề tự soạn, không lấy từ DB-Lab, viết theo phong cách đề thi thực hành: có câu dẫn, mô tả từng cột, ví dụ và giải thích. Giống đề thật, có câu tiêu đề không khớp hẳn với yêu cầu, nên hãy làm theo phần **Yêu cầu**.

Không có lời giải. Tự kiểm tra bằng cách so với "Kết quả mong muốn". Cuối file có sẵn script tạo bảng và dữ liệu để chạy thử.

---

## Câu 1. Danh sách thú cưng đã quá hạn tiêm phòng

Một phòng khám thú y lưu hồ sơ của các thú cưng đã từng đến khám. Đầu năm, phòng khám muốn gọi điện nhắc chủ nuôi đưa thú cưng đi tiêm.

**Bảng `Pet`:** Chứa thông tin về các thú cưng.

- `pet_id (INT)`: Mã định danh duy nhất của thú cưng (khóa chính).
- `pet_name (VARCHAR(50))`: Tên gọi của thú cưng.
- `species (VARCHAR(20))`: Loài, ví dụ 'Dog', 'Cat'.
- `last_vaccine (DATE)`: Ngày tiêm phòng gần nhất.

Cột `last_vaccine` có thể mang giá trị NULL nếu thú cưng chưa được tiêm lần nào.

**Yêu cầu:**

Viết truy vấn liệt kê `pet_name` và `species` của những thú cưng cần nhắc lịch. Một thú cưng cần nhắc lịch nếu lần tiêm gần nhất diễn ra trước ngày 01/01/2025, hoặc thú cưng đó chưa từng được tiêm. Kết quả sắp xếp theo `pet_id` tăng dần.

**Ví dụ:**

Bảng Pet:

```text
+--------+----------+---------+--------------+
| pet_id | pet_name | species | last_vaccine |
+--------+----------+---------+--------------+
| 1      | Milo     | Dog     | 2025-03-12   |
| 2      | Luna     | Cat     | null         |
| 3      | Bong     | Dog     | 2024-11-02   |
| 4      | Mun      | Cat     | 2025-01-01   |
| 5      | Kiki     | Rabbit  | null         |
+--------+----------+---------+--------------+
```

Kết quả mong muốn:

```text
+----------+---------+
| pet_name | species |
+----------+---------+
| Luna     | Cat     |
| Bong     | Dog     |
| Kiki     | Rabbit  |
+----------+---------+
```

**Giải thích:**

Luna và Kiki chưa tiêm lần nào. Bong tiêm lần cuối vào năm 2024. Mun tiêm đúng ngày 01/01/2025 nên không bị tính là quá hạn.

---

## Câu 2. Nhân viên vào làm trong 10 năm gần đây

Phòng nhân sự cần lọc danh sách nhân viên để xét phụ cấp thâm niên.

**Bảng `Staff`:** Chứa thông tin về nhân viên của công ty.

- `username (VARCHAR(10))`: Tên tài khoản của nhân viên (khóa chính).
- `fname (VARCHAR(30))`: Tên của nhân viên.
- `lname (VARCHAR(30))`: Họ của nhân viên.
- `hired_on (CHAR(10))`: Ngày vào làm, lưu dạng chuỗi 'YYYY-MM-DD'.

**Yêu cầu:**

Liệt kê toàn bộ thông tin của những nhân viên vào làm từ ngày 01/01/2015 trở đi, sắp xếp theo họ (`lname`) tăng dần.

**Ví dụ:**

Bảng Staff:

```text
+----------+-------+--------+------------+
| username | fname | lname  | hired_on   |
+----------+-------+--------+------------+
| anhtt    | Anh   | Tran   | 2012-06-15 |
| binhnv   | Binh  | Nguyen | 2015-01-01 |
| chile    | Chi   | Le     | 2019-09-20 |
| dungpq   | Dung  | Pham   | 2014-12-31 |
+----------+-------+--------+------------+
```

Kết quả mong muốn:

```text
+----------+-------+--------+------------+
| username | fname | lname  | hired_on   |
+----------+-------+--------+------------+
| chile    | Chi   | Le     | 2019-09-20 |
| binhnv   | Binh  | Nguyen | 2015-01-01 |
+----------+-------+--------+------------+
```

**Giải thích:**

Binh vào làm đúng ngày 01/01/2015 nên vẫn được tính. Dung vào làm trước đó một ngày nên bị loại. Họ 'Le' đứng trước 'Nguyen'.

---

## Câu 3. Đâu là 5 tuyến xe buýt đông khách nhất Đà Nẵng trong Quý 3 năm 2025?

Sở giao thông theo dõi lượng hành khách của các tuyến xe buýt tại nhiều thành phố.

**Bảng `BusRoute`:** Quản lý thông tin về các tuyến xe.

- `route_id (INT)`: Mã tuyến (khóa chính).
- `route_name (VARCHAR(50))`: Tên tuyến.
- `city (VARCHAR(30))`: Thành phố mà tuyến hoạt động.

**Bảng `BusTrip`:** Quản lý thông tin về từng chuyến xe đã chạy.

- `trip_id (INT)`: Mã chuyến (khóa chính).
- `route_id (INT)`: Mã tuyến của chuyến xe.
- `trip_date (DATE)`: Ngày chạy.
- `passengers (INT)`: Số hành khách của chuyến.

`route_id` là khóa ngoại tham chiếu đến bảng BusRoute.

**Yêu cầu:**

Hãy xác định 3 tuyến xe tại Da Nang có tổng số hành khách cao nhất trong thời gian 01/07 - 30/09/2025. Kết quả sắp xếp giảm dần theo tổng số hành khách.

Output: `route_name`, `total_passengers`

**Ví dụ:**

Bảng BusRoute:

```text
+----------+------------+---------+
| route_id | route_name | city    |
+----------+------------+---------+
| 1        | R01        | Da Nang |
| 2        | R02        | Da Nang |
| 3        | R03        | Da Nang |
| 4        | R04        | Da Nang |
| 5        | H09        | Ha Noi  |
+----------+------------+---------+
```

Bảng BusTrip:

```text
+---------+----------+------------+------------+
| trip_id | route_id | trip_date  | passengers |
+---------+----------+------------+------------+
| 1       | 1        | 2025-07-01 | 40         |
| 2       | 1        | 2025-08-15 | 35         |
| 3       | 2        | 2025-09-30 | 90         |
| 4       | 2        | 2025-10-01 | 80         |
| 5       | 3        | 2025-07-20 | 20         |
| 6       | 4        | 2025-08-02 | 60         |
| 7       | 5        | 2025-08-03 | 200        |
| 8       | 3        | 2025-06-30 | 95         |
+---------+----------+------------+------------+
```

Kết quả mong muốn:

```text
+------------+------------------+
| route_name | total_passengers |
+------------+------------------+
| R02        | 90               |
| R01        | 75               |
| R04        | 60               |
+------------+------------------+
```

**Giải thích:**

R02 chỉ được tính chuyến ngày 30/09 vì chuyến còn lại chạy sang tháng 10. H09 đông nhất nhưng thuộc Ha Noi.

---

## Câu 4. Số sách được mượn của từng thể loại là bao nhiêu, với một cột riêng cho từng buổi trong ngày?

Thư viện trường muốn biết bạn đọc thường mượn thể loại nào vào buổi nào để xếp lịch trực.

**Bảng `BookLoan`:** Lưu trữ số sách được mượn theo thể loại và theo buổi.

- `id (INT)`: Mã định danh của lượt ghi nhận.
- `genre (VARCHAR(20))`: Thể loại sách.
- `time_slot (VARCHAR(10))`: Buổi mượn: 'Morning', 'Afternoon' hoặc 'Evening'.
- `qty (INT)`: Số sách được mượn.

Một thể loại có thể xuất hiện nhiều lần trong cùng một buổi.

**Yêu cầu:**

Tính tổng số sách được mượn của mỗi thể loại, mỗi buổi là một cột riêng. Nếu một thể loại không được mượn trong buổi nào thì cột đó hiển thị 0. Sắp xếp theo tên thể loại.

**Ví dụ:**

Bảng BookLoan:

```text
+----+---------+-----------+-----+
| id | genre   | time_slot | qty |
+----+---------+-----------+-----+
| 1  | Novel   | Morning   | 12  |
| 2  | Novel   | Evening   | 30  |
| 3  | Science | Afternoon | 18  |
| 4  | Novel   | Evening   | 5   |
| 5  | Comic   | Afternoon | 22  |
| 6  | Comic   | Morning   | 9   |
+----+---------+-----------+-----+
```

Kết quả mong muốn:

```text
+---------+-------------+---------------+-------------+
| genre   | morning_qty | afternoon_qty | evening_qty |
+---------+-------------+---------------+-------------+
| Comic   | 9           | 22            | 0           |
| Novel   | 12          | 0             | 35          |
| Science | 0           | 18            | 0           |
+---------+-------------+---------------+-------------+
```

**Giải thích:**

Novel có hai lượt ghi nhận vào buổi tối nên evening_qty = 30 + 5 = 35.

---

## Câu 5. Hội viên chăm tập và chưa từng bị nhắc nhở

Phòng gym muốn tặng quà cuối năm cho những hội viên tập đều và tuân thủ nội quy. Hệ thống có 2 bảng sau.

**Bảng `GymMember`:** Mỗi hàng thể hiện một hội viên.

- `MemberID (INT)`: Mã hội viên, khóa chính.
- `FullName (VARCHAR(100))`: Họ tên đầy đủ.

**Bảng `GymVisit`:** Mỗi hàng thể hiện một buổi tập của một hội viên.

- `VisitID (INT)`: Mã buổi tập, khóa chính.
- `MemberID (INT)`: Mã hội viên đã đến tập.
- `VisitDate (DATE)`: Ngày tập.
- `Minutes (INT)`: Số phút tập.
- `Warned (CHAR(1))`: 'Y' nếu hội viên bị nhắc nhở trong buổi đó, ngược lại là 'N'.

`MemberID` là khóa ngoại tham chiếu đến bảng GymMember.

**Yêu cầu:**

Liệt kê các hội viên (`MemberID`, `FullName`, `TotalMinutes`) thỏa mãn đồng thời:

1. Tổng số phút tập trong năm 2025 lớn hơn hoặc bằng 300.
2. Không có buổi tập nào trong năm 2025 bị nhắc nhở.

Sắp xếp theo `MemberID`.

**Ví dụ:**

Bảng GymMember:

```text
+----------+---------------+
| MemberID | FullName      |
+----------+---------------+
| 1        | Vu Thi Hoa    |
| 2        | Do Van Khanh  |
| 3        | Bui Minh Long |
| 4        | Ly Thu Nga    |
+----------+---------------+
```

Bảng GymVisit:

```text
+---------+----------+------------+---------+--------+
| VisitID | MemberID | VisitDate  | Minutes | Warned |
+---------+----------+------------+---------+--------+
| 101     | 1        | 2025-02-01 | 180     | N      |
| 102     | 1        | 2025-03-01 | 120     | N      |
| 103     | 2        | 2025-04-11 | 400     | Y      |
| 104     | 3        | 2024-12-30 | 90      | Y      |
| 105     | 3        | 2025-05-05 | 310     | N      |
| 106     | 4        | 2025-06-01 | 299     | N      |
+---------+----------+------------+---------+--------+
```

Kết quả mong muốn:

```text
+----------+---------------+--------------+
| MemberID | FullName      | TotalMinutes |
+----------+---------------+--------------+
| 1        | Vu Thi Hoa    | 300          |
| 3        | Bui Minh Long | 310          |
+----------+---------------+--------------+
```

**Giải thích:**

Khanh tập nhiều nhất nhưng bị nhắc nhở trong năm 2025. Long từng bị nhắc nhở nhưng vào năm 2024 nên vẫn đạt. Nga thiếu 1 phút.

---

## Câu 6. Đề 2 - câu 4

Cho lược đồ CSDL của một quán ăn gồm các bảng sau.

**Bảng `MONAN`:** Lưu danh mục món ăn.

- `MAMON (VARCHAR(5))`: Mã món, khóa chính.
- `TENMON (VARCHAR(30))`: Tên món, NOT NULL.

**Bảng `PHIEU`:** Lưu thông tin phiếu gọi món.

- `MAPHIEU (VARCHAR(5))`: Mã phiếu, khóa chính.
- `NGAYLAP (DATE)`: Ngày lập phiếu, NOT NULL.

**Bảng `CTPHIEU`:** Lưu chi tiết từng món trong phiếu.

- `MAPHIEU (VARCHAR(5))`: Mã phiếu.
- `MAMON (VARCHAR(5))`: Mã món.
- `SL (INT)`: Số lượng, lớn hơn 0.
- `DONGIA (INT)`: Đơn giá bán.

MAPHIEU tham chiếu PHIEU, MAMON tham chiếu MONAN.

**Yêu cầu:**

Hãy viết câu lệnh SQL thống kê tất cả món ăn kèm theo tổng tiền bán được từ tháng 05/2025 đến tháng 06/2025 (0 nếu không bán được), kết quả được sắp xếp theo tên món.

**Ví dụ:**

Bảng MONAN:

```text
+-------+----------+
| MAMON | TENMON   |
+-------+----------+
| M01   | Bun cha  |
| M02   | Com rang |
| M03   | Nem ran  |
| M04   | Pho bo   |
+-------+----------+
```

Bảng PHIEU:

```text
+---------+------------+
| MAPHIEU | NGAYLAP    |
+---------+------------+
| P01     | 2025-04-30 |
| P02     | 2025-05-01 |
| P03     | 2025-06-30 |
+---------+------------+
```

Bảng CTPHIEU:

```text
+---------+-------+----+--------+
| MAPHIEU | MAMON | SL | DONGIA |
+---------+-------+----+--------+
| P01     | M01   | 5  | 40000  |
| P02     | M04   | 2  | 50000  |
| P02     | M03   | 3  | 10000  |
| P03     | M04   | 1  | 50000  |
+---------+-------+----+--------+
```

Kết quả mong muốn:

```text
+-------+----------+----------+
| MAMON | TENMON   | TONGTIEN |
+-------+----------+----------+
| M01   | Bun cha  | 0        |
| M02   | Com rang | 0        |
| M03   | Nem ran  | 30000    |
| M04   | Pho bo   | 150000   |
+-------+----------+----------+
```

**Giải thích:**

Bun cha có bán nhưng vào tháng 4, nên trong khoảng thời gian này vẫn là 0 và vẫn phải xuất hiện trong kết quả.

---

## Câu 7. Những ngày bán vé kém hơn hôm trước

Rạp phim ghi lại số vé bán được mỗi ngày. Những ngày rạp đóng cửa thì không có dữ liệu.

**Bảng `TicketSale`:** Chứa số vé bán được theo ngày.

- `id (INT)`: Cột có giá trị duy nhất.
- `sale_date (DATE)`: Ngày bán vé.
- `tickets (INT)`: Số vé bán được.

Không có hai hàng nào có cùng giá trị sale_date.

**Yêu cầu:**

Viết một giải pháp để tìm `id` của tất cả các ngày có số vé bán được thấp hơn so với ngày liền trước đó (hôm qua). Sắp xếp theo `id`.

**Ví dụ:**

Bảng TicketSale:

```text
+----+------------+---------+
| id | sale_date  | tickets |
+----+------------+---------+
| 1  | 2025-08-01 | 120     |
| 2  | 2025-08-02 | 95      |
| 3  | 2025-08-03 | 140     |
| 4  | 2025-08-05 | 60      |
| 5  | 2025-08-06 | 55      |
+----+------------+---------+
```

Kết quả mong muốn:

```text
+----+
| id |
+----+
| 2  |
| 5  |
+----+
```

**Giải thích:**

Ngày 05/08 bán ít hơn ngày 03/08, nhưng hôm liền trước (04/08) không có dữ liệu nên không được tính.

---

## Câu 8. Vận động viên toàn năng

Ban tổ chức hội thao muốn trao giải cho những người đăng ký đủ mọi nội dung thi đấu.

**Bảng `SportEvent`:** Chứa các nội dung thi đấu.

- `event_id (INT)`: Mã nội dung (khóa chính).
- `event_name (VARCHAR(30))`: Tên nội dung.

**Bảng `EventEntry`:** Mỗi hàng là một lần đăng ký.

- `athlete_id (INT)`: Mã vận động viên, không NULL.
- `event_id (INT)`: Mã nội dung, khóa ngoại tới bảng SportEvent.

Bảng này có thể chứa các hàng trùng lặp.

**Yêu cầu:**

Viết một giải pháp để báo cáo các `athlete_id` đã đăng ký tất cả nội dung trong bảng SportEvent. Sắp xếp theo `athlete_id`.

**Ví dụ:**

Bảng SportEvent:

```text
+----------+------------+
| event_id | event_name |
+----------+------------+
| 1        | Run 100m   |
| 2        | Long jump  |
| 3        | Swimming   |
+----------+------------+
```

Bảng EventEntry:

```text
+------------+----------+
| athlete_id | event_id |
+------------+----------+
| 10         | 1        |
| 10         | 2        |
| 10         | 3        |
| 11         | 1        |
| 11         | 1        |
| 11         | 2        |
| 12         | 3        |
| 12         | 2        |
| 12         | 1        |
| 12         | 1        |
+------------+----------+
```

Kết quả mong muốn:

```text
+------------+
| athlete_id |
+------------+
| 10         |
| 12         |
+------------+
```

**Giải thích:**

Vận động viên 11 có 3 hàng nhưng một hàng bị trùng, thực tế chỉ đăng ký 2 nội dung.

---

## Câu 9. Điểm danh câu lạc bộ

Câu lạc bộ tổ chức nhiều chuyên đề, mỗi chuyên đề diễn ra nhiều buổi. Thành viên được tự do chọn buổi để tham dự.

**Bảng `ClubMember`:** Chứa thông tin về thành viên.

- `member_id (INT)`: Khóa chính.
- `member_name (VARCHAR(30))`: Tên thành viên.

**Bảng `Workshop`:** Chứa tên các chuyên đề.

- `topic (VARCHAR(20))`: Khóa chính, tên chuyên đề.

**Bảng `Attendance`:** Mỗi hàng cho biết một thành viên đã dự một buổi của chuyên đề.

- `member_id (INT)`: Mã thành viên.
- `topic (VARCHAR(20))`: Tên chuyên đề.

Không có khóa chính, có thể chứa các hàng trùng lặp.

**Yêu cầu:**

Viết một giải pháp để tìm số buổi mỗi thành viên đã tham dự ở mỗi chuyên đề. Kết quả trả về cần được sắp xếp theo `member_id` và `topic`.

**Ví dụ:**

Bảng ClubMember:

```text
+-----------+-------------+
| member_id | member_name |
+-----------+-------------+
| 3         | Phuc        |
| 1         | Quynh       |
| 2         | Son         |
+-----------+-------------+
```

Bảng Workshop:

```text
+--------+
| topic  |
+--------+
| Linux  |
| Crypto |
+--------+
```

Bảng Attendance:

```text
+-----------+--------+
| member_id | topic  |
+-----------+--------+
| 1         | Linux  |
| 1         | Linux  |
| 1         | Crypto |
| 3         | Crypto |
+-----------+--------+
```

Kết quả mong muốn:

```text
+-----------+-------------+--------+-------------------+
| member_id | member_name | topic  | attended_sessions |
+-----------+-------------+--------+-------------------+
| 1         | Quynh       | Crypto | 1                 |
| 1         | Quynh       | Linux  | 2                 |
| 2         | Son         | Crypto | 0                 |
| 2         | Son         | Linux  | 0                 |
| 3         | Phuc        | Crypto | 1                 |
| 3         | Phuc        | Linux  | 0                 |
+-----------+-------------+--------+-------------------+
```

**Giải thích:**

Kết quả phải có đủ mọi cặp thành viên và chuyên đề. Son không tham dự buổi nào nên cả hai chuyên đề đều là 0.

---

## Câu 10. Giá phòng trung bình

Khách sạn áp dụng giá phòng khác nhau theo từng giai đoạn trong năm.

**Bảng `RoomRate`:** Mỗi hàng biểu thị giá một đêm của loại phòng trong khoảng từ from_date đến to_date.

- `room_type (VARCHAR(20))`: Loại phòng.
- `from_date (DATE)`: Ngày bắt đầu áp dụng.
- `to_date (DATE)`: Ngày kết thúc áp dụng.
- `rate (INT)`: Giá một đêm (nghìn đồng).

(room_type, from_date, to_date) là khóa chính. Các khoảng thời gian của cùng một loại phòng không trùng nhau.

**Bảng `RoomBooking`:** Mỗi hàng là một lượt đặt phòng.

- `booking_id (INT)`: Khóa chính.
- `room_type (VARCHAR(20))`: Loại phòng được đặt.
- `checkin_date (DATE)`: Ngày nhận phòng.
- `nights (INT)`: Số đêm.

Giá của cả lượt đặt được tính theo ngày nhận phòng.

**Yêu cầu:**

Viết một giải pháp để tìm giá trung bình một đêm (`average_rate`) của mỗi loại phòng.

- average_rate = Tổng tiền phòng / Tổng số đêm được đặt.
- Làm tròn đến 2 chữ số thập phân.
- Nếu loại phòng chưa được đặt lần nào, giá trung bình được coi là 0.

Sắp xếp theo `room_type`.

**Ví dụ:**

Bảng RoomRate:

```text
+-----------+------------+------------+------+
| room_type | from_date  | to_date    | rate |
+-----------+------------+------------+------+
| Standard  | 2025-01-01 | 2025-05-31 | 500  |
| Standard  | 2025-06-01 | 2025-08-31 | 800  |
| Deluxe    | 2025-01-01 | 2025-08-31 | 1200 |
| Suite     | 2025-01-01 | 2025-08-31 | 2500 |
+-----------+------------+------------+------+
```

Bảng RoomBooking:

```text
+------------+-----------+--------------+--------+
| booking_id | room_type | checkin_date | nights |
+------------+-----------+--------------+--------+
| 1          | Standard  | 2025-04-10   | 4      |
| 2          | Standard  | 2025-07-02   | 3      |
| 3          | Deluxe    | 2025-03-15   | 2      |
+------------+-----------+--------------+--------+
```

Kết quả mong muốn:

```text
+-----------+--------------+
| room_type | average_rate |
+-----------+--------------+
| Deluxe    | 1200.00      |
| Standard  | 628.57       |
| Suite     | 0.00         |
+-----------+--------------+
```

**Giải thích:**

Standard: (4 × 500 + 3 × 800) / (4 + 3) = 4400 / 7 ≈ 628.57. Suite chưa có ai đặt nên bằng 0.

---

## Câu 11. Tỷ lệ giao hàng đúng hẹn

Một đơn vị vận chuyển đánh giá nhân viên giao hàng dựa trên tỷ lệ đơn giao đúng hẹn.

**Bảng `Shipper`:** Chứa thông tin về nhân viên giao hàng.

- `shipper_id (INT)`: Khóa chính.
- `shipper_name (VARCHAR(30))`: Tên nhân viên.

**Bảng `Delivery`:** Mỗi hàng là một đơn đã giao.

- `delivery_id (INT)`: Khóa chính.
- `shipper_id (INT)`: Nhân viên giao đơn.
- `status (VARCHAR(10))`: 'ontime' nếu giao đúng hẹn, 'late' nếu giao trễ.

`shipper_id` là khóa ngoại tham chiếu đến bảng Shipper.

**Yêu cầu:**

Hãy tính tỷ lệ phần trăm (số thực trong khoảng 0 - 100, làm tròn 2 chữ số thập phân) đơn giao đúng hẹn của từng nhân viên. Nhân viên chưa giao đơn nào có tỷ lệ là 0. Sắp xếp theo `shipper_id`.

Output: `shipper_name`, `ontime_percentage`

**Ví dụ:**

Bảng Shipper:

```text
+------------+--------------+
| shipper_id | shipper_name |
+------------+--------------+
| 1          | Tai          |
| 2          | Uyen         |
| 3          | Vinh         |
+------------+--------------+
```

Bảng Delivery:

```text
+-------------+------------+--------+
| delivery_id | shipper_id | status |
+-------------+------------+--------+
| 1           | 1          | ontime |
| 2           | 1          | late   |
| 3           | 1          | ontime |
| 4           | 2          | late   |
+-------------+------------+--------+
```

Kết quả mong muốn:

```text
+--------------+-------------------+
| shipper_name | ontime_percentage |
+--------------+-------------------+
| Tai          | 66.67             |
| Uyen         | 0.00              |
| Vinh         | 0.00              |
+--------------+-------------------+
```

**Giải thích:**

Tai giao 3 đơn, 2 đơn đúng hẹn nên tỷ lệ là 66.67. Vinh chưa giao đơn nào nên là 0.

---

## Câu 12. Ngôi sao của quán cà phê

Quán cà phê tổng kết để khen thưởng nhân viên pha chế và chọn món đặt lên trang đầu thực đơn.

**Bảng `Barista`:** Chứa thông tin về nhân viên pha chế.

- `barista_id (INT)`: Khóa chính.
- `name (VARCHAR(30))`: Tên nhân viên, không trùng nhau.

**Bảng `Drink`:** Chứa thông tin về đồ uống.

- `drink_id (INT)`: Khóa chính.
- `drink_name (VARCHAR(30))`: Tên đồ uống.

**Bảng `DrinkSale`:** Mỗi hàng là một ly đã bán.

- `sale_id (INT)`: Khóa chính.
- `barista_id (INT)`: Người pha.
- `drink_id (INT)`: Đồ uống đã bán.
- `stars (INT)`: Số sao khách chấm, từ 1 đến 5.
- `sale_date (DATE)`: Ngày bán.

**Yêu cầu:**

1. Tìm tên nhân viên đã pha nhiều ly nhất. Nếu có nhiều người bằng nhau, trả về tên có thứ tự từ điển nhỏ hơn.
2. Tìm tên đồ uống có số sao trung bình cao nhất trong tháng 8 năm 2025. Nếu có nhiều đồ uống bằng nhau, trả về tên có thứ tự từ điển nhỏ hơn.

Trả về bảng kết quả với một cột `winner`: dòng đầu là nhân viên, dòng sau là đồ uống.

**Ví dụ:**

Bảng Barista:

```text
+------------+------+
| barista_id | name |
+------------+------+
| 1          | Yen  |
| 2          | Xuan |
| 3          | An   |
+------------+------+
```

Bảng Drink:

```text
+----------+------------+
| drink_id | drink_name |
+----------+------------+
| 1        | Latte      |
| 2        | Espresso   |
| 3        | Matcha     |
+----------+------------+
```

Bảng DrinkSale:

```text
+---------+------------+----------+-------+------------+
| sale_id | barista_id | drink_id | stars | sale_date  |
+---------+------------+----------+-------+------------+
| 1       | 1          | 1        | 4     | 2025-08-02 |
| 2       | 1          | 2        | 5     | 2025-08-10 |
| 3       | 2          | 1        | 4     | 2025-08-15 |
| 4       | 2          | 2        | 3     | 2025-08-31 |
| 5       | 3          | 3        | 5     | 2025-09-01 |
| 6       | 3          | 3        | 2     | 2025-07-31 |
+---------+------------+----------+-------+------------+
```

Kết quả mong muốn:

```text
+----------+
| winner   |
+----------+
| An       |
| Espresso |
+----------+
```

**Giải thích:**

Cả ba nhân viên đều pha 2 ly nên chọn An. Trong tháng 8, Latte và Espresso cùng đạt trung bình 4 sao nên chọn Espresso. Matcha không bán ly nào trong tháng 8.

---

## Phụ lục. Script tạo dữ liệu (MySQL)

Dán toàn bộ vào một database trống hoặc một trang chạy SQL online, chọn MySQL.

```sql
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
```
