# Đáp án chính thức: Test 2 "RA - ATTT" (9/10/2026)

Trích từ file kết quả thi xuất trên DB-Lab (gửi qua Google Classroom; tên file ghi ngày 16/10/2026), 36 bài làm, mỗi bài 74 câu, gồm **73 nội dung câu khác nhau**.
File gốc có họ tên, mã sinh viên, IP của cả lớp nên **không đưa lên repo**; ở đây chỉ giữ mã câu, nội dung, đáp án đúng
và số liệu gộp của cả lớp.

- **Đáp án đúng** lấy từ cột "Đáp án đúng" của hệ thống (đã kiểm: cột Đúng/Sai khớp 100% với phép so chuỗi).
- **Phương án sai** chỉ gồm những phương án có người chọn, nên danh sách phương án có thể thiếu.
- Thứ tự câu bị xáo cho từng người, nên không biết số câu (Câu 1, Câu 2…) trong đề; câu được xếp theo mã câu.
- Điểm cả lớp: trung bình 8.67, trung vị 8.78 (thang 10).

## 10 câu lớp làm sai nhiều nhất

| # | Mã câu | Tỉ lệ đúng | Đầu câu |
|---|---|---|---|
| 54 | `INT1313_DY_000004` | 12/36 (33%) | Ràng buộc toàn phần: Nếu mọi EMPLOYEE bắt buộc thuộc một DEPARTMENT (total participation p… |
| 10 | `INT1313_DB_000020` | 17/36 (47%) | Given STUDENT(SID, Major), COURSE(CID, Title, Dept), ENROLL(SID, CID). Retrieve Titles of … |
| 5 | `INT1313_DA_000019` | 20/36 (56%) | Given STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, … |
| 6 | `INT1313_DA_000020` | 22/35 (63%) | Given STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, … |
| 49 | `INT1313_DT_000017` | 25/36 (69%) | COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học. (Giả sử Title là duy nhất).PRER… |
| 21 | `INT1313_DH_000017` | 26/36 (72%) | STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.CLUB(ClubID, ClubName): Chứa thôn… |
| 43 | `INT1313_DS_000017` | 26/36 (72%) | STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits)… |
| 13 | `INT1313_DE_000005` | 27/36 (75%) | Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính E… |
| 11 | `INT1313_DB_000030` | 27/35 (77%) | Supplier has a multivalued attribute ContactPhone (PhoneType, PhoneNumber). There is a ter… |
| 45 | `INT1313_DS_000019` | 27/35 (77%) | COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.STUDENT(SID, Name, Major, GPA): … |

## Toàn bộ câu hỏi

**1.** `INT1313_DA_000005` · đúng 30/36 (83%)

Employee management system: each Employee can have many Skills, and each Skill can belong to many Employees. Which design is the most normalized? ( Hệ thống quản lý nhân viên: mỗi Employee có thể có nhiều kỹ năng (Skill), một Skill có thể thuộc về nhiều Employee. Cách thiết kế nào sau đây là hợp lý nhất, tránh dư thừa dữ liệu? )

- ✅ EMP(EID PK, Name); EMP_SKILL(EID FK, Skill, PK(EID,Skill))
- ❌ SKILL(Skill PK); EMP(EID PK, Name, Skill FK→SKILL) (5 lượt chọn)
- ❌ EMP(EID PK, Name, Skill1, Skill2, Skill3) (1 lượt chọn)

**2.** `INT1313_DA_000016` · đúng 34/36 (94%)

Given STUDENT(SID, Name, Major, GPA). Get (SID, Name) of students whose Major being 'CS'. Which relational algebra expression is correct? ( Cho STUDENT(SID, Name, Major, GPA). Lấy (SID, Name) của sinh viên có Major là 'CS'. Biểu thức đại số quan hệ nào đúng? )

- ✅ `π_{SID,Name}(σ_{Major='CS'}(STUDENT))`
- ❌ `σ_{Major='CS'}(π_{SID,Name}(STUDENT))` (2 lượt chọn)

**3.** `INT1313_DA_000017` · đúng 34/36 (94%)

Given STUDENT, COURSE(CID, Title, Dept), ENROLL(SID, CID, Semester, Grade). Get Names of students enrolled in course with title being 'Database'. Which expression is correct? ( Cho STUDENT, COURSE(CID, Title, Dept), ENROLL(SID, CID, Semester, Grade). Lấy Name của sinh viên đăng ký học môn có title là 'Database'. Biểu thức đúng là: )

- ✅ `π_{Name}(σ_{Title='Database'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Name}(σ_{CID∈π_{CID}(σ_{Title='Database'}(COURSE))}(STUDENT ⋈ ENROLL))` (1 lượt chọn)
- ❌ `σ_{Name}(π_{Title='Database'}(STUDENT ⋈ ENROLL ⋈ COURSE))` (1 lượt chọn)

**4.** `INT1313_DA_000018` · đúng 34/36 (94%)

Given STUDENT(SID, Name, GPA), ENROLL(SID, CID, Semester, Grade). Get (SID, CID) pairs of students whose GPA greater than 3.0. Which expression is correct?(Cho STUDENT(SID, Name, GPA), ENROLL(SID, CID, Semester, Grade). Lấy các cặp (SID, CID) của sinh viên có GPA lớn hơn 3.0. Biểu thức đúng là:)

- ✅ `π_{SID,CID}(σ_{GPA>3.0}(STUDENT ⋈ ENROLL))`
- ❌ `σ_{SID,CID}(π_{GPA>3.0}(STUDENT ⋈ ENROLL))` (1 lượt chọn)
- ❌ `σ_{GPA>3.0}(π_{SID,CID}(STUDENT ⋈ ENROLL))` (1 lượt chọn)

**5.** `INT1313_DA_000019` · đúng 20/36 (56%)

Given STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Retrieve the Title of courses in Dept being 'CS' that have not been enrolled by any student with GPA greater than 3.5. The correct expression is:( Cho STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Lấy Title của các môn thuộc Dept có giá trị là 'CS' mà chưa có sinh viên nào có GPA lớn hơn 3.5 đăng ký. Biểu thức đúng là: )

- ✅ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{Dept='CS'}(σ_{GPA>3.5}(STUDENT) ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{GPA>3.5}(STUDENT) ⋈ ENROLL ⋈ COURSE)` (13 lượt chọn)
- ❌ `σ_{Title}(π_{Dept='CS'}(COURSE)) − σ_{Title}(π_{Dept='CS'}(π_{GPA>3.5}(STUDENT) ⋈ ENROLL ⋈ COURSE))` (2 lượt chọn)
- ❌ `σ_{Dept='CS'}(π_{Title}(COURSE)) − π_{Title}(σ_{GPA>3.5}(STUDENT ⋈ ENROLL))` (1 lượt chọn)

**6.** `INT1313_DA_000020` · đúng 22/35 (63%)

Given STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Retrieve the SID of students with major being 'CS' who have NOT enrolled in ANY course with credits greater than or equal to 4. The correct expression is: (Cho STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Lấy SID của sinh viên có Major là 'CS' nhưng chưa đăng ký bất kỳ môn nào có Credits lớn hơn hoặc bằng 4. Biểu thức đúng là:)

- ✅ `π_{SID}(σ_{Major='CS'}(STUDENT)) − π_{SID}(π_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ π_{Credits≥4}(COURSE))`
- ❌ `π_{SID}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL) − π_{SID}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ σ_{Credits≥4}(COURSE))` (8 lượt chọn)
- ❌ `π_{SID}(σ_{Major='CS'}(STUDENT)) − π_{SID}(σ_{Major='CS'}(STUDENT) ⋈ σ_{Credits≥4}(ENROLL))` (3 lượt chọn)
- ❌ `π_{SID}(σ_{Major='CS'}(STUDENT) ⋈ COURSE) − π_{SID}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ σ_{Credits≥4}(COURSE))` (2 lượt chọn)

**7.** `INT1313_DB_000017` · đúng 29/35 (83%)

Given COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Retrieve CIDs of courses in 'CS' Dept that have at least one enrollment record in '2025_Fall' Semester. Which expression is correct? (Cho COURSE(CID, Title, Dept, Credits), ENROLL(SID, CID, Semester, Grade). Lấy CID của các môn thuộc 'CS' Dept có ít nhất một bản ghi đăng ký trong '2025_Fall' Semester. Biểu thức đúng là?)

- ✅ `π_{CID}(σ_{Dept='CS' ∧ Semester='2025_Fall'}(COURSE ⋈ ENROLL))`
- ❌ `π_{CID}(σ_{Dept='CS'}(COURSE)) ∩ π_{CID}(σ_{Semester='2025_Fall'}(ENROLL))` (5 lượt chọn)
- ❌ `π_{CID}(σ_{Semester='2025_Fall'}(COURSE ⋈ ENROLL))` (1 lượt chọn)

**8.** `INT1313_DB_000018` · đúng 32/35 (91%)

Given STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept), ENROLL(SID, CID, Semester, Grade). Retrieve Names of students majoring in 'CS' who enrolled in at least one course offered by 'CS' Dept. Which expression is correct? (Cho STUDENT(SID, Name, Major, GPA), COURSE(CID, Title, Dept), ENROLL(SID, CID, Semester, Grade). Lấy Name của sinh viên ngành 'CS' và đã đăng ký ít nhất một môn thuộc Dept có giá trị là 'CS'. Biểu thức đúng là?)

- ✅ `π_{Name}(σ_{Major='CS' ∧ Dept='CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Name}(σ_{Major='CS'}(STUDENT)) − π_{Name}(σ_{Dept='CS'}(COURSE ⋈ ENROLL ⋈ STUDENT))` (2 lượt chọn)
- ❌ `π_{Name}(σ_{Dept='CS'}(COURSE ⋈ ENROLL))` (1 lượt chọn)

**9.** `INT1313_DB_000019` · đúng 28/35 (80%)

Given COURSE(CID, Title), ENROLL(SID, CID), and assume course titles are unique. Retrieve SIDs of students who enrolled in BOTH courses titled 'Database' and 'AI'. Which expression is correct? (Cho COURSE(CID, Title), ENROLL(SID, CID), và giả sử Title là duy nhất. Lấy SID của sinh viên đã đăng ký CẢ HAI môn có Title là 'Database' và 'AI'. Biểu thức đúng là?)

- ✅ `π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) ∩ π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))`
- ❌ `π_{SID}(σ_{Title='Database' ∧ Title='AI'}(ENROLL ⋈ COURSE))` (4 lượt chọn)
- ❌ `π_{SID}(ENROLL) − (π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) ∩ π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE)))` (2 lượt chọn)
- ❌ `π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) ∪ π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))` (1 lượt chọn)

**10.** `INT1313_DB_000020` · đúng 17/36 (47%)

Given STUDENT(SID, Major), COURSE(CID, Title, Dept), ENROLL(SID, CID). Retrieve Titles of courses in Dept being 'CS' that were not enrolled by any student with Major being 'CS'. Which expression is correct? (Cho STUDENT(SID, Major), COURSE(CID, Title, Dept), ENROLL(SID, CID). Lấy Title của các môn thuộc Dept có giá trị là 'CS' mà không có sinh viên với Major là 'CS' nào đăng ký. Biểu thức đúng là?)

- ✅ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{Dept='CS'}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{Major='CS'}(STUDENT) ⋈ ENROLL ⋈ COURSE)` (18 lượt chọn)
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE ⋈ ENROLL)) − π_{Title}(σ_{Major='CS'}(STUDENT))` (1 lượt chọn)

**11.** `INT1313_DB_000030` · đúng 27/35 (77%)

Supplier has a multivalued attribute ContactPhone (PhoneType, PhoneNumber). There is a ternary relationship "Supplies" among Supplier, Part, and Warehouse with a multivalued attribute ShipmentRecord (ShipDate, Quantity, TransportMethod). The correct mapping to the relational model is: (Supplier có thuộc tính đa trị ContactPhone (PhoneType, PhoneNumber). Có quan hệ tam phân "Supplies" giữa Supplier, Part, và Warehouse với thuộc tính đa trị ShipmentRecord (ShipDate, Quantity, TransportMethod). Ánh xạ đúng sang mô hình quan hệ là:)

- ✅ SUPPLIER(SupplierID PK, Name) SUPPLIER_PHONE(SupplierID FK, PhoneType, PhoneNumber, PK(SupplierID, PhoneNumber)) PART(PartID PK, PartName) WAREHOUSE(WarehouseID PK, Location) SUPPLIES(SupplierID FK, PartID FK, WarehouseID FK, PK(SupplierID, PartID, WarehouseID)) SHIPMENT(SupplierID FK, PartID FK, WarehouseID FK, ShipDate, Quantity, TransportMethod, FK(SupplierID, PartID, WarehouseID)→SUPPLIES, PK(SupplierID, PartID, WarehouseID, ShipDate))
- ❌ SUPPLIER(SupplierID PK, Name) SUPPLIER_PHONE(SupplierID FK, PhoneType, PhoneNumber, PK(SupplierID, PhoneType)) PART(PartID PK, PartName) WAREHOUSE(WarehouseID PK, Location) SUPPLIES(SupplierID FK, PartID FK, WarehouseID FK, ShipDate, Quantity, TransportMethod, PK(SupplierID, PartID, WarehouseID, ShipDate)) (4 lượt chọn)
- ❌ SUPPLIER(SupplierID PK, Name) PHONE(PhoneType, PhoneNumber, SupplierID FK, PK(PhoneType, PhoneNumber)) PART(PartID PK, PartName) WAREHOUSE(WarehouseID PK, Location) SUPPLIES(SupplierID, PartID, WarehouseID, PK(SupplierID, PartID, WarehouseID)) SHIPMENT(ShipDate, Quantity, TransportMethod, SupplierID FK, PartID FK, WarehouseID FK, PK(ShipDate)) (4 lượt chọn)

**12.** `INT1313_DE_000003` · đúng 32/36 (89%)

Chọn phát biểu đúng về khóa ngoại (FK): Nếu bảng CHILD chứa FK trỏ đến bảng PARENT, điều nào sau đây đúng?

- ✅ FK phải tham chiếu cột (hoặc tập cột) là PK hoặc UNIQUE của PARENT.
- ❌ FK không thể NULL trong mọi trường hợp. (3 lượt chọn)
- ❌ FK luôn là PK của CHILD. (1 lượt chọn)

**13.** `INT1313_DE_000005` · đúng 27/36 (75%)

Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính Email chứa các giá trị không trùng lặp. Phát biểu nào sau đây đúng?

- ✅ Email có thể là khóa ứng viên và cần ràng buộc UNIQUE.
- ❌ Email có thể UNIQUE nhưng không thể làm PK. (6 lượt chọn)
- ❌ UNIQUE và PRIMARY KEY giống hệt nhau. (2 lượt chọn)
- ❌ Email UNIQUE thì không cần SID nữa. (1 lượt chọn)

**14.** `INT1313_DE_000016` · đúng 32/36 (89%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Giả sử cột Grade có thể NULL (chưa có điểm), lấy CID của các môn có ít nhất một đăng ký nhưng không có bản ghi nào Grade='F'.

- ✅ `π_{CID}(ENROLL) − π_{CID}(σ_{Grade='F'}(ENROLL))`
- ❌ `π_{CID}(ENROLL) ∩ π_{CID}(σ_{Grade<>'F'}(ENROLL))` (2 lượt chọn)
- ❌ `π_{CID}(σ_{Grade<>'F'}(ENROLL)) − π_{CID}(σ_{Grade='F'}(ENROLL))` (1 lượt chọn)
- ❌ `π_{CID}(σ_{Grade='F'}(ENROLL)) − π_{CID}(ENROLL)` (1 lượt chọn)

**15.** `INT1313_DE_000017` · đúng 29/36 (81%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên đã đăng ký cả hai môn có CID='C001' và CID='C002'.

- ✅ `π_{SID}(σ_{CID='C001'}(ENROLL)) ∩ π_{SID}(σ_{CID='C002'}(ENROLL))`
- ❌ `π_{SID}(σ_{CID='C001' ∧ CID='C002'}(ENROLL))` (3 lượt chọn)
- ❌ `π_{CID}(σ_{SID='C001'}(ENROLL)) ∩ π_{CID}(σ_{SID='C002'}(ENROLL))` (2 lượt chọn)
- ❌ `π_{SID}(σ_{CID='C001'}(ENROLL)) ∪ π_{SID}(σ_{CID='C002'}(ENROLL))` (2 lượt chọn)

**16.** `INT1313_DE_000018` · đúng 32/36 (89%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Giả sử Name có thể trùng nhau (không phải khóa). Lấy Name của sinh viên Major<>'CS' nhưng đã đăng ký ít nhất một môn Dept='CS'.

- ✅ `π_{Name}(σ_{Major<>'CS' ∧ Dept='CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Name}(σ_{Major='CS' ∧ Dept='CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))` (3 lượt chọn)
- ❌ `π_{Name}(σ_{Major<>'CS'}(STUDENT)) − π_{Name}(σ_{Dept='CS'}(COURSE ⋈ ENROLL))` (1 lượt chọn)

**17.** `INT1313_DE_000019` · đúng 32/35 (91%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênCOURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.TEACH(IID, CID, Semester): Chứa thông tin giảng viện dạy môn nào, IID tham chiếu tới IID của INSTRUCTOR, CID tham chiếu tới CID của COURSE.ADVISE(SID, IID): Chứa thông tin cố vấn học tập, SID tham chiếu tới SID của STUDENTS, IID tham chiếu tới IID của INSTRUCTOR. Lấy IName của giảng viên dạy ít nhất một môn Dept='CS' trong '2025_Fall' và cố vấn ít nhất một sinh viên Major='CS'.

- ✅ `π_{IName}(INSTRUCTOR ⋈ ( π_{IID}(σ_{Dept='CS' ∧ Semester='2025\_Fall'}(TEACH ⋈ COURSE)) ∩ π_{IID}(ADVISE ⋈ σ_{Major='CS'}(STUDENT)) ))`
- ❌ `π_{IName}(σ_{Dept='CS' ∧ Semester='2025\_Fall' ∧ Major='CS'}(INSTRUCTOR ⋈ TEACH ⋈ COURSE ⋈ ADVISE ⋈ STUDENT))` (2 lượt chọn)
- ❌ `π_{IName}(INSTRUCTOR ⋈ ( π_{IID}(σ_{Dept='CS'}(TEACH ⋈ COURSE)) ∪ π_{IID}(ADVISE ⋈ σ_{Major='CS'}(STUDENT)) ))` (1 lượt chọn)

**18.** `INT1313_DE_000020` · đúng 33/36 (92%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên đã đăng ký ít nhất 2 môn khác nhau trong Semester='2025_Fall'.

- ✅ `π_{E1.SID}( ρ_{E1}(σ_{Semester='2025\_Fall'}(ENROLL)) ⋈_{E1.SID=E2.SID ∧ E1.CID≠E2.CID} ρ_{E2}(σ_{Semester='2025\_Fall'}(ENROLL)) )`
- ❌ `π_{SID}( ρ_{E1}(σ_{Semester='2025\_Fall'}(ENROLL)) ⋈_{E1.CID=E2.CID} ρ_{E2}(σ_{Semester='2025\_Fall'}(ENROLL)) )` (3 lượt chọn)

**19.** `INT1313_DH_000005` · đúng 34/36 (94%)

Nếu mọi EMP bắt buộc thuộc một DEPT, thiết kế quan hệ đúng cần gì?

- ✅ DEPTID trong EMP phải NOT NULL và là FK.
- ❌ DEPTID trong DEPT phải NOT NULL. (2 lượt chọn)

**20.** `INT1313_DH_000016`, `INT1313_DY_000016` · lặp 2 lần trong đề · đúng 65/70 (93%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn không thuộc Dept='CS' nhưng có ít nhất một đăng ký trong Semester='2025_Spring'.

- ✅ `π_{CID}(σ_{Dept<>'CS' ∧ Semester='2025\_Spring'}(COURSE ⋈ ENROLL))`
- ❌ `π_{CID}(σ_{Dept='CS' ∧ Semester='2025\_Spring'}(COURSE ⋈ ENROLL))` (3 lượt chọn)
- ❌ `π_{CID}(σ_{Dept<>'CS'}(COURSE)) ∪ π_{CID}(σ_{Semester='2025\_Spring'}(ENROLL))` (2 lượt chọn)

**21.** `INT1313_DH_000017` · đúng 26/36 (72%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.CLUB(ClubID, ClubName): Chứa thông tin câu lạc bộ (Giả sử ClubName là duy nhất).MEMBER(SID, ClubID): Chứa thông tin thành viên của các câu lạc bộ. SID tham chiếu tới SID của STUDENT, ClubID tham chiếu thới ClubID của CLUB. Lấy Name của sinh viên là thành viên CẢ HAI CLB 'AI' và 'Robotics'.

- ✅ `π_{Name}(STUDENT ⋈ (π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB)) ∩ π_{SID}(MEMBER ⋈ σ_{ClubName='Robotics'}(CLUB))))`
- ❌ `π_{Name}(σ_{ClubName='AI' ∧ ClubName='Robotics'}(STUDENT ⋈ MEMBER ⋈ CLUB))` (8 lượt chọn)
- ❌ `π_{Name}(STUDENT ⋈ (π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB)) ∪ π_{SID}(MEMBER ⋈ σ_{ClubName='Robotics'}(CLUB))))` (2 lượt chọn)

**22.** `INT1313_DH_000018` · đúng 35/36 (97%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênTEACH(IID, CID, Semester): Chứa thông tin giảng viện dạy môn nào, IID tham chiếu tới IID của INSTRUCTOR, CID tham chiếu tới CID của COURSE.. Lấy IName của giảng viên đã dạy ít nhất một môn có Credits ≥ 4.

- ✅ `π_{IName}(σ_{Credits≥4}(INSTRUCTOR ⋈ TEACH ⋈ COURSE))`
- ❌ `π_{IName}(INSTRUCTOR) − π_{IName}(σ_{Credits≥4}(TEACH ⋈ COURSE))` (1 lượt chọn)

**23.** `INT1313_DH_000019` · đúng 28/36 (78%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.PREREQ(CID, PreCID); Chứa thông tin môn tiên quyết. CID khác PreCID, đều tham chiếu tới CID của COURSE.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn có ít nhất một đăng ký và không phải là môn tiên quyết của bất kỳ môn nào (tức không xuất hiện ở PreCID).

- ✅ `π_{CID}(ENROLL) − ρ_{CID}(π_{PreCID}(PREREQ))`
- ❌ `π_{CID}(ENROLL) − π_{PreCID}(PREREQ)` (8 lượt chọn)

**24.** `INT1313_DH_000020` · đúng 32/36 (89%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.PREREQ(CID, PreCID); Chứa thông tin môn tiên quyết. CID khác PreCID, đều tham chiếu tới CID của COURSE. Lấy Title của các môn Dept='CS' và có ít nhất một môn tiên quyết.

- ✅ `π_{Title}(σ_{Dept='CS'}(COURSE ⋈ PREREQ))`
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE)) ∩ π_{Title}(PREREQ)` (2 lượt chọn)
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{Dept='CS'}(COURSE ⋈ PREREQ))` (1 lượt chọn)
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE ⋈ σ_{PreCID \ IS \ NULL}(PREREQ)))` (1 lượt chọn)

**25.** `INT1313_DM_000005` · đúng 31/34 (91%)

PERSON có thể vừa STUDENT vừa là EMPLOYEE, đồng thời có thể tách biệt. STUDENT và EMPLOYEE có một số thuộc tính khác nhau. Thiết kế nào hỗ trợ chồng lấp tốt?

- ✅ Tạo bảng PERSON, bảng STUDENT, và bảng EMPLOYEE, mỗi bảng con dùng PK/FK tham chiếu về PERSON.
- ❌ Tạo một bảng PERSON(PID, Name, IsStudent BOOLEAN, IsEmployee BOOLEAN) không lưu thuộc tính riêng như Major hay Salary. (2 lượt chọn)
- ❌ Chỉ tạo 2 bảng STUDENT và EMPLOYEE với các thuộc tính khác nhau, không cần PERSON. (1 lượt chọn)

**26.** `INT1313_DM_000016` · đúng 34/36 (94%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy (SID, Name) của sinh viên đăng ký môn có Credits ≥ 4 trong học kỳ '2025_Fall'. Biểu thức đúng là:

- ✅ `π_{SID,Name}(σ_{Credits≥4 ∧ Semester='2025\_Fall'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{SID,Name}(σ_{Credits≥4}(STUDENT) ⋈ σ_{Semester='2025\_Fall'}(ENROLL))` (2 lượt chọn)

**27.** `INT1313_DM_000017` · đúng 34/36 (94%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênADVISE(SID, IID): Chứa thông tin cố vấn học tập, SID tham chiếu tới SID của STUDENTS, IID tham chiếu tới IID của INSTRUCTOR. Lấy SID của sinh viên được cố vấn bởi giảng viên thuộc Dept='CS'.

- ✅ `π_{SID}(ADVISE ⋈ σ_{Dept='CS'}(INSTRUCTOR))`
- ❌ `π_{IID}(ADVISE ⋈ σ_{Dept='CS'}(INSTRUCTOR))` (2 lượt chọn)

**28.** `INT1313_DM_000018` · đúng 32/36 (89%)

INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênTEACH(IID, CID, Semester,Room): Chứa thông tin giảng viện dạy, môn, kỳ và phòng nào, IID tham chiếu tới IID của INSTRUCTOR, CID tham chiếu tới CID của COURSE, Room tham chiếu tới Room của ROOM.ROOM(Room, Building, Capacity): Chứa thông tn phòngCOURSE(CID, Title, Dept, Credits): Chứa thông tin môn học. Lấy Title của các môn được dạy tại Building='A' trong Semester='2025_Fall'.

- ✅ `π_{Title}(σ_{Building='A' ∧ Semester='2025\_Fall'}(TEACH ⋈ ROOM ⋈ COURSE))`
- ❌ `π_{Title}(σ_{Building='A'}(ROOM) ⋈ σ_{Semester='2025\_Fall'}(COURSE) ⋈ TEACH)` (3 lượt chọn)
- ❌ `π_{Title}(σ_{Semester='2025\_Fall'}(TEACH ⋈ COURSE)) − π_{Title}(σ_{Building='A'}(ROOM))` (1 lượt chọn)

**29.** `INT1313_DM_000019` · đúng 33/36 (92%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn thuộc Dept='CS' hoặc Dept='SE' mà không có đăng ký trong '2025_Fall'.

- ✅ `π_{CID}(σ_{Dept='CS' ∨ Dept='SE'}(COURSE)) − π_{CID}(σ_{Semester='2025\_Fall' ∧ (Dept='CS' ∨ Dept='SE')}(COURSE ⋈ ENROLL))`
- ❌ `π_{CID}(σ_{Dept='CS' ∨ Dept='SE'}(COURSE ⋈ ENROLL)) − π_{CID}(σ_{Semester='2025\_Fall'}(ENROLL))` (3 lượt chọn)

**30.** `INT1313_DM_000020` · đúng 34/36 (94%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. (Giả sử Title duy nhất) Lấy (SID, Name) của sinh viên GPA ≥ 3.0 và đã đăng ký môn Title='Database'.

- ✅ `π_{SID,Name}(σ_{GPA≥3.0 ∧ Title='Database'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `σ_{GPA≥3.0 ∧ Title='Database'}(π_{SID,Name}(STUDENT ⋈ ENROLL ⋈ COURSE))` (1 lượt chọn)
- ❌ `π_{SID,Name}(σ_{GPA≥3.0}(STUDENT) ⋈ σ_{Title='Database'}(COURSE))` (1 lượt chọn)

**31.** `INT1313_DN_000016` · đúng 29/36 (81%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên có đăng ký cả hai học kỳ '2025_Spring' và '2025_Fall'.

- ✅ `π_{SID}(σ_{Semester='2025\_Spring'}(ENROLL)) ∩ π_{SID}(σ_{Semester='2025\_Fall'}(ENROLL))`
- ❌ `π_{SID}(σ_{Semester='2025\_Spring' ∧ Semester='2025\_Fall'}(ENROLL))` (6 lượt chọn)
- ❌ `π_{SID}(σ_{Semester='2025\_Spring'}(ENROLL)) ∪ π_{SID}(σ_{Semester='2025\_Fall'}(ENROLL))` (1 lượt chọn)

**32.** `INT1313_DN_000017` · đúng 32/36 (89%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn có sinh viên Major='CS' đăng ký trong Semester='2025_Spring'.

- ✅ `π_{CID}(σ_{Major='CS' ∧ Semester='2025\_Spring'}(STUDENT ⋈ ENROLL))`
- ❌ `π_{CID}(σ_{Major='CS'}(STUDENT)) ∩ π_{CID}(σ_{Semester='2025\_Spring'}(ENROLL))` (3 lượt chọn)
- ❌ `π_{CID}(σ_{Semester='2025\_Spring'}(STUDENT)) ⋈ ENROLL` (1 lượt chọn)

**33.** `INT1313_DN_000018` · đúng 36/36 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênADVISE(SID, IID): Chứa thông tin cố vấn học tập, SID tham chiếu tới SID của STUDENTS, IID tham chiếu tới IID của INSTRUCTOR. Lấy IName của giảng viên cố vấn ít nhất một sinh viên có GPA < 2.0.

- ✅ `π_{IName}(σ_{GPA<2.0}(INSTRUCTOR ⋈ ADVISE ⋈ STUDENT))`

**34.** `INT1313_DN_000019` · đúng 32/35 (91%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. (Giả sử Title duy nhất) Lấy SID của sinh viên đăng ký CHỈ MỘT TRONG HAI môn 'Database' hoặc 'AI' (đúng 1 trong 2). Với `S_{DB} = π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) \\ S_{AI} = π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))`. Biểu thức đúng là:

- ✅ `(S_{DB} ∪ S_{AI}) − (S_{DB} ∩ S_{AI})`
- ❌ `(S_{DB} ∪ S_{AI}) ∩ (S_{DB} ∩ S_{AI})` (3 lượt chọn)

**35.** `INT1313_DN_000020` · đúng 33/36 (92%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.CLUB(ClubID, ClubName): Chứa thông tin câu lạc bộ, (giả sử ClubName là duy nhất).MEMBER(SID, ClubID): Chứa thông tin thành viên của các câu lạc bộ. SID tham chiếu tới SID của STUDENT, ClubID tham chiếu thới ClubID của CLUB. Lấy Name của sinh viên có GPA ≥ 3.5 và là thành viên CLB 'AI'.

- ✅ `π_{Name}(σ_{GPA≥3.5}(STUDENT) ⋈ MEMBER ⋈ σ_{ClubName='AI'}(CLUB))`
- ❌ `π_{Name}(σ_{GPA≥3.5 ∧ ClubName='AI'}(STUDENT))` (2 lượt chọn)
- ❌ `π_{Name}(σ_{ClubName='AI'}(MEMBER ⋈ CLUB)) − π_{Name}(σ_{GPA≥3.5}(STUDENT))` (1 lượt chọn)

**36.** `INT1313_DO_000004` · đúng 35/36 (97%)

Nếu chọn đặt khóa ngoại FK trong bảng A trỏ sang B, cần gì để đảm bảo đúng quan hệ 1–1?

- ✅ FK phải UNIQUE (và thêm NOT NULL nếu A tham gia toàn phần).
- ❌ Chỉ cần INDEX trên FK (và thêm NOT NULL nếu A tham gia toàn phần). (1 lượt chọn)

**37.** `INT1313_DO_000016` · đúng 28/36 (78%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Title của các môn thuộc Dept='CS' mà không có bất kỳ đăng ký nào.

- ✅ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(σ_{Dept='CS'}(COURSE ⋈ ENROLL))`
- ❌ `π_{Title}(σ_{Dept='CS'}(COURSE)) − π_{Title}(COURSE ⋈ ENROLL)` (6 lượt chọn)
- ❌ `π_{Title}(COURSE) − π_{Title}(σ_{Dept='CS'}(COURSE ⋈ ENROLL))` (2 lượt chọn)

**38.** `INT1313_DO_000017` · đúng 34/36 (94%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Giả sử Title là duy nhất, lấy Name của sinh viên đã đăng ký môn 'Database' nhưng KHÔNG đăng ký môn 'AI'.

- ✅ `π_{Name}(STUDENT ⋈ (π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) − π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))))`
- ❌ `π_{Name}(STUDENT ⋈ (π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) ∪ π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))))` (1 lượt chọn)
- ❌ `π_{Name}(STUDENT ⋈ (π_{SID}(ENROLL ⋈ σ_{Title='Database'}(COURSE)) ∩ π_{SID}(ENROLL ⋈ σ_{Title='AI'}(COURSE))))` (1 lượt chọn)

**39.** `INT1313_DO_000018` · đúng 34/35 (97%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênTEACH(IID, CID, Semester): Chứa thông tin giảng viện dạy môn nào, IID tham chiếu tới IID của INSTRUCTOR, CID tham chiếu tới CID của COURSE. Lấy IID của giảng viên KHÔNG dạy trong học kỳ '2025_Spring'.

- ✅ `π_{IID}(INSTRUCTOR) − π_{IID}(σ_{Semester='2025_Spring'}(TEACH))`
- ❌ `π_{IName}(INSTRUCTOR) − π_{IName}(σ_{Semester='2025_Spring'}(TEACH))` (1 lượt chọn)

**40.** `INT1313_DO_000019` · đúng 31/36 (86%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên chỉ đăng ký các môn Dept='CS' (không đăng ký môn ngoài CS).

- ✅ `π_{SID}(ENROLL) − π_{SID}(ENROLL ⋈ σ_{Dept<>'CS'}(COURSE))`
- ❌ `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE))` (3 lượt chọn)
- ❌ `π_{SID}(ENROLL ⋈ σ_{Dept<>'CS'}(COURSE)) − π_{SID}(ENROLL)` (1 lượt chọn)
- ❌ `π_{SID}(ENROLL) ∩ π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE))` (1 lượt chọn)

**41.** `INT1313_DO_000020` · đúng 28/36 (78%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.CLUB(ClubID, ClubName): Chứa thông tin câu lạc bộ, (giả sử ClubName là duy nhất).MEMBER(SID, ClubID): Chứa thông tin thành viên của các câu lạc bộ. SID tham chiếu tới SID của STUDENT, ClubID tham chiếu thới ClubID của CLUBENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn được đăng ký bởi sinh viên là thành viên CLB 'AI'.

- ✅ `π_{CID}(ENROLL ⋈ (π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB))))`
- ❌ `π_{CID}(σ_{ClubName='AI'}(ENROLL ⋈ MEMBER))` (4 lượt chọn)
- ❌ `π_{CID}(ENROLL) ∩ π_{SID}(MEMBER ⋈ σ_{ClubName='AI'}(CLUB))` (2 lượt chọn)
- ❌ `π_{CID}(σ_{ClubName='AI'}(CLUB))` (2 lượt chọn)

**42.** `INT1313_DS_000016` · đúng 36/36 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên có đăng ký '2025_Spring' nhưng KHÔNG đăng ký '2025_Fall'.

- ✅ `π_{SID}(σ_{Semester='2025\_Spring'}(ENROLL)) − π_{SID}(σ_{Semester='2025\_Fall'}(ENROLL))`

**43.** `INT1313_DS_000017` · đúng 26/36 (72%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Name của sinh viên (đăng ký ít nhất một môn Dept='CS') HOẶC (GPA ≥ 3.8) (kể cả sinh viên không có bất kỳ bản ghi đăng ký nào trong ENROLL).

- ✅ `π_{Name}(STUDENT ⋈ (π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∪ π_{SID}(σ_{GPA≥3.8}(STUDENT))))`
- ❌ `π_{Name}(STUDENT ⋈ (π_{CID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∪ π_{SID}(σ_{GPA≥3.8}(STUDENT))))` (5 lượt chọn)
- ❌ `π_{Name}(π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∪ σ_{GPA≥3.8}(STUDENT))` (3 lượt chọn)
- ❌ `π_{Name}(σ_{Dept='CS' ∨ GPA≥3.8}(STUDENT ⋈ ENROLL ⋈ COURSE))` (2 lượt chọn)

**44.** `INT1313_DS_000018` · đúng 34/35 (97%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn Dept='CS' có đăng ký trong '2025_Fall' nhưng không có đăng ký trong '2025_Spring'.

- ✅ `π_{CID}(σ_{Dept='CS' ∧ Semester='2025\_Fall'}(COURSE ⋈ ENROLL)) − π_{CID}(σ_{Dept='CS' ∧ Semester='2025\_Spring'}(COURSE ⋈ ENROLL))`
- ❌ `π_{CID}(σ_{Dept='CS'}(COURSE)) − π_{CID}(σ_{Semester='2025\_Spring'}(ENROLL))` (1 lượt chọn)

**45.** `INT1313_DS_000019` · đúng 27/35 (77%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.CLUB(ClubID, ClubName): Chứa thông tin câu lạc bộ, (giả sử ClubName là duy nhất).MEMBER(SID, ClubID): Chứa thông tin thành viên của các câu lạc bộ. SID tham chiếu tới SID của STUDENT, ClubID tham chiếu thới ClubID của CLUBENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Name của sinh viên vừa là thành viên CLB nào đó vừa có đăng ký học kỳ '2025_Fall'.

- ✅ `π_{Name}(STUDENT ⋈ (π_{SID}(MEMBER) ∩ π_{SID}(σ_{Semester='2025\_Fall'}(ENROLL))))`
- ❌ `π_{Name}(STUDENT ⋈ (π_{ClubID}(MEMBER) ∩ π_{SID}(σ_{Semester='2025\_Fall'}(ENROLL))))` (6 lượt chọn)
- ❌ `π_{Name}(STUDENT) − π_{Name}(STUDENT ⋈ π_{SID}(MEMBER))` (1 lượt chọn)
- ❌ `π_{Name}(σ_{Semester='2025\_Fall'}(STUDENT ⋈ MEMBER))` (1 lượt chọn)

**46.** `INT1313_DS_000020` · đúng 33/35 (94%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.INSTRUCTOR(IID, IName, Dept): Chứa thông tin giảng viênCOURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ADVISE(SID, IID): Chứa thông tin cố vấn học tập, SID tham chiếu tới SID của STUDENTS, IID tham chiếu tới IID của INSTRUCTOR.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Title của các môn được đăng ký bởi sinh viên được cố vấn bởi giảng viên có IID='I01'.

- ✅ `π_{Title}((σ_{IID='I01'}(ADVISE)) ⋈ ENROLL ⋈ COURSE)`
- ❌ `π_{Title}(COURSE) − π_{Title}((σ_{IID='I01'}(ADVISE)) ⋈ ENROLL ⋈ COURSE)` (2 lượt chọn)

**47.** `INT1313_DT_000004` · đúng 35/35 (100%)

Bảng ENROLL có PK(SID,CID). Phát biểu đúng?

- ✅ (SID,CID) là khóa chính; SID hoặc CID riêng lẻ không định danh duy nhất bản ghi.

**48.** `INT1313_DT_000016` · đúng 36/36 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Name của sinh viên Major='IS' nhưng KHÔNG đăng ký bất kỳ môn nào thuộc Dept='IS'.

- ✅ `π_{Name}(σ_{Major='IS'}(STUDENT)) − π_{Name}(σ_{Major='IS' ∧ Dept='IS'}(STUDENT ⋈ ENROLL ⋈ COURSE))`

**49.** `INT1313_DT_000017` · đúng 25/36 (69%)

COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học. (Giả sử Title là duy nhất).PREREQ(CID, PreCID); Chứa thông tin môn tiên quyết. CID khác PreCID, đều tham chiếu tới CID của COURSE. Lấy Title của các môn là tiên quyết của môn có Title='Database'.

- ✅ `π_{C2.Title}( ρ_{C1}(σ_{Title='Database'}(COURSE)) ⋈_{C1.CID=PREREQ.CID} PREREQ ⋈_{PREREQ.PreCID=C2.CID} ρ_{C2}(COURSE) )`
- ❌ `π_{Title}(σ_{Title='Database'}(COURSE) ⋈_{CID=PreCID} PREREQ ⋈ COURSE)` (8 lượt chọn)
- ❌ `π_{Title}(σ_{Title='Database'}(COURSE) ⋈ PREREQ)` (3 lượt chọn)

**50.** `INT1313_DT_000018` · đúng 28/36 (78%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên đã đăng ký ít nhất một môn Dept='CS' và ít nhất một môn Dept='IS'.

- ✅ `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∩ π_{SID}(ENROLL ⋈ σ_{Dept='IS'}(COURSE))`
- ❌ `π_{SID}(σ_{Dept='CS' ∧ Dept='IS'}(ENROLL ⋈ COURSE))` (4 lượt chọn)
- ❌ `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) ∪ π_{SID}(ENROLL ⋈ σ_{Dept='IS'}(COURSE))` (4 lượt chọn)

**51.** `INT1313_DT_000019` · đúng 35/36 (97%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy SID của sinh viên đã đăng ký môn Dept='CS' nhưng KHÔNG đăng ký môn Dept='IS'.

- ✅ `π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE)) − π_{SID}(ENROLL ⋈ σ_{Dept='IS'}(COURSE))`
- ❌ `π_{SID}(ENROLL ⋈ σ_{Dept='IS'}(COURSE)) − π_{SID}(ENROLL ⋈ σ_{Dept='CS'}(COURSE))` (1 lượt chọn)

**52.** `INT1313_DT_000020` · đúng 28/36 (78%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Title của các môn Dept<>'CS' nhưng có ít nhất một sinh viên Major='CS' đăng ký.

- ✅ `π_{Title}(σ_{Major='CS' ∧ Dept<>'CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Title}(σ_{Dept='CS' ∧ Major='CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))` (6 lượt chọn)
- ❌ `π_{Title}(σ_{Dept<>'CS'}(COURSE)) − π_{Title}(σ_{Major='CS'}(STUDENT ⋈ ENROLL ⋈ COURSE))` (2 lượt chọn)

**53.** `INT1313_DY_000003` · đúng 28/36 (78%)

Mapping quan hệ ISA (có giao thoa): PERSON có STUDENT và EMPLOYEE. Thiết kế nào sau đây hỗ trợ giao thoa tốt?

- ✅ Bảng PERSON + bảng STUDENT + bảng EMPLOYEE, mỗi bảng con dùng PK/FK về PERSON.
- ❌ Một bảng PERSON(PID, Name, IsStudent BOOLEAN, IsEmployee BOOLEAN) không lưu thuộc tính riêng như Major hay Salary. (8 lượt chọn)

**54.** `INT1313_DY_000004` · đúng 12/36 (33%)

Ràng buộc toàn phần: Nếu mọi EMPLOYEE bắt buộc thuộc một DEPARTMENT (total participation phía EMPLOYEE), thiết kế lược đồ quan hệ đúng cần những ràng buộc gì?

- ✅ Thuộc tính DEPTID trong DEPARTMENT phải NOT NULL.
- ❌ Thuộc tính EMPID trong DEPARTMENT phải NOT NULL và là FK. (15 lượt chọn)
- ❌ Cần bảng phụ EMP_DEPT để kết nối EMPLOYEE và DEPARTMENT. (5 lượt chọn)
- ❌ Cần bảng EMP_DEPT để kết nối EMPLOYEE và DEPARTMENT. (4 lượt chọn)

**55.** `INT1313_DY_000017` · đúng 36/36 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy CID của các môn Dept='CS' mà có ít nhất một sinh viên GPA < 2.0 đăng ký.

- ✅ `π_{CID}(σ_{Dept='CS' ∧ GPA<2.0}(STUDENT ⋈ ENROLL ⋈ COURSE))`

**56.** `INT1313_DY_000018` · đúng 35/35 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Giả sử Name là duy nhất trong STUDENT, Llấy Name của sinh viên KHÔNG đăng ký trong Semester='2025_Spring'.

- ✅ `π_{Name}(STUDENT) − π_{Name}(STUDENT ⋈ σ_{Semester='2025\_Spring'}(ENROLL))`

**57.** `INT1313_DY_000019` · đúng 36/36 (100%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Title của các môn có ít nhất một bản ghi đăng ký với Grade='A' hoặc Grade='B'.

- ✅ `π_{Title}(σ_{Grade='A' ∨ Grade='B'}(COURSE ⋈ ENROLL))`

**58.** `INT1313_DY_000020` · đúng 32/36 (89%)

STUDENT(SID, Name, Major, GPA): Chứa thông tin sinh viên.COURSE(CID, Title, Dept, Credits): Chứa thông tin môn học.ENROLL(SID, CID, Semester, Grade): Chứa thông tin đăng ký môn học của sinh viên. SID tham chiếu SID của STUDENT, CID tham chiếu tới CID của COURSE. Lấy Title của các môn được sinh viên Major='CS' đăng ký trong '2025_Fall'.

- ✅ `π_{Title}(σ_{Major='CS' ∧ Semester='2025\_Fall'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Title}(σ_{Dept='CS' ∧ Semester='2025\_Fall'}(STUDENT ⋈ ENROLL ⋈ COURSE))` (3 lượt chọn)
- ❌ `π_{Title}(σ_{Major='CS'}(STUDENT)) ∩ π_{Title}(σ_{Semester='2025\_Fall'}(COURSE ⋈ ENROLL))` (1 lượt chọn)

**59.** `INT1313_ERD_669504` · đúng 33/36 (92%)

Ta có thực thể Order và Customer, mỗi đơn hàng thuộc về đúng 1 khách hàng, một khách hàng có nhiều đơn. Kiểu quan hệ và cách triển khai nào sau đây là đúng?

- ✅ Quan hệ 1–N từ Customer sang Order; thêm CustomerID (FK) vào Order
- ❌ Quan hệ 1–N từ Order sang Customer; thêm OrderID (FK) vào Customer (2 lượt chọn)
- ❌ Quan hệ N–N; tạo bảng trung gian CUSTOMER_ORDER(CustomerID, OrderID) (1 lượt chọn)

**60.** `INT1313_RELALG_195103` · đúng 33/36 (92%)

Cho quan hệ STUDENT(SID, Name, Major, GPA) lưu trữ thông tin của sinh viên, COURSE(CID, Title, Dept) lưu trữ thông tin môn học, ENROLL(SID, CID, Semester, Grade) lưu trữ thông tin đăng ký học. Lấy danh sách Title các môn mà chưa có sinh viên nào đăng ký. Biểu thức đúng là:

- ✅ `π_{Title}(COURSE) − π_{Title}(COURSE ⋈ ENROLL)`
- ❌ `π_{Title}(COURSE) − π_{Title}(ENROLL)` (3 lượt chọn)

**61.** `INT1313_RELALG_282949` · đúng 34/36 (94%)

Cho quan hệ STUDENT(SID, Name, Major, GPA) lưu trữ thông tin của sinh viên, COURSE(CID, Title, Dept) lưu trữ thông tin môn học, ENROLL(SID, CID, Semester, Grade) lưu trữ thông tin đăng ký học. Lấy tên sinh viên đăng ký học môn có Title là 'Database'. Biểu thức đúng là:

- ✅ `π_{Name}(σ_{Title='Database'}(STUDENT ⋈ ENROLL ⋈ COURSE))`
- ❌ `π_{Name}(σ_{Title='Database'}(STUDENT))` (2 lượt chọn)

**62.** `INT1313_RELALG_317433` · đúng 34/36 (94%)

Cho quan hệ STUDENT(SID, Name, Major, GPA) lưu trữ thông tin của sinh viên. Lấy (SID, Name) của sinh viên có Major = 'CS'. Biểu thức đúng là:

- ✅ `π_{SID,Name}(σ_{Major='CS'}(STUDENT))`
- ❌ `σ_{Major='CS'}(π_{SID,Name}(STUDENT))` (2 lượt chọn)

**63.** `INT1313_RELALG_560387` · đúng 36/36 (100%)

Cho quan hệ STUDENT(SID, Name, Major, GPA) lưu trữ thông tin của sinh viên, COURSE(CID, Title, Dept) lưu trữ thông tin môn học, ENROLL(SID, CID, Semester, Grade) lưu trữ thông tin đăng ký học. Lấy cặp (SID, CID) của sinh viên có GPA > 3.0. Biểu thức đúng là:

- ✅ `π_{SID,CID}(σ_{GPA>3.0}(STUDENT ⋈ ENROLL))`

**64.** `INT1313_RELALG_666876` · đúng 31/36 (86%)

Cho quan hệ STUDENT(SID, Name, Major, GPA) lưu trữ thông tin của sinh viên, COURSE(CID, Title, Dept) lưu trữ thông tin môn học, ENROLL(SID, CID, Semester, Grade) lưu trữ thông tin đăng ký học. Lấy SID của các sinh viên đã đăng ký ít nhất một học phần thuộc khoa Dept = 'CS'. Biểu thức đại số quan hệ nào sau đây là đúng?

- ✅ `π_{SID}(σ_{Dept=′CS′}(ENROLL⋈COURSE))`
- ❌ `π_{SID}​(σ_{Dept='CS'}​(STUDENT⋈ENROLL))` (5 lượt chọn)

**65.** `INT1313_S3_050992` · đúng 28/36 (78%)

Cho R(A,B), S(B,C), phép chiếu π_{A,C}(R ⋈ S) tương đương với đáp án nào dưới đây

- ✅ π_{A,C}(R ⋈ S) = π_{A,C}((π_{A,B}R) ⋈ (π_{B,C}S))
- ❌ π_{A,C}(R ⋈ S) = (π_A R) × (π_C S) (4 lượt chọn)
- ❌ π_{A,C}(R × S) = (π_{A,B}R) ⋈ (π_{B,C}S) (2 lượt chọn)
- ❌ π_{A,C}(R ⋈ S) = (π_A R) ⋈ (π_C S) (2 lượt chọn)

**66.** `INT1313_S3_293021` · đúng 34/36 (94%)

RA làm việc theo ngữ nghĩa tập hợp (Set semantic). Phép SQL tương ứng với hợp trong RA là:

- ✅ UNION
- ❌ UNION ALL (2 lượt chọn)

**67.** `INT1313_S3_456047` · đúng 34/36 (94%)

Tính phân phối đúng của phép chọn trên quan hệ được tạo bởi hợp:

- ✅ σ_θ(R ∪ S) = σ_θ(R) ∪ σ_θ(S)
- ❌ σ_θ(R ∪ S) = σ_θ(R) × σ_θ(S) (2 lượt chọn)

**68.** `INT1313_S3_545420` · đúng 31/36 (86%)

Với R(A,B) và S(B), biểu thức trả về các bộ của R không có B khớp trong S :

- ✅ R − π_{A,B}(R ⋈ S)
- ❌ σ_{B ∉ S}(R) (4 lượt chọn)
- ❌ π_A(R) − π_A(S) (1 lượt chọn)

**69.** `INT1313_S3_767966` · đúng 33/36 (92%)

Đẳng thức ngữ nghĩa nào dưới đây luôn đúng trong đại số quan hệ?

- ✅ σ_θ(σ_θ(R)) = σ_θ(R)
- ❌ σ_θ(R) = R với mọi θ (2 lượt chọn)
- ❌ π_X(π_Y(R)) = π_Y(R) với mọi X,Y (1 lượt chọn)

**70.** `INT1313_S3_883051` · đúng 35/36 (97%)

Mục đích chính của phép đổi tên ρ trong join tự nhiên là:

- ✅ Tránh đụng tên thuộc tính trước khi join
- ❌ Loại bỏ bộ trùng (1 lượt chọn)

**71.** `INT1313_S3_908812` · đúng 33/36 (92%)

Tính chất kết hợp của natural join đúng là:

- ✅ (R ⋈ S) ⋈ T = R ⋈ (S ⋈ T)
- ❌ (R ⋈ S) × T = R ⋈ (S × T) (3 lượt chọn)

**72.** `INT1313_S3_928092` · đúng 30/36 (83%)

Định nghĩa đúng của theta-join: R ⋈_θ S = ?

- ✅ σ_θ(R × S)
- ❌ π_θ(R × S) (4 lượt chọn)
- ❌ σ_θ(R) ∪ σ_θ(S) (1 lượt chọn)
- ❌ σ_θ(R) × S (1 lượt chọn)

**73.** `INT1313_S3_972455` · đúng 34/36 (94%)

Với quan hệ E, mệnh đề tương đương nào đúng? σ_{age>30}(σ_{dept='IT'}(E)) = ?

- ✅ σ_{age>30 ∧ dept='IT'}(E)
- ❌ σ_{age>30}(E) × σ_{dept='IT'}(E) (1 lượt chọn)
- ❌ σ_{age>30}(E) ∪ σ_{dept='IT'}(E) (1 lượt chọn)
