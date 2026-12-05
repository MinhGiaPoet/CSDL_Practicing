# Đáp án chính thức: Test 1 "Chương 1 và Mô hình EER" (28/9/2026)

Trích từ file kết quả thi xuất trên DB-Lab (gửi qua Google Classroom; tên file ghi ngày 16/10/2026), 36 bài làm, mỗi bài 55 câu, gồm **55 nội dung câu khác nhau**.
File gốc có họ tên, mã sinh viên, IP của cả lớp nên **không đưa lên repo**; ở đây chỉ giữ mã câu, nội dung, đáp án đúng
và số liệu gộp của cả lớp.

- **Đáp án đúng** lấy từ cột "Đáp án đúng" của hệ thống (đã kiểm: cột Đúng/Sai khớp 100% với phép so chuỗi).
- **Phương án sai** chỉ gồm những phương án có người chọn, nên danh sách phương án có thể thiếu.
- Thứ tự câu bị xáo cho từng người, nên không biết số câu (Câu 1, Câu 2…) trong đề; câu được xếp theo mã câu.
- Điểm cả lớp: trung bình 9.44, trung vị 9.64 (thang 10).

## 10 câu lớp làm sai nhiều nhất

| # | Mã câu | Tỉ lệ đúng | Đầu câu |
|---|---|---|---|
| 17 | `INT1313_DN_000029` | 23/36 (64%) | ERD: [hình] Kết quả của quá trình ánh xạ lược đồ ERD nói trên là: |
| 32 | `INT1313_ERD MAPPING_009348` | 24/36 (67%) | Cho lược đồ ERD: [hình] Quan hệ nào dưới đây thể hiện lược đồ trên? |
| 36 | `INT1313_ERD MAPPING_719370` | 26/36 (72%) | Cho ERD: [hình] Quan hệ nào dưới đây thể hiện ERD trên? |
| 8 | `INT1313_DH_000028` | 29/36 (81%) | Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình] Overlapping: một ng… |
| 10 | `INT1313_DM_000027` | 30/36 (83%) | Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình] |
| 2 | `INT1313_DB_000026` | 31/35 (89%) | Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [h… |
| 3 | `INT1313_DB_000027` | 32/36 (89%) | Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [h… |
| 5 | `INT1313_DB_000029` | 32/36 (89%) | Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [h… |
| 20 | `INT1313_DO_000027` | 32/36 (89%) | Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình] |
| 24 | `INT1313_DT_000026` | 32/36 (89%) | Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình] |

## Toàn bộ câu hỏi

**1.** `INT1313_DA_000026` · đúng 34/36 (94%)

Given the following ERD, which relational mapping is correct? ( Cho lược đồ ERD, ánh xạ đúng sang mô hình quan hệ là: ) [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/37408cbd-e1d5-49d8-9c82-b380328e7dc6/1765635169997_De_A.26.png)

- ✅ LIBRARY(LibraryID PK, Name);MEMBER(MemberID PK, Name, LibraryID FK→LIBRARY NOT NULL);BOOK(BookID PK, Title); BORROWS(MemberID FK→MEMBER, BookID FK→BOOK, PK(MemberID, BookID))
- ❌ LIBRARY(LibraryID PK, Name);MEMBER(MemberID PK, Name, LibraryID FK→LIBRARY);BOOK(BookID PK, Title);BORROWS(MemberID FK→MEMBER, BookID FK→BOOK, LibraryID FK→LIBRARY, PK(MemberID, BookID)) (2 lượt chọn)

**2.** `INT1313_DB_000026` · đúng 31/35 (89%)

Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/e1e7a301-e917-49f6-b90d-0d8a91624146/1765632954471_De_B.26.png)

- ✅ HOSPITAL(HospitalID PK, Name);PATIENT(PatientID PK, Name, HospitalID FK→HOSPITAL NOT NULL);DISEASE(DiseaseID PK, Name);DIAGNOSED_WITH(PatientID FK→PATIENT, DiseaseID FK→DISEASE, PK(PatientID, DiseaseID))
- ❌ HOSPITAL(HospitalID PK, Name);PATIENT(PatientID PK, Name, HospitalID FK→HOSPITAL);DISEASE(DiseaseID PK, Name);DIAGNOSED_WITH(PatientID FK→PATIENT, DiseaseID FK→DISEASE, HospitalID FK→HOSPITAL, PK(PatientID, DiseaseID)) (2 lượt chọn)
- ❌ HOSPITAL(HospitalID PK, Name, PatientID FK);PATIENT(PatientID PK, Name, DiseaseID FK);DISEASE(DiseaseID PK, Name);DIAGNOSED_WITH(PatientID FK, DiseaseID FK, PK(PatientID, DiseaseID)) (1 lượt chọn)
- ❌ HOSPITAL(HospitalID PK, Name);PATIENT(PatientID PK, Name, HospitalID FK→HOSPITAL NOT NULL, DiseaseID FK→DISEASE NOT NULL);DISEASE(DiseaseID PK, Name) (1 lượt chọn)

**3.** `INT1313_DB_000027` · đúng 32/36 (89%)

Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/cec3035a-6b41-4e01-89b8-e8b9d41ecc1c/1765633103513_De_B.27.png)

- ✅ EMPLOYEE(EmpID PK, Name);PROJECT(ProjectID PK, Title, OfficeID FK→OFFICE NOT NULL);OFFICE(OfficeID PK, Location);WORKS_ON(EmpID FK→EMPLOYEE, ProjectID FK→PROJECT, StartDate, EndDate, Role, PK(EmpID, ProjectID))
- ❌ EMPLOYEE(EmpID PK, Name);PROJECT(ProjectID PK, Title, OfficeID FK→OFFICE NOT NULL);OFFICE(OfficeID PK, Location);WORKS_ON(EmpID FK, ProjectID FK, PK(EmpID, ProjectID));ASSIGNMENT(EmpID FK, ProjectID FK, StartDate, EndDate, Role, PK(EmpID, ProjectID, StartDate)) (4 lượt chọn)

**4.** `INT1313_DB_000028` · đúng 33/36 (92%)

Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/ff4c98b1-d0f7-4c66-b989-4e182a1d0ff4/1765633227238_De_B.28.png)

- ✅ COMPANY(CompID PK)EMPLOYEE(CompID FK→COMPANY, EmpID, PK(CompID, EmpID))DEPENDENT(CompID, EmpID, DepName, FK(CompID,EmpID)→EMPLOYEE, PK(CompID, EmpID, DepName))INSURANCE(CompID, EmpID, DepName, InsuranceType, FK(CompID,EmpID,DepName)→DEPENDENT, PK(CompID, EmpID, DepName, InsuranceType))
- ❌ COMPANY(CompID PK)EMPLOYEE(CompID FK, EmpID, PK(CompID, EmpID))DEPENDENT(CompID FK, EmpID FK, DepName, PK(CompID, EmpID, DepName))INSURANCE(CompID FK, EmpID FK, DepName FK, InsuranceType, PK(CompID, EmpID, DepName, InsuranceType)) (2 lượt chọn)
- ❌ COMPANY(CompID PK)EMPLOYEE(CompID, EmpID, PK(CompID, EmpID))DEPENDENT(CompID, EmpID, DepName, PK(CompID, EmpID, DepName))INSURANCE(CompID , EmpID, DepName, InsuranceType, PK(CompID, EmpID, DepName, InsuranceType)) (1 lượt chọn)

**5.** `INT1313_DB_000029` · đúng 32/36 (89%)

Given the following ERD, which mapping is correct? ( Cho lược đồ ERD. Ánh xạ đúng là: ) [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/1850b896-4785-43d5-afa6-09cc38820e9e/1765633332448_De_B.29.png)

- ✅ PERSON(PID PK, Name, DOB)STUDENT(PID PK/FK→PERSON, Major, GPA)EMPLOYEE(PID PK/FK→PERSON, Salary, HireDate)STUDENT_EMPLOYEE(PID PK, FK(PID)→STUDENT, FK(PID)→EMPLOYEE, WorkHours)
- ❌ PERSON(PID PK, Name, DOB)STUDENT(PID PK/FK→PERSON, Major, GPA)EMPLOYEE(PID PK/FK→PERSON, Salary, HireDate)STUDENT_EMPLOYEE(PID PK/FK→PERSON, Major, GPA, Salary, HireDate, WorkHours) (3 lượt chọn)
- ❌ PERSON(PID PK, Name, DOB)STUDENT(SID PK, PID FK, Major, GPA)EMPLOYEE(EID PK, PID FK, Salary, HireDate)STUDENT_EMPLOYEE(SEID PK, SID FK, EID FK, WorkHours) (1 lượt chọn)

**6.** `INT1313_DH_000026` · đúng 33/36 (92%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/f57e338a-9378-4ea8-abe5-d57ea71edb40/1766567712486_INT1313_DH_000026.png)

- ✅ STUDENT(SID PK, Name, Major);STUDENT_EMAIL(SID FK→STUDENT, Email, PK(SID, Email));COURSE(CID PK, Title);ENROLL(SID FK→STUDENT, CID FK→COURSE, Semester, Grade, PK(SID, CID, Semester))
- ❌ STUDENT(SID PK, Name, Major);COURSE(CID PK, Title);ENROLL(SID FK, CID FK, Semester, Grade);EMAIL(Email PK, SID FK) (3 lượt chọn)

**7.** `INT1313_DH_000027` · đúng 36/36 (100%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/74834ac7-bf59-4091-9be1-83f9443d8221/1766567915328_INT1313_DH_000027.png)

- ✅ CUSTOMER(CustID PK, Name);ACCOUNT(AccNo PK, CustID FK→CUSTOMER NOT NULL, OpenDate, CloseDate)

**8.** `INT1313_DH_000028` · đúng 29/36 (81%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/5cba8421-4f8b-422d-817b-205554959c78/1766568018277_INT1313_DH_000028.png) Overlapping: một người có thể vừa Student vừa Teacher.

- ✅ PERSON(PID PK, Name, DOB);STUDENT(PID PK/FK→PERSON, Major);TEACHER(PID PK/FK→PERSON, Salary)
- ❌ PERSON(PID PK, Name, DOB);STUDENT(PID PK/FK→PERSON, Major);TEACHER(PID PK/FK→PERSON, Salary);STUDENT_TEACHER(PID PK, FK(PID)→STUDENT, FK(PID)→TEACHER) (6 lượt chọn)
- ❌ PERSON(PID PK, Name, DOB);STUDENT(SID PK, PID FK, Major);TEACHER(TID PK, PID FK, Salary) (1 lượt chọn)

**9.** `INT1313_DM_000026` · đúng 33/36 (92%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/8229d60a-9d08-4824-919f-1d8683c99af9/1766566539056_INT1313_DM_000026.png)

- ✅ DEPARTMENT(DeptID PK, DeptName);EMPLOYEE(EmpID PK, EmpName, DeptID FK→DEPARTMENT NOT NULL, SinceDate)
- ❌ DEPARTMENT(DeptID PK, DeptName);EMPLOYEE(EmpID PK, EmpName);HAS(DeptID FK, EmpID FK, SinceDate, PK(DeptID, EmpID)) (3 lượt chọn)

**10.** `INT1313_DM_000027` · đúng 30/36 (83%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/1b2f0719-5565-4a15-8c74-b1a31c61c1cd/1766566710100_INT1313_DM_000027.png)

- ✅ DOCTOR(DID PK, Name);PATIENT(PID PK, Name);TREATS(DID FK→DOCTOR, PID FK→PATIENT, VisitDate, DiagnosisNote, PK(DID, PID, VisitDate))
- ❌ DOCTOR(DID PK, Name);PATIENT(PID PK, Name);TREATS(DID FK, PID FK, VisitDate, DiagnosisNote, PK(DID, PID)) (4 lượt chọn)
- ❌ DOCTOR(DID PK, Name);PATIENT(PID PK, Name);TREATS(DID FK, PID FK, PK(DID, PID));VISIT(VisitDate PK, DiagnosisNote, DID FK, PID FK) (2 lượt chọn)

**11.** `INT1313_DM_000028` · đúng 34/36 (94%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/64b423ec-00ad-480a-818e-f0cea83b255c/1766569075392_INT1313_DM_000028.png)

- ✅ HOTEL(HotelID PK, Name);GUEST(GuestID PK, Name);ROOM(HotelID FK→HOTEL, RoomNo, Type, PK(HotelID, RoomNo));RESERVATION(HotelID FK, RoomNo FK, GuestID FK, ResvDate, PK(HotelID, RoomNo, GuestID, ResvDate))
- ❌ HOTEL(HotelID PK, Name);ROOM(RoomNo PK, HotelID FK, Type);GUEST(GuestID PK, Name);RESERVATION(RoomNo FK, GuestID FK, ResvDate, PK(RoomNo,GuestID)) (2 lượt chọn)

**12.** `INT1313_DM_000029` · đúng 36/36 (100%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/afc4f990-7612-4d9b-8774-69ca91012e80/1766567259473_INT1313_DM_000029.png)

- ✅ VENDOR(VID PK, Name);COUNTRY(CountryID PK, Name);CONTRACT(ConID PK, Title, CountryID FK→COUNTRY NOT NULL);SIGNS(VID FK→VENDOR, ConID FK→CONTRACT, SignDate, PK(VID, ConID))

**13.** `INT1313_DM_000030` · đúng 35/36 (97%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/a33c00f1-e5a2-4f7d-8ed5-1ba0112db69f/1766567431269_INT1313_DM_000030.png)

- ✅ CUSTOMER(CustID PK, Name, ReferrerID FK→CUSTOMER NULL)
- ❌ CUSTOMER(CustID PK, Name);REFERS(CustID FK, RefCustID FK, PK(RefCustID)) (1 lượt chọn)

**14.** `INT1313_DN_000026` · đúng 35/36 (97%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/179d1c09-72da-463a-a4a1-16582bf211de/1766675903406_image.png) Kết quả của quá trình ánh xạ lược đồ ERD nói trên là:

- ✅ COURSE(CID PK, Title); COURSE_TOPIC(CID FK→COURSE(CID), Topic, PK(CID, Topic)); PREREQ(CID FK→COURSE(CID), PreCID FK→COURSE(CID), MinGrade, PK(CID, PreCID))
- ❌ COURSE(CID PK, Title, Topic); COURSE_TOPIC(CID FK→COURSE(CID), Topic, PK(CID, Topic)); PREREQ(CID FK→COURSE(CID), PreCID FK→COURSE(CID), MinGrade, PK(CID)) (1 lượt chọn)

**15.** `INT1313_DN_000027` · đúng 34/36 (94%)

Cho lược đồ ER: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/a186fe08-bbdd-4fdf-8b42-faf32272ca99/1766675976794_image.png) Kết quả của quá trình ánh xạ lược đồ ERD nói trên là:

- ✅ VENDOR(VID PK, Name); COUNTRY(CountryID PK, Name); CONTRACT(ConID PK, Title, CountryID FK→COUNTRY(CountryID) NOT NULL); SIGNS(VID FK→VENDOR(VID), ConID FK→CONTRACT(ConID), SignDate, PK(VID, ConID))
- ❌ VENDOR(VID PK, Name); CONTRACT(ConID PK, Title, CountryID FK→COUNTRY(CountryID)); COUNTRY(CountryID PK, Name); SIGNS(VID FK→VENDOR(VID), ConID FK→CONTRACT(ConID), CountryID FK→COUNTRY(CountryID)), SignDate, PK(VID, CountryID)) (2 lượt chọn)

**16.** `INT1313_DN_000028` · đúng 33/36 (92%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/0b31dafc-a806-40f1-aa88-4808ae905bbe/1766676082170_image.png) Kết quả của quá trình ánh xạ lược đồ ERD nói trên là:

- ✅ STUDENT(SID PK, Name);TRANSCRIPT(SID FK→STUDENT(SID), Term, GPA, PK(SID, Term)); TRANSCRIPT_NOTE(SID FK, Term FK, NoteNo, PK(SID, Term, NoteNo))
- ❌ STUDENT(SID PK, Name, Term, GPA); TRANSCRIPT(SID FK→STUDENT(SID), Term, GPA, PK(SID, Term)); TRANSCRIPT_NOTE(SID FK→STUDENT(SID), NoteNo, PK(SID,NoteNo)) (3 lượt chọn)

**17.** `INT1313_DN_000029` · đúng 23/36 (64%)

ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/b1b36ab7-4708-48d0-857f-21e02687e081/1766676594449_image.png) Kết quả của quá trình ánh xạ lược đồ ERD nói trên là:

- ✅ AIRLINE(AirlineID PK, Name); AIRPORT(AirportID PK, Name); FLIGHT(FlightID PK, AirlineID FK→AIRLINE(AirLineID) NOT NULL, OriginAirportID FK→AIRPORT(AirPortID) NOT NULL, DestAirportID FK→AIRPORT(AirPortID) NOT NULL, LandTime, DepartTime, Date)
- ❌ AIRLINE(AirlineID PK, Name); AIRPORT(AirportID PK, Name); FLIGHT(FlightID PK, Seats); DEPARTS(FlightID FK→FLIGHT(FlightID), AirportID FK→AIRPORT(AirPortID) NOT NULL, Time); LANDS(FlightID FK→FLIGHT(FlightID) NOT NULL, AirportID FK→AIRPORT(AirPortID), Time); OPERATES(AirLineID FK→AIRLINE(AirLineID), FlightID FK→FLIGHT(FlightID) NOT NULL, Date, PK(AirLineID, FlightID)) (13 lượt chọn)

**18.** `INT1313_DN_000030` · đúng 36/36 (100%)

ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/4915e976-fb62-465b-8b53-bf86178ac05a/1766676661310_image.png) Kết quả của quá trình ánh xạ lược đồ ER nói trên là:

- ✅ BUILDING(BuildingID PK, Street, City, Zip);BUILDING_FACILITY(BuildingID FK→BUILDING, FacilityName, PK(BuildingID, FacilityName))

**19.** `INT1313_DO_000026` · đúng 34/36 (94%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/acf72486-7f60-41a3-aa98-2dbbefdcca17/1766571240252_INT1313_DO_000026.drawio.png)

- ✅ PROFESSOR(ProfID PK, Name);DEPARTMENT(DeptID PK, DeptName, ChairProfID FK→PROFESSOR NOT NULL UNIQUE)
- ❌ PROFESSOR(ProfID PK, Name);DEPARTMENT(DeptID PK, DeptName, ProfID FK) (2 lượt chọn)

**20.** `INT1313_DO_000027` · đúng 32/36 (89%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/f2e095a9-41ab-4a59-aef3-395abeec5cd1/1766571334915_INT1313_DO_000027.drawio.png)

- ✅ CATEGORY(CatID PK, Name);PRODUCT(ProdID PK, Name, CatID FK→CATEGORY NOT NULL, AddedOn)
- ❌ CATEGORY(CatID PK, Name);PRODUCT(ProdID PK, Name);CATEGORIZES(CatID FK, ProdID FK, AddedOn, PK(CatID,ProdID)) (2 lượt chọn)
- ❌ CATEGORY(CatID PK, Name);PRODUCT(ProdID PK, Name, CatID FK→CATEGORY) (2 lượt chọn)

**21.** `INT1313_DO_000028` · đúng 33/36 (92%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/334699a3-7a25-4497-a54a-6cc8f2f39962/1766575123116_INT1313_DO_000028.drawio.png)

- ✅ AIRLINE(AirlineID PK, Name);AIRPORT(AirportID PK, Name);FLIGHT(FlightID PK, AirlineID FK→AIRLINE NOT NULL, OriginAirportID FK→AIRPORT NOT NULL, DestAirportID FK→AIRPORT NOT NULL)
- ❌ AIRLINE(AirlineID PK, Name);AIRPORT(AirportID PK, Name);FLIGHT(FlightID PK, AirlineID FK);ROUTE(FlightID FK, FromAirportID, ToAirportID, PK(FromAirportID,ToAirportID)) (3 lượt chọn)

**22.** `INT1313_DO_000029` · đúng 35/36 (97%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/28b05cc4-b512-4cc6-aa11-754de9ab4d64/1766571725649_INT1313_DO_000029.drawio.png)

- ✅ CITIZEN(CID PK, Name);PASSPORT(PassportNo PK, IssueDate, CID FK→CITIZEN NOT NULL UNIQUE)
- ❌ CITIZEN(CID PK, Name); PASSPORT(PassportNo PK, IssueDate);OWNS(CID FK, PassportNo FK, IssueDate, PK(CID)) (1 lượt chọn)

**23.** `INT1313_DO_000030` · đúng 35/36 (97%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/f67bbf57-5108-46c5-85cc-39e24e76af1a/1766571811576_INT1313_DO_000030.png)

- ✅ MARKET(MarketID PK, Name);MARKET_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber));FARMER(FarmerID PK, Name);CROP(CropID PK, Name);SUPPLY(FarmerID FK→FARMER, CropID FK→CROP, MarketID FK→MARKET, Price, PK(FarmerID, CropID, MarketID))
- ❌ MARKET(MarketID PK, Name);MARKET_PHONE(MarketID FK, PhoneType, PhoneNumber, PK(PhoneNumber));FARMER(FarmerID PK, Name); CROP(CropID PK, Name);CROP(CropID PK, Name);SUPPLY(FarmerID, CropID, MarketID, Price) (1 lượt chọn)

**24.** `INT1313_DT_000026` · đúng 32/36 (89%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/9258c292-96ff-4da7-bbb8-c7b73b95f012/1766569131807_INT1313_DT_000026.png)

- ✅ VEHICLE(VID PK, Model, DID FK→DRIVER NOT NULL UNIQUE, AssignedDate);DRIVER(DID PK, Name)
- ❌ VEHICLE(VID PK, Model); DRIVER(DID PK, Name);ASSIGNED_TO(VID PK/FK→VEHICLE, DID FK→DRIVER, AssignedDate) (4 lượt chọn)

**25.** `INT1313_DT_000028` · đúng 33/36 (92%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/9eef49d9-1eb1-4d55-b554-b9863e71549c/1766569369530_INT1313_DT_000028.png)

- ✅ STUDENT(SID PK, Name);TRANSCRIPT(SID FK→STUDENT, Term, GPA, PK(SID, Term));TRANSCRIPT_NOTE(SID FK, Term FK, NoteNo, Text, PK(SID, Term, NoteNo))
- ❌ STUDENT(SID PK, Name);TRANSCRIPT(SID FK, Term, GPA, PK(Term));NOTE(SID FK, Term FK, NoteNo, Text, PK(NoteNo)) (3 lượt chọn)

**26.** `INT1313_DT_000029` · đúng 35/36 (97%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/5a369caf-438f-4a9d-a3ff-ffa809a0188c/1766570408926_INT1313_DT_000029.png)

- ✅ ORDERS(OrderID PK, OrderDate);PRODUCT(ProdID PK, ProdName);LINE(OrderID FK→ORDERS, LineNo, ProdID FK→PRODUCT NOT NULL, Qty, UnitPrice, PK(OrderID, LineNo))
- ❌ ORDERS(OrderID PK, OrderDate);PRODUCT(ProdID PK, ProdName);LINE(OrderID FK, LineNo, ProdID FK, Qty, UnitPrice, PK(LineNo)) (1 lượt chọn)

**27.** `INT1313_DT_000030` · đúng 36/36 (100%)

Cho lược đồ ER, ánh xạ nào đưới đây phù hợp với lược đồ đã cho. [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/e967eaae-fe07-49fe-8d51-c8c64912c207/1766571105687_INT1313_DT_000030.drawio.png)

- ✅ DOCTOR(DID PK, Name);CLINIC(ClinicID PK, Name);WORKS_AT(DID FK→DOCTOR, ClinicID FK→CLINIC, DayOfWeek, StartTime, EndTime, PK(DID, ClinicID, DayOfWeek, StartTime))

**28.** `INT1313_ERD LY THUYET_071984` · đúng 36/36 (100%)

Cho lược đồ: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/01e4165b-e420-4a0c-affe-97a58f78b161/1764124915646_image.png) Quan hệ nào đưới đây thể hiện lược đồ trên?

- ✅ PERSON(PID PK,…); STUDENT(PID PK/FK→PERSON,…); STAFF(PID PK/FK→PERSON,…)

**29.** `INT1313_ERD LY THUYET_550016` · đúng 36/36 (100%)

Trong ER, thuộc tính tổng hợp Address{Street, City, Zip} của Customer khi ánh xạ sang mô hình quan hệ nên được biểu diễn như thế nào?

- ✅ Tách thành các cột riêng trong cùng bảng CUSTOMER (Street, City, Zip)

**30.** `INT1313_ERD LY THUYET_558070` · đúng 35/36 (97%)

Trong lược đồ quan hệ, thuộc tính dẫn xuất của ER thường được xử lý thế nào khi ánh xạ sang quan hệ?

- ✅ Bỏ qua và tính bằng view/truy vấn khi cần
- ❌ Bắt buộc lưu thành một cột NOT NULL (1 lượt chọn)

**31.** `INT1313_ERD LY THUYET_838694` · đúng 36/36 (100%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/5d35355b-486f-40de-af05-04a8f4c10010/1764124801927_image.png) Quan hệ nào dưới đây thể hiện lược đồ trên ?

- ✅ TEAM(TID PK); TOURN(TrID PK); PARTICIPATE(TID FK, TrID FK, Result, PK(TID,TrID))

**32.** `INT1313_ERD MAPPING_009348` · đúng 24/36 (67%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/b9ca5825-5299-4d7a-8084-da023ed25f5c/1764123232700_image.png) Quan hệ nào dưới đây thể hiện lược đồ trên?

- ✅ SYLLABUS(CID UNIQUE/FK→COURSE)
- ❌ COURSE(SID UNIQUE/FK→SYLLABUS) (9 lượt chọn)
- ❌ COURSE_SYLLABUS(CID,SID) PK(CID,SID) (3 lượt chọn)

**33.** `INT1313_ERD MAPPING_402066` · đúng 36/36 (100%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/e9475a30-bab4-4ab0-b70b-2abd4e74e5bd/1764123945794_image.png) Quan hệ nào dưới thể hiện lược đô trên?

- ✅ SUPPLIER(SID PK); PART(PID PK); SUPPLY(SID FK, PID FK, Price, PK(SID,PID))

**34.** `INT1313_ERD MAPPING_459526` · đúng 36/36 (100%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/04c17257-441f-42c5-b5da-aec492418baa/1764123861174_image.png) Quan hệ nào dưới đây thể hiện lược đồ trên ?

- ✅ PRESC(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID,PatientID,MedID,Date))

**35.** `INT1313_ERD MAPPING_558648` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/413e88a5-7b2b-4e12-9f71-ec73ef44eaa1/1764121600168_image.png) Ánh xạ nào dưới đây tương ứng với quan hệ trên ?

- ✅ ORDR(OID PK); PRODUCT(PID PK); CONTAINS(OID FK,PID FK,Qty, PK(OID,PID))

**36.** `INT1313_ERD MAPPING_719370` · đúng 26/36 (72%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/50c51c51-cc6a-4db1-9710-69e8d56e0f96/1764122653873_image.png) Quan hệ nào dưới đây thể hiện ERD trên?

- ✅ PASSPORT(PID UNIQUE/FK→PERSON)
- ❌ PERSON(PassID UNIQUE/FK→PASSPORT) (9 lượt chọn)
- ❌ PERSON_PASS(PID,PassID) (1 lượt chọn)

**37.** `INT1313_ERD MAPPING_743103` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/5e33a77b-1229-40f2-bca3-c03d96c3a519/1764122713160_image.png) Quan hệ nào dưới đây thể hiện ERD trên?

- ✅ LIB(LID PK); BOOK(BID PK, LID FK→LIB)

**38.** `INT1313_ERD MAPPING_748571` · đúng 36/36 (100%)

Cho lược đồ ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/a4c8a28e-8fa2-4f74-ba17-d796c9edb3fa/1764123394545_image.png) Quan hệ nào dưới đây thể hiện lược đồ trên ?

- ✅ VEHICLE(VID PK); CAR(VID PK/FK→VEHICLE, Seats); TRUCK(VID PK/FK→VEHICLE, Capacity)

**39.** `INT1313_ERD MAPPING_901869` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/b5b916f9-b7e9-4432-ba32-ad713b900616/1764122247498_image.png) Mô hình quan hệ nào dưới đây tương ứng với ERD?

- ✅ ANIMAL(AID PK); DOG(AID PK/FK→ANIMAL,Breed); CAT(AID PK/FK→ANIMAL,Color)

**40.** `INT1313_ERD MAPPING_981537` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/72fc7ee4-6cfa-42c8-a979-d911657e26d8/1764122555624_image.png) Quan hệ nào dưới đây thể hiện ERD trên ?

- ✅ EMP(EID PK); TASK(TID PK); ASSIGN(EID FK,TID FK, Date, PK(EID,TID,Date))

**41.** `INT1313_ERD_468274` · đúng 36/36 (100%)

Trong ER, thuộc tính đa trị Phone của thực thể Employee nên được ánh xạ sang mô hình quan hệ như thế nào?

- ✅ Tạo bảng EMP_PHONE(EID, Phone), PK(EID, Phone), EID là FK→EMPLOYEE

**42.** `INT1313_ERD_607489` · đúng 34/36 (94%)

Trong mô hình ER, ràng buộc toàn bộ của thực thể X vào quan hệ 1–N với thực thể Y có nghĩa là gì?

- ✅ Mọi thể hiện của X phải tham gia ít nhất một lần vào quan hệ với Y
- ❌ Mọi thể hiện của Y đều phải tham gia vào quan hệ với X (2 lượt chọn)

**43.** `INT1313_S1_292752` · đúng 35/36 (97%)

Cho lược đồ ERD mô tả: “Một khách hàng có thể có nhiều đơn hàng; mỗi đơn hàng thuộc về đúng một khách hàng.” Quan hệ nào đúng?

- ✅ KHÁCH_HÀNG(1) – ĐƠN_HÀNG(N)
- ❌ KHÁCH_HÀNG(N) – ĐƠN_HÀNG(1) (1 lượt chọn)

**44.** `INT1313_S1_473203` · đúng 36/36 (100%)

Trong lược đồ ERD, thuộc tính Số CMND của thực thể Giảng viên là duy nhất cho mỗi giảng viên. Số CMND được biểu diễn là loại thuộc tính gì?

- ✅ Thuộc tính khóa

**45.** `INT1313_S1_952931` · đúng 36/36 (100%)

Trong mô hình ERD, thuộc tính đa trị được biểu diễn bằng:

- ✅ Hình elip đôi

**46.** `INT1313_S5_031135` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/66915e76-c736-4e1b-b5e6-902e4da566ad/1763223911767_INT1313_S5_031135.png) Hãy chọn lược đồ quan hệ đúng.

- ✅ STUDENT(SID PK); COURSE(CID PK); ENROLL(SID FK, CID FK, EnrollmentDate, PK(SID,CID))

**47.** `INT1313_S5_070754` · đúng 36/36 (100%)

ERD: Product có thuộc tính đa trị Tag. Chọn ánh xạ đúng.

- ✅ PRODUCT(PID PK, ...); PRODUCT_TAG(PID FK, Tag, PK(PID,Tag))

**48.** `INT1313_S5_112937` · đúng 35/36 (97%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/f2224b4e-0f69-4d6e-af0a-39b9adc53b64/1763221515016_INT1313_S5_112937.png) Hãy chọn lược đồ tương ứng.

- ✅ EMP(EID PK, ...); DEP(EID FK, DepName, BirthDate, PK(EID,DepName))
- ❌ EMP(EID PK); EMP_DEP(EID, DepName) (1 lượt chọn)

**49.** `INT1313_S5_267696` · đúng 36/36 (100%)

Cho ERD . [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/b7d7ea1c-8d98-4d8b-b5d2-0fb692b7a940/1763224165868_INT1313_S5_267696.png) Hãy chọn lược đồ tương ứng.

- ✅ NHANVIEN(NVID PK); DUAN(DID PK); THAMGIA(NVID FK, DID FK, VaiTro, PK(NVID,DID))

**50.** `INT1313_S5_354915` · đúng 33/36 (92%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/c40271e3-356d-4801-91c9-52b3d72b4e74/1763223654477_INT1313_S5_354915.png) Hãy chọn lược đồ tương ứng.

- ✅ COURSE(CID PK, SyllabusID UNIQUE/FK→SYLLABUS); SYLLABUS(SID PK, ...)
- ❌ COURSE(CID PK); SYLLABUS(SID PK, CID FK) và bỏ ràng buộc 1–1 (2 lượt chọn)
- ❌ COURSE(CID PK); SYLLABUS(SID PK) và bảng trung gian COURSE_SYLLABUS (1 lượt chọn)

**51.** `INT1313_S5_427602` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/dbc32544-08a0-4506-b87b-ad2e79a8621e/1763118687752_INT1313_S5_427602.png) Chọn ánh xạ thể hiện đúng quan hệ.

- ✅ PRESCRIPTION(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID,PatientID,MedID,Date))

**52.** `INT1313_S5_647218` · đúng 35/36 (97%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/42096430-59c2-4318-9990-5502b947e10e/1763223493959_INT1313_S5_647218.png) Hãy chọn chọn lược đồ đúng.

- ✅ PROJECT(ProjectID PK, DeptID FK REFERENCES DEPARTMENT(DeptID), ...); DEPARTMENT(DeptID PK, ...)
- ❌ DEPARTMENT(DeptID PK); PROJECT(ProjectID PK); DEPT_PROJECT(DeptID, ProjectID) (1 lượt chọn)

**53.** `INT1313_S5_810131` · đúng 36/36 (100%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/b9c97eb4-d3fb-4166-914f-d68e24b619b7/1763221158057_INT1313_S5_810131.png) Hãy chọn lược đồ tương ứng.

- ✅ SUPPLIER(SID PK); PART(PID PK); SUPPLY(SID FK, PID FK, Price, PK(SID,PID))

**54.** `INT1313_S5_860356` · đúng 34/36 (94%)

Cho ERD: [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/87273bc9-c2f2-4568-9244-da1eb93928eb/1763224031956_INT1313_S5_860356.png) Hãy chọn lược đồ tương ứng.

- ✅ CUSTOMER(CustID PK, ...); ORDER(OrderID PK, CustID FK→CUSTOMER)
- ❌ CUSTOMER(CustID PK, ...); ORDER(OrderID PK); CUST_ORDER(CustID, OrderID) (1 lượt chọn)
- ❌ CUSTOMER(CustID PK, OrderID FK); ORDER(OrderID PK, ...) (1 lượt chọn)

**55.** `INT1313_S5_901186` · đúng 36/36 (100%)

Cho ERD [hình](https://dbapi.ptit.edu.vn/api/assignment/exam-media/files/questions/85f9d738-48c3-4a2d-b2eb-6a5d65d734eb/1763220916861_INT1313_S5_901186.png) Hãy chọn lược đồ tương ứng.

- ✅ VEHICLE(VID PK, Make); CAR(VID PK/FK→VEHICLE, Seats); TRUCK(VID PK/FK→VEHICLE, Capacity)
