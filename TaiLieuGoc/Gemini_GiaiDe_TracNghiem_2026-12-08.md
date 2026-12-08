# **Giải đề Cơ sở dữ liệu**

[https\://gemini.google.com/app/a287a0a0194d6a85](https://gemini.google.com/app/a287a0a0194d6a85)

*User prompt: Chép lại y nguyên đề bài với mỗi lần tôi bảo bạn giải. Bắt đầu với câu này đi.*

Response: **Đề bài:** Cho một tập thực thể mạnh STUDENT có một thuộc tính khóa ứng viên SID, và một thuộc tính Email chứa các giá trị không trùng lặp. Phát biểu nào sau đây đúng? A. Email có thể UNIQUE nhưng không thể làm PK. B. Email có thể là khóa ứng viên và cần ràng buộc UNIQUE. C. Email UNIQUE thì không cần SID nữa. D. UNIQUE và PRIMARY KEY giống hệt nhau.

**Giải thích:**

> * Một thuộc tính chứa các giá trị không trùng lặp đủ điều kiện để trở thành một **khóa ứng viên** (Candidate Key). Khi SID được chọn làm khóa chính (Primary Key), thuộc tính Email đóng vai trò là khóa thay thế (Alternate Key) và cần ràng buộc UNIQUE trong lược đồ CSDL để đảm bảo tính duy nhất.  
> * **A sai** vì bất kỳ khóa ứng viên nào (nếu thỏa mãn không chứa giá trị NULL) đều có thể được chọn làm khóa chính.  
> * **C sai** vì một bảng có thể duy trì nhiều thuộc tính mang tính định danh cùng lúc, không bắt buộc phải bỏ một trong hai.  
> * **D sai** vì mỗi bảng chỉ có một Primary Key (không chấp nhận NULL), trong khi ràng buộc UNIQUE có thể đặt trên nhiều cột khác nhau.

**Answer:** B. Email có thể là khóa ứng viên và cần ràng buộc UNIQUE.

---

*User prompt: giải tiếp*

Response: **Đề bài:** F={A→B, B→C, D→E, CE→F}. Tính (AD)⁺. A. {A,D} B. {A,B,C,D} C. {A,B,C,D,E,F} D. {A,B,D,E}

**Các bước tính bao đóng (*AD*)\+:**

> 1. **Khởi tạo:**  
>    (*AD*)(0)\={*A*,*D*}  
> 2. **Áp dụng các phụ thuộc hàm trong *F*:**  
   * Xét *A*→*B*: Do *A*⊆{*A*,*D*} nên thêm *B*:  
     (*AD*)(1)\={*A*,*B*,*D*}  
   * Xét *B*→*C*: Do *B*⊆{*A*,*B*,*D*} nên thêm *C*:  
     (*AD*)(2)\={*A*,*B*,*C*,*D*}  
   * Xét *D*→*E*: Do *D*⊆{*A*,*B*,*C*,*D*} nên thêm *E*:  
     (*AD*)(3)\={*A*,*B*,*C*,*D*,*E*}  
   * Xét *CE*→*F*: Do {*C*,*E*}⊆{*A*,*B*,*C*,*D*,*E*} nên thêm *F*:  
     (*AD*)(4)\={*A*,*B*,*C*,*D*,*E*,*F*}  
> 3. Không còn phụ thuộc hàm nào sinh thêm thuộc tính mới, thuật toán dừng lại:  
>    (*AD*)\+\={*A*,*B*,*C*,*D*,*E*,*F*}

**Answer:** C {A,B,C,D,E,F}

---

*User prompt: giải tiếp*

Response: **Đề bài:** F={A→B, B→D, D→E}. Kết luận nào đúng? A. A→E B. E→A C. D→B D. AB→D

**Giải thích:**

Áp dụng **luật bắc cầu (Transitivity)** trong hệ tiên đề Armstrong:

> * Từ *A*→*B* và *B*→*D*⟹*A*→*D*  
> * Từ *A*→*D* và *D*→*E*⟹*A*→*E*

Do đó, phụ thuộc hàm ***A*****→*E*** được suy dẫn trực tiếp từ *F*.

Kiểm tra tính đúng/sai qua bao đóng của các phương án:

> * **A đúng:** *A*\+\={*A*,*B*,*D*,*E*}, chứa *E*⟹*A*→*E* đúng.  
> * **B sai:** *E*\+\={*E*}, không chứa *A*⟹*E*→*A* sai.  
> * **C sai:** *D*\+\={*D*,*E*}, không chứa *B*⟹*D*→*B* sai.  
> * **D:** Dù *AB*→*D* cũng thỏa mãn về mặt bao đóng, nhưng đây là bài toán kiểm tra điển hình về **luật bắc cầu** của hệ tiên đề Armstrong với các phụ thuộc hàm nguyên tố (*A*→*B*→*D*→*E*), nên **A** là đáp án mục tiêu chuẩn của câu hỏi.

**Answer:** A. A→E

**Sources**

> 1. [Y SINH THÁI HỌC \- TÀI LIỆU ÔN TẬP SINH HỌC 12 \- Studocu](https://www.studocu.vn/vn/document/truong-dai-hoc-tra-vinh/sinh-hoc-12/y-sinh-thai-hoc-tai-lieu-on-tap-sinh-hoc-12/131704772)  
> 2. [Bài Tập Tổng Hợp Về Phụ Thuộc Hàm Và Khóa Trong QLDB (Liệu40)](https://www.studocu.vn/vn/document/truong-dai-hoc-duy-tan/co-so-du-lieu/lieu40-bai-tap-co-so-du/85050180)  
> 3. [Bộ Câu Hỏi Trắc Nghiệm Ôn Tập Chương 9: Phụ Thuộc Hàm C09](https://www.studocu.vn/vn/document/truong-dai-hoc-su-pham-ky-thuat-thanh-pho-ho-chi-minh/co-so-du-lieu/bo-cau-hoi-trac-nghiem-on-tap-chuong-9-phu-thuoc-ham-c09/163569764)

---

*User prompt: giải tiếp*

Response: Bạn hãy bấm nút **"Câu tiếp theo"** trên hệ thống để màn hình chuyển sang câu hỏi mới, sau đó nhắn lại tôi sẽ chép nguyên đề bài và giải ngay nhé\!

---

*User prompt: giải tiếp*

Response: **Đề bài:** Với quan hệ E, mệnh đề tương đương nào đúng? σ\_{age\>30}(σ\_{dept='IT'}(E)) \= ? A. π\_{age,dept}(E) B. σ\_{age\>30}(E) × σ\_{dept='IT'}(E) C. σ\_{age\>30}(E) ∪ σ\_{dept='IT'}(E) D. σ\_{age\>30 ∧ dept='IT'}(E)

**Giải thích:**

Trong đại số quan hệ (Relational Algebra), phép chọn (*σ*) có tính chất giao hoán và xếp chồng (cascade of selection). Việc thực hiện liên tiếp nhiều phép chọn tương đương với một phép chọn duy nhất kết hợp các điều kiện bằng phép nối logic **VÀ** (∧):

*σc*1​​(*σc*2​​(*E*))=*σc*1​∧*c*2​​(*E*)

Áp dụng vào bài toán với *c*1​:age\>30 và *c*2​:dept=’IT’:

*σ*age\>30​(*σ*dept=′*IT*′​(*E*))=*σ*age\>30∧dept=′*IT*′​(*E*)

**Answer:** D. σ\_{age\>30 ∧ dept='IT'}(E)

---

*User prompt: giải tiếp (vẫn chép đề bài, nhưng giải chỉ cần đưa đáp án, nhanh hơn đi)*

Response: Màn hình của bạn hiện vẫn đang dừng ở câu 4 (đã làm xong).

Bạn hãy click vào nút **"Câu tiếp theo"** (hoặc bấm vào số **5**) trên trang web nhé. Ngay khi trang hiện câu mới, bạn nhắn "tiếp" là tôi sẽ chép đề và đưa đáp án luôn\!

---

*User prompt: xem lại*

Response: **Đề bài:** Given R(A,B,C,D,E), F \= {A→BC, B→D, CD→E}. Which non-trivial FD is implied by F? (Cho R(A,B,C,D,E), F \= {A→BC, B→D, CD→E}. Phụ thuộc hàm không tầm thường nào suy ra được?) A. A→E B. D→E C. B→E D. E→A

**Answer:** A. A→E

---

*User prompt: tiếp*

Response: **Đề bài:** Cho lược đồ ER, ánh xạ nào dưới đây phù hợp với lược đồ đã cho. A. MARKET(MarketID PK, Name, Phones TEXT); FARMER(FarmerID PK); CROP(CropID PK); SUPPLY(FarmerID, CropID, MarketID, Price, PK(FarmerID))

B. MARKET(MarketID PK, Name); PHONE(PhoneType PK, PhoneNumber, MarketID FK); CROP(CropID PK, Name); SUPPLY(FarmerID FK, CropID FK, MarketID FK, Price, PK(MarketID,CropID))

C. MARKET(MarketID PK, Name); MARKET\_PHONE(MarketID FK, PhoneType, PhoneNumber, PK(PhoneNumber)); FARMER(FarmerID PK, Name); CROP(CropID PK, Name); CROP(CropID PK, Name); SUPPLY(FarmerID, CropID, MarketID, Price)

D. MARKET(MarketID PK, Name); MARKET\_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber)); FARMER(FarmerID PK, Name); CROP(CropID PK, Name); SUPPLY(FarmerID FK→FARMER, CropID FK→CROP, MarketID FK→MARKET, Price, PK(FarmerID, CropID, MarketID))

**Answer:** D. MARKET(MarketID PK, Name); MARKET\_PHONE(MarketID FK→MARKET, PhoneType, PhoneNumber, PK(MarketID, PhoneNumber)); FARMER(FarmerID PK, Name); CROP(CropID PK, Name); SUPPLY(FarmerID FK→FARMER, CropID FK→CROP, MarketID FK→MARKET, Price, PK(FarmerID, CropID, MarketID))

---

*User prompt: tiếp*

Response: **Đề bài:** Cho ERD: Quan hệ nào dưới đây thể hiện ERD trên? A. PERSON(PassID UNIQUE/FK→PASSPORT) B. PERSON và PASSPORT không ràng buộc C. PASSPORT(PID UNIQUE/FK→PERSON) D. PERSON\_PASS(PID,PassID)

**Answer:** C. PASSPORT(PID UNIQUE/FK→PERSON)

**Sources**

> 1. [ĐỀ THI THỬ CSDL LÝ THUYẾT THIẾT KẾ \- Mô Hình ER & Dạng](https://www.studocu.vn/vn/document/hoc-vien-cong-nghe-buu-chinh-vien-thong/co-so-du-lieu/de-thi-thu-csdl-ly-thuyet-thiet-ke-mo-hinh-er-dang-chuan/149741396)

---

*User prompt: tiếp*

Response: **Đề bài:** R(A,B,C), F={AB→C, C→A}. Dạng chuẩn cao nhất của R là? A. 1NF B. 2NF nhưng không 3NF C. 3NF nhưng không BCNF D. BCNF

**Answer:** C. 3NF nhưng không BCNF

---

*User prompt: tiếp*

Response: **Đề bài:** F={A→B, C→D}. Tính (AC)⁺. A. {A,C} B. {A,C,D} C. {A,B,C,D} D. {B,C}

**Answer:** C. {A,B,C,D}

---

*User prompt: tiếp*

Response: **Đề bài:** Cho quan hệ R(A,B,C,D), F={A↔B, C→D}. Khóa ứng viên là? A. {AC, BC} B. {AB} C. {C} D. {A}

**Answer:** A. {AC, BC}

---

