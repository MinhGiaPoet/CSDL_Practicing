# Ngân hàng đề Test 1: "Chương 1 và Mô hình EER" (55 câu)

Mã bài trên DB-Lab `06224658`, thi 12:15–13:15 ngày 28/09/2026.
Chép tóm tắt từ 32 ảnh trong `AnhGoc/Test1_EER_FirstTestCSDL.7z`, cộng bản chép chữ 46 ảnh đã gửi DeepSeek
(file tổng hợp Gemini/DeepSeek, 05/12/2026; ảnh gốc nằm trong thư mục OneDrive `Pictures\csdl` của bạn, chưa có trong repo).
Đã có **43/55 câu**; còn thiếu câu 1, 25, 29, 30, 32, 37, 38, 39, 43, 46, 52, 53. Đáp án do Claude tự giải.
Đáp án hệ thống của đủ 55 câu (kèm tỉ lệ lớp làm đúng) ở `DapAnChinhThuc/Test1_EER.md`; **chưa đối chiếu từng câu** với bảng dưới.
Gần như toàn bộ là dạng **"Cho lược đồ ER (hình vẽ), ánh xạ nào sang mô hình quan hệ là đúng?"**.
Đáp án viết dạng `TABLE(Col PK, Col FK→REF NOT NULL UNIQUE, …, PK(a,b))`.

## Nhận xét cách ra đề
- Đáp án đúng thường là **đáp án đầy đủ nhất**: có `FK→BẢNG`, `NOT NULL` khi bên đó vẽ nét đôi (tham gia toàn phần),
  `UNIQUE` cho 1:1, `PK(...)` đủ thành phần.
- Đáp án nhiễu điển hình: FK đặt sai phía; M:N không có bảng trung gian; PK bảng trung gian sai (chỉ 1 cột, hoặc là thuộc tính liên kết);
  đa trị lưu thành `TEXT`, `Phone1/2/3`, hoặc bảng riêng thiếu FK; gộp mọi thứ vào một bảng; ISA bỏ bảng cha hoặc con dùng PK riêng;
  thực thể yếu thiếu PK của bảng chủ; thuộc tính phức hợp giữ nguyên tên cha thay vì tách cột con.
- Có câu lặp lại, chỉ đổi tên hoặc vị trí đáp án: 12 ≡ 33, 16 ≡ 55, 19 ≡ 28, 7 ≈ 50, 13 ≈ 22,
  6 ≈ 11 (cùng kiểu "has" không ghi bản số), 10 ≈ 8 (mũi tên chỉ phía "một").
- Có câu song ngữ ("Given the following ERD, which relational mapping is correct? (Cho lược đồ ERD, ánh xạ đúng sang mô hình quan hệ là:)").
- Ký hiệu ERD dùng trong đề: chữ nhật đôi = thực thể yếu, thoi đôi = liên kết định danh, elip đôi = đa trị,
  elip có nhánh con = phức hợp, gạch chân nét đứt = khóa bộ phận, nét đôi = tham gia toàn phần, `0..1`, `1`, `N`, `M`,
  chân chim (crow's foot), mũi tên chỉ phía "một", tam giác ISA (có ghi Overlapping / nét đôi = toàn bộ).

## Các câu đã thấy và đáp án

| Câu | Nội dung ERD | Đáp án đúng (tóm tắt) |
|---|---|---|
| 2 | Employee —Works_On (phức hợp Assignment: StartDate, Role, EndDate)— Project (M:N); Project —located_in— Office (N:1, Project toàn phần) | **D**: PROJECT(…, OfficeID FK→OFFICE NOT NULL); WORKS_ON(EmpID FK, ProjectID FK, StartDate, EndDate, Role, PK(EmpID, ProjectID)) |
| 3 | Professor `0..1` —chairs— `1` Department (Department nét đôi) | **C**: DEPARTMENT(DeptID PK, DeptName, ChairProfID FK→PROFESSOR NOT NULL UNIQUE) |
| 4 | Order —contains(Quantity)— Product (không ghi bản số, hiểu là M:N) | **A**: CONTAINS(OID FK, PID FK, Qty, PK(OID, PID)) |
| 5 | Citizen `0..1` —owns(IssueDate)— `1` Passport (Passport nét đôi) | **B**: PASSPORT(PassportNo PK, IssueDate, CID FK→CITIZEN NOT NULL UNIQUE) |
| 6 | Person —has— Passport, không ghi bản số | **C**: PASSPORT(PID UNIQUE/FK→PERSON). Suy theo câu 5: 1:1, FK `UNIQUE` đặt ở bên hộ chiếu. Vì hình không ghi bản số nên B (FK ở PERSON) cũng có lý; A không có PK, D bỏ ràng buộc |
| 7 | ISA: Vehicle(VID, Make) → Car(Seats), Truck(Capacity) | **C**: VEHICLE(VID PK, Make); CAR(VID PK/FK→VEHICLE, Seats); TRUCK(VID PK/FK→VEHICLE, Capacity) |
| 8 | Department ← manages — Project (nhiều Project, một Department) | **B**: PROJECT(ProjectID PK, DeptID FK REFERENCES DEPARTMENT, …) |
| 9 | Clinic M —works_at— N Doctor (Doctor nét đôi), works_at có phức hợp Schedule(DayOfWeek, StartTime, EndTime) | **D**: WORKS_AT(DID FK→DOCTOR, ClinicID FK→CLINIC, DayOfWeek, StartTime, EndTime, PK(DID, ClinicID, DayOfWeek, StartTime)). A lưu Schedule TEXT, B có PK(DayOfWeek), C bỏ bảng liên kết. Theo quy tắc chuẩn PK(DID, ClinicID) là đủ; D thêm DayOfWeek, StartTime để một bác sĩ có nhiều ca ở một phòng khám (giống ghi chú câu 21) |
| 10 | Customer ← places — Order (mũi tên chỉ về Customer) | **C**: ORDER(OrderID PK, CustID FK→CUSTOMER) |
| 11 | Course —has— Syllabus, không ghi bản số | **C** (suy theo câu 5, 6): SYLLABUS(CID UNIQUE/FK→COURSE). D là cách ánh xạ M:N, chỉ đúng nếu hình vẽ M:N. Ảnh chụp lúc thi đang tích D |
| 12 | Tam phân prescribes(Dose, Date) giữa Doctor, Patient, Medication | **C**: PRESCRIPTION(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID, PatientID, MedID, Date)) |
| 13 | Student 1 —has— N Transcript (yếu, khóa bộ phận Term), Transcript có đa trị phức hợp Note(NoteNo, Text) | **C**: TRANSCRIPT(SID FK→STUDENT, Term, GPA, PK(SID, Term)); TRANSCRIPT_NOTE(SID FK, Term FK, NoteNo, Text, PK(SID, Term, NoteNo)) |
| 14 | Ràng buộc toàn bộ của X vào liên kết 1–N với Y nghĩa là gì? | **B**: mọi thể hiện của X phải tham gia ít nhất một lần vào liên kết với Y |
| 15 | "Một khách hàng có nhiều đơn hàng; mỗi đơn thuộc đúng một khách hàng" | **A**: KHÁCH_HÀNG(1) – ĐƠN_HÀNG(N) |
| 16 | Suppliers —supplies(Price)— Parts | **C**: SUPPLY(SID FK, PID FK, Price, PK(SID, PID)) |
| 17 | COURSE(CID, Title, đa trị Topic), PREREQ đệ quy M:N có MinGrade | **C**: COURSE(CID PK, Title); COURSE_TOPIC(CID FK, Topic, PK(CID,Topic)); PREREQ(CID FK, PreCID FK, MinGrade, PK(CID,PreCID)) |
| 18 | Customer `1` —owns— `N` Account (Account nét đôi), Account có phức hợp Period(OpenDate, CloseDate) | **C**: ACCOUNT(AccNo PK, CustID FK→CUSTOMER NOT NULL, OpenDate, CloseDate) |
| 19, 28 | Vendor N —signs(SignDate)— M Contract; Contract N (nét đôi) —belongs_to— 1 Country | **D** (câu 19) / **C** (câu 28): CONTRACT(…, CountryID FK→COUNTRY NOT NULL); SIGNS(VID FK, ConID FK, SignDate, PK(VID, ConID)) |
| 20 | Thuộc tính đa trị Phone của Employee | **D**: EMP_PHONE(EID, Phone), PK(EID, Phone), EID FK→EMPLOYEE |
| 21 | Doctor N —treats(VisitDate, DiagnosisNote)— M Patient | **C** theo quy tắc M:N chuẩn (PK(DID, PID)). D đưa VisitDate vào PK để một bác sĩ khám một bệnh nhân nhiều lần; nếu đề muốn mô hình nhiều lần khám thì D. Ghi chú: chưa chắc giảng viên chọn đáp án nào |
| 22 | Student 1 —Has— N Transcript (yếu, khóa bộ phận Term), Transcript có đa trị NoteNo | **A**: TRANSCRIPT(SID FK, Term, GPA, PK(SID, Term)); TRANSCRIPT_NOTE(SID, Term, NoteNo, PK(SID, Term, NoteNo)) |
| 23 | Product có đa trị Tag | **C**: PRODUCT_TAG(PID FK, Tag, PK(PID, Tag)) |
| 24 | Library —registers— Member (Member toàn phần, N:1); Member —borrows— Book (M:N) | **A**: MEMBER(…, LibraryID FK→LIBRARY NOT NULL); BORROWS(MemberID FK, BookID FK, PK(MemberID, BookID)) |
| 26 | Employee —has— Dependent (thực thể yếu) | **C**: DEP(EID FK, DepName, BirthDate, PK(EID, DepName)) |
| 27 | Student —enrolls(EnrollmentDate)— Course | **B**: ENROLL(SID FK, CID FK, EnrollmentDate, PK(SID, CID)) |
| 31 | ISA Overlapping: Person(PID, Name, DOB) → Student(Major), Teacher(Salary) | **A**: PERSON; STUDENT(PID PK/FK→PERSON, Major); TEACHER(PID PK/FK→PERSON, Salary) |
| 33 | Tam phân prescribes (Dose, Date) giữa Doctor, Patient, Medication | **D**: PRESC(DoctorID FK, PatientID FK, MedID FK, Dose, Date, PK(DoctorID, PatientID, MedID, Date)) |
| 34 | Tam phân Supply(Price) giữa Farmer, Crop, Market; Market có đa trị phức hợp ContactPhone(PhoneType, PhoneNumber) | **A**: MARKET_PHONE(MarketID FK, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber)); SUPPLY(FarmerID FK, CropID FK, MarketID FK, Price, PK(FarmerID, CropID, MarketID)) |
| 35 | Company —employs— Employee (yếu), Employee —has— Dependent (yếu), Dependent —enrolls— Insurance (yếu) | **C**: khóa lan dần: EMPLOYEE PK(CompID, EmpID); DEPENDENT PK(CompID, EmpID, DepName); INSURANCE PK(CompID, EmpID, DepName, InsuranceType), FK đầy đủ |
| 36 | ISA toàn bộ (nét đôi): Person → Student, Staff | **C**: PERSON; STUDENT(PID PK/FK→PERSON); STAFF(PID PK/FK→PERSON) |
| 40 | Thuộc tính dẫn xuất xử lý thế nào? | **B**: bỏ qua, tính bằng view / truy vấn khi cần |
| 41 | NHANVIEN —THAMGIA(VAITRO)— DUAN | **B**: THAMGIA(NVID FK, DID FK, VaiTro, PK(NVID, DID)) |
| 42 | Hospital —admits— Patient (Patient toàn phần); Patient —diagnosed_with— Disease (M:N) | **D**: PATIENT(…, HospitalID FK→HOSPITAL NOT NULL); DIAGNOSED_WITH(PatientID FK, DiseaseID FK, PK(PatientID, DiseaseID)) |
| 44 | Team —participates(Result)— Tournament (M:N) | **C**: PARTICIPATE(TID FK, TrID FK, Result, PK(TID, TrID)) |
| 45 | Airline —Operates(Date)— Flight; Flight —Lands(Time)/Departs(Time)— Airport | **C**: có bảng DEPARTS, LANDS, OPERATES riêng với FK đầy đủ |
| 47 | Hotel 1 —has— N Room (yếu, khóa bộ phận RoomNo); Room N —reserved_by(ResvDate)— M Guest | **A**: ROOM(HotelID FK, RoomNo, Type, PK(HotelID, RoomNo)); RESERVATION(HotelID, RoomNo, GuestID, ResvDate, PK(HotelID, RoomNo, GuestID, ResvDate)) |
| 48 | Thuộc tính đa trị biểu diễn bằng? | **D**: hình elip đôi |
| 49 | Building có phức hợp Address(Street, City, ZIPcode) và đa trị FacilityName | **C**: BUILDING(BuildingID PK, Street, City, Zip); BUILDING_FACILITY(BuildingID FK, FacilityName, PK(BuildingID, FacilityName)) |
| 50 | ISA: Vehicle(VID) → Car(Seats), Truck(Capacity) | **A**: CAR(VID PK/FK→VEHICLE, Seats); TRUCK(VID PK/FK→VEHICLE, Capacity) |
| 51 | ISA toàn bộ: Animal(AID) → Dog(Breed), Cat(Color) | **D**: ANIMAL; DOG(AID PK/FK→ANIMAL, Breed); CAT(AID PK/FK→ANIMAL, Color) |
| 54 | Customer đệ quy refers (N — 0..1) | **D**: CUSTOMER(CustID PK, Name, ReferrerID FK→CUSTOMER NULL) |
| 55 | Supplier —supplies(Price)— Part | **D**: SUPPLY(SID FK, PID FK, Price, PK(SID, PID)) |
