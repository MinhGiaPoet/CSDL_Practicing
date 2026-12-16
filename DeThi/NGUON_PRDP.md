# Nguồn đề luyện (PRDP) trong repo

PRDP (problems for DB practicing) là mọi thứ dùng để luyện: đề kiểm tra thật, đề thi thử, bài tập, câu hỏi thảo luận trong slide,
trắc nghiệm, đề viết SQL, cùng lời giải và công cụ kiểm đáp án. File này liệt kê hết chúng để một phiên mới lọc và tạo đề.

Cập nhật: 16/12/2026 (thứ bậc nguồn trắc nghiệm và hai bộ trắc nghiệm của trường, mục 1; 10 đề luyện cuối kỳ, mục 1c; tài liệu chương trình cũ, mục 6). Đã soát toàn bộ file trong repo, 12 chat Gemini, 64 ảnh
DeepSeek và từng trang slide.

**Cách dùng.** Mở phiên mới, gõ: *"Đọc `DeThi/NGUON_PRDP.md` rồi tạo đề: [phần cần ôn / loại đề / số câu]"*.
Claude lọc nguồn bên dưới, tạo đề **mới** (không chép nguyên câu cũ, trừ khi được xin), có đáp án để tự chấm.

**Giữ file này đúng:** thêm nguồn đề mới vào repo thì thêm dòng ở mục tương ứng và đổi ngày cập nhật.

Bối cảnh: ôn thi kết thúc học phần CSDL (PTIT, cô Đỗ Thanh Hà, lớp tài năng ATTT), đi theo `LoTrinhHoc.md`.

Mã giai đoạn A–I theo `LoTrinhHoc.md`:
- A: Chương 1
- B: ER/EER
- C: mô hình quan hệ, ánh xạ ER
- D: đại số quan hệ (RA), ràng buộc
- E: phụ thuộc hàm (FD)
- F: chuẩn hóa
- G: SQL cơ bản
- H: truy vấn con, gom nhóm
- I: cập nhật, giao dịch, ràng buộc

Mức tin cậy lời giải:
- **[HT]** đáp án hệ thống DB-Lab (đáp án được chấm)
- **[CK]** Claude giải và đã kiểm (chạy MariaDB, tính bằng chương trình hoặc khớp HT)
- **[GV]** lời giải của cô trong slide
- **[C]** Claude tự giải, chưa đối chiếu HT
- **[—]** chưa có lời giải

## 1. Trắc nghiệm lý thuyết

Thứ bậc các nguồn trắc nghiệm (bạn chốt 16/12/2026):
1. **Hàng đầu:**
   - **Phần A đề giữa kỳ thật** (mã 104, 12 câu, mục 2): đề của cô, theo chương trình mới.
   - **Hai bộ trắc nghiệm của trường** (mục 1a): trải khắp chương trình.

   Phần A chưa bao quát cả chương trình như hai bộ kia, nhưng vẫn xếp hàng đầu vì là đề của cô. Đề trắc nghiệm ôn cuối kỳ
   lấy phần lớn câu và văn câu từ nhóm này.
2. **Luyện theo chương:**
   - Test 1–3 trên DB-Lab (mục 1b) và `NganHang_BoSung_DBLab.md`: mỗi bài tập trung một chương và lặp dạng câu.
   - `nganHangA.py` (mục 2): câu Claude soạn theo khung Phần A giữa kỳ, chỉ gồm C, E, F.

   Dùng nhóm này khi ôn riêng một chương.

Thứ bậc không nói gì về độ tin cậy đáp án; chỗ đó xem cột "Lời giải" ở từng bảng.

### 1a. Trắc nghiệm của trường: hàng đầu

Thư mục `DeThi/TracNghiemTruong/`, bạn gửi 16/12/2026. Chưa tìm thấy đề trắc nghiệm cuối kỳ của các khóa trước. Hai bộ dưới
đây là trắc nghiệm của trường duy nhất tìm được và trải khắp chương trình, nên xếp **hàng đầu** cùng Phần A đề giữa kỳ. Cả
hai không phải đề của cô; bộ 345 câu thuộc chương trình cũ (2007), bộ 250 câu do anh chị khóa trên chia sẻ (file 2015). Mỗi bộ có
`GhiChu.md` riêng.

Lưu ý khi dùng:
- Bộ 345 câu dùng thuật ngữ cũ (Ω, khóa dự bị, phép tách, phủ tối tiểu). Khi ra đề thì đổi sang thuật ngữ trong slide của cô.
  Chữ trích từ PDF mất ký hiệu, nên chép câu phải xem ảnh trang.
- Bộ 250 câu viết SQL theo SQL Server (DB-Lab cũng có trình này) và dùng định nghĩa dạng chuẩn cũ (theo khóa chính). Khi
  định nghĩa khác slide thì theo slide.
- Câu thuộc phần slide mới không dạy (mô hình phân cấp/mạng, tối ưu hóa, phân quyền) chỉ ôn lướt.

| Nguồn | Nội dung | Lời giải | Giai đoạn |
|---|---|---|---|
| `TracNghiemTruong/NganHang345/` (PDF + `GhiChu.md`) | Ngân hàng đề thi trắc nghiệm hệ ĐHTX (2007), 345 câu a–d, ba lượt theo chương: hỏi thẳng (1–156), "khẳng định đúng nhất" (157–247), điền khuyết (248–323), bài tính FD/SQL/RA (324–345). Không có đáp án; bạn chọn để nguyên, không chép lại | [—] | A–H |
| `TracNghiemTruong/TracNghiem250/TracNghiem250_DapAn.md` | 250 câu a–d, chép đủ từ PDF, mỗi câu ghi giai đoạn. Đáp án gốc tô đỏ. Claude đã kiểm từng câu: gốc sai 7 câu (15, 45, 48, 80, 98, 191, 227, có ghi đáp án đúng), đề lỗi/nhiều đáp án 8 câu (⚠), mất hình ER 14 câu (🖼). Cùng bộ này có trên web PTIT Quizz (`co-so-du-lieu-01`), trùng cả câu lẫn đáp án. Mạnh ở FD/chuẩn hóa (87 câu) và đọc hiểu SQL (74 câu); SQL viết theo SQL Server; không có câu giao dịch | [CK] 50 câu FD/dạng chuẩn tính bằng `nguon/kiemFD.py`; còn lại [C] | A–I |

Các câu theo giai đoạn của ngân hàng 345 câu:
- **A:** 1–44, 157–170, 248–264
- **B:** 52–54, 178–179
- **C:** 45–51, 265–272
- **D:** 110–127, 171–177, 228–232, 297–304, 332–345
- **E:** 55–94, 180–207, 273–284, 324–331
- **F:** 86–109, 208–227, 285–296
- **G, H:** 128–137, 233–237, 305–307, 332–345
- **Phần slide mới không dạy** (tối ưu hóa, an toàn/phân quyền; chỉ ôn lướt): 138–156, 238–247, 308–323

Các câu theo giai đoạn của bộ 250 câu (bảng đầy đủ ở đầu `TracNghiem250_DapAn.md`):
- **A:** 16 câu
- **B:** 17 câu
- **C:** 29 câu
- **D:** 9 câu
- **E:** 38 câu
- **F:** 49 câu
- **G:** 38 câu
- **H:** 36 câu
- **I:** 18 câu (DDL, DML, ràng buộc; không có giao dịch)

### 1b. Đề DB-Lab của cô: luyện theo chương

| Nguồn | Nội dung | Lời giải | Giai đoạn |
|---|---|---|---|
| `DapAnChinhThuc/Test1_EER.md`, `Test2_RA.md`, `Test3_FD.md` | 55 + 73 + 66 câu. Có đủ nội dung câu, đáp án hệ thống, % lớp làm đúng, phương án sai hay bị chọn, "10 câu lớp sai nhiều nhất". Đây là ngân hàng trắc nghiệm đầy đủ nhất | [HT] | A–F |
| `NganHang_Test1_EER.md` | Test 1 "Chương 1 và Mô hình EER" (28/9), 43/55 câu, gần như toàn "ánh xạ ER → quan hệ" | [C] | A, B, C |
| `NganHang_Test2_RA.md` | Test 2 "RA - ATTT" (9/10), đủ 74 câu, có bảng mã đáp án nhiễu D1–D14 | [C] | D |
| `NganHang_Test3_FD.md` | Test 3 "FD - ATTT" (16/10), 18/96 câu: bao đóng, khóa, phủ tối thiểu, dạng chuẩn | [CK], khớp HT | E, F |
| `NganHang_BoSung_DBLab.md` | 10 câu trộn ER/RA/FD/dạng chuẩn, 5 câu mới (2, 3, 8, 9, 10). Câu 3 có hai phương án đúng là A và D | [CK] | B–F |

Mỗi bài Test xoáy vào một chương (EER, RA, FD) và lặp dạng câu, nên dùng khi ôn riêng chương đó. Chỗ quý nhất là đáp án hệ
thống và phương án sai lớp hay chọn: lấy làm mẫu đáp án nhiễu cho mọi đề trắc nghiệm.

Khi ngân hàng và HT khác nhau thì giải lại để kiểm, nhưng đáp án HT mới là đáp án được chấm.

### 1c. Đề trắc nghiệm luyện cuối kỳ (Claude soạn, 16/12/2026)

`DeThi/DeLuyen_CuoiKy/`: 10 đề mã 301–310, mỗi đề 40 câu 4 phương án, rải đều giai đoạn A–I (4–5 câu mỗi giai đoạn).
Chưa biết khung đề trắc nghiệm cuối kỳ, nên bộ này làm tạm theo yêu cầu "rải đều các chương, các slide".

- **Khung:** 73 dạng câu (danh mục và slide ở `nguon/congThuc.py`). Mỗi giai đoạn có 1–2 dạng cốt lõi có ở mọi đề, còn lại
  là dạng xoay chia cho ba công thức CT1, CT2, CT3. Đề 301–303 dùng lần lượt ba công thức nên làm liền ba đề là gặp đủ mọi
  dạng; đề 304–310 xoay vòng lại công thức với câu mới. 400 câu, không câu nào lặp giữa các đề.
- **Nguồn câu:** viết lại từ nhóm hàng đầu (Phần A GK104, TN250, NH345) và Test 1–3 (phương án nhiễu theo lỗi lớp hay
  chọn), phần còn lại soạn theo slide; mỗi câu ghi nguồn và trang slide trong file đáp án. Giai đoạn I (giao dịch, mức cô
  lập, khóa ngoại) soạn theo slide 13 vì hai bộ của trường không có.
- **Lời giải:** 65 câu FD/khóa/phủ/phân rã/dạng chuẩn [CK] tính bằng `fd.py`; 60 câu SQL và đại số quan hệ có bảng dữ liệu [CK] đã chạy trên
  SQLite và MariaDB; còn lại [C]. Đáp án mỗi đề chia đều 10 A, 10 B, 10 C, 10 D.
- **Thêm đề / câu:** thêm câu vào `nguon/cau_X.txt` (cú pháp ở đầu `cau_A.txt`) hoặc `nguon/cauTinh.py`, thêm mã đề vào `DE`
  trong `congThuc.py` (mã tiếp theo: 311), rồi chạy `nguon/build.sh --mariadb`. Script dừng nếu thiếu câu cho dạng nào hoặc
  một đáp án tính lại không khớp.

## 2. Đề kiểu giữa kỳ trên giấy (90 phút, thang 10)

| Nguồn | Nội dung | Lời giải | Giai đoạn |
|---|---|---|---|
| `NganHang_GiuaKy_MaDe104.md` | Đề thật mã 104, kèm trang 3 của mã 103 (cấu trúc bên dưới). Phần A (12 câu trắc nghiệm) thuộc nhóm **hàng đầu** của mục 1 | [C] | B–F |
| `GiuaKy_MaDe104/` | Đề 104 dựng lại thành PDF/Word | | |
| `DeLuyen_GiuaKy/` | 10 đề thi thử mã 201–210 cùng khung (PDF + docx), đáp án ở `DapAn_DeLuyen_GiuaKy.md` | [CK], tính bằng `nguon/fd.py` | B–F |
| `DeLuyen_GiuaKy/nguon/nganHangA.py` | Kho 32 câu trắc nghiệm 3 phương án cho Phần A: ánh xạ ER 5, FD 8, khóa 5, phân rã 6, dạng chuẩn 8. Phương án đầu là đáp án, mỗi câu có lý do | [CK] | C, E, F |

Cấu trúc đề mã 104:
- A: 12 câu trắc nghiệm 3 phương án.
- B: bao đóng, phân loại K/S/N, phủ tối thiểu.
- C: phân rã (mất mát? bảo toàn?) + phép chiếu FD.
- D: ER → 8 quan hệ, điền Đ/S.
- E: điền ô trống trong biểu thức RA.
- F: chứng minh 3NF, xét BCNF và phân rã.

## 3. Viết SQL (DB-Lab có hai trình MySQL và SQL Server; repo chạy thử bằng MariaDB)

DB-Lab cho mỗi câu một "CSDL mặc định" (MySQL hoặc SQL Server) và menu "Trình SQL" để đổi. Ví dụ đề CST-0684 có 19 câu mặc
định MySQL, 8 câu mặc định SQL Server. Repo chỉ chạy thử được MariaDB (cú pháp như MySQL). Cú pháp khác nhau giữa hai trình
xem kinh nghiệm số 4 của `NganHang_SQL_DBLab.md` và bảng cuối `11_SQL_TruyVanCoBan_BangTraCuu.md`.

Mục lục chính là `BaiTap/SQL_DBLab/PhanLoai_SQL.md`: 71 bài xếp theo phần G1–G5, H1–H6, I1, I7 và độ khó ★/★★/★★★. File có bảng
theo cuộc thi và mục "Khi ra đề luyện SQL".

⭐ **Ưu tiên "ATTT - Final test"** (CST-0778, 22 câu). Đây là bài cuối cô cho luyện, sát đề cuối kỳ nhất:
A1–A9, B1–B5, D1, D2, D3, D4, D6, D7, D9, D10 (13 SELECT + 9 UPDATE/DELETE).

**`BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md`** [CK, đã chạy MariaDB bằng `ChayThu/01`–`04`]. Đầu file có bảng "Kinh nghiệm nộp bài".

| Mục | Nội dung |
|---|---|
| A1–A14 | SELECT |
| B1–B5 | UPDATE/DELETE (bộ DEMO Customer–SaleOrder) |
| C1–C10 | "Update commands" CST-0761: mới có trang 1 (câu 1–10 trên 35 câu) |
| D1–D10 | "Đề 1–4, câu 6–8": 1 SELECT + 2 UPDATE/DELETE trên lược đồ 4–7 bảng, đúng dạng đề cuối kỳ |
| E | Lý thuyết giao dịch: đọc bẩn, đọc không lặp lại |
| F | 5 bài chỉ còn lời giải |

**Các nguồn SQL khác**

| Nguồn | Nội dung | Lời giải |
|---|---|---|
| `DeBai_ThucHanhSQL_CST0684.md` | "Thực hành SQL - ATTT TN", 27/30 câu có đề (TH1–TH30). 13 câu trùng ngân hàng; 14 câu mới: TH11, 13, 14, 15, 17, 18, 20, 21, 24, 25, 26, 29, 30. TH22, TH23 chỉ có tên | [—] với câu mới |
| `DeLuyen_VanDeThi.md` | 12 đề tự soạn theo văn đề thi (L1–L12) + script dữ liệu. Đây là **mẫu văn phong** khi viết đề SQL mới | [CK] ở `ChayThu/05_DeLuyen_VanDeThi.sql` |
| `BaiGiang/Chuong2_MoHinhDuLieu/11_SQL_TruyVanCoBan_BangTraCuu.md` | Bảng cú pháp; mục 13 có câu tự kiểm tra (giai đoạn G) | có |

Chưa có đề: "Group 03 - Select" (CST-0717, 45 câu); "Update commands" câu 11–35.

## 4. Bài tập tự luận

| Nguồn | Nội dung | Lời giải | Giai đoạn |
|---|---|---|---|
| `BaiTap/RA_NangCao/07_BaiTapNangCao_DaiSoQuanHe.pdf` | 25 bài RA trên lược đồ SOC (an ninh mạng, RBAC), chia 4 phần (bên dưới) | `LoiGiai_07_DaiSoQuanHe.docx` | D |
| `BaiTap/ERD/BaiTap_MoHinhERD.pdf` | 4 bài: khóa ứng viên; thực thể yếu; IS-A disjoint/total; lực lượng liên kết và vị trí khóa ngoại | [—] | B, C |
| `BuoiHoc/2026-10-09_PhuThuocHam/GiaoBai.md` | 4 bài cô giao (= slide 08 tr.44), chi tiết bên dưới | [—] | E |
| `BuoiHoc/2026-10-23_PhanRa_BCNF_3NF/GhiChep.md` | 11 lược đồ slide 48 file 10: tìm khóa, xét BCNF/3NF, phân rã, tổng hợp 3NF. Kèm thuật toán, ví dụ 3NF (1)(2), "bảng công thức cần thuộc" (mục 6). `Anh/` có ảnh slide lời giải bài 1, 3, 11 của cô | [CK], đủ ở mục 7 | F |

- **4 phần của file 07:** A truy vấn cơ bản (bài 1–8) · B phép chia, "tất cả" (9–14) · C chính sách → ràng buộc (15–20) ·
  D lý thuyết (21–25). Bài ⋆ là bài khó, ⋆⋆ là bài chứng minh.
- **4 bài trong GiaoBai:**
  - bao đóng + tìm khóa;
  - FD theo ngữ nghĩa DonHang và dị thường;
  - chứng minh bắc cầu giả bằng 3 tiên đề;
  - NHATKY (bài riêng ATTT).

  File này còn ghi lời cô chữa bài tìm khóa ở slide 08 tr.36–37 (bài 1: khóa AC, BC, CD; bài 2: 4 khóa). Ghi hình buổi đó là
  `GhiHinh_19h13.mp4`.
- `BaiTap/ThucHanh/MauBaoCao_ThucHanh.docx` là mẫu báo cáo LAB, không phải đề.

## 5. Bài tập, câu hỏi trong slide (`BaiGiang/`, số trang theo PDF)

| Giai đoạn | Vị trí và nội dung |
|---|---|
| A | 02 tr.20: 5 câu thảo luận về thành phần DBMS (metadata, dữ liệu dẫn xuất, xử lý truy vấn, ACID…). 02 tr.26: 4 câu chọn mô hình DBMS. File 01 không có bài tập (tr.29–34 chỉ là hình đọc thêm về Big Data) |
| B | 03 tr.33: "làm bài theo yêu cầu", không ghi đề (kèm link video tự học; bài nộp qua Google Form "Bài tập thực thể liên kết" 4/9, repo chưa có nội dung form). 04 tr.19: kiểm tra lại lược đồ ER COMPANY (3 câu). 04 tr.43–44: câu hỏi về kết hợp. 04 tr.64: danh sách câu hỏi khi tinh chỉnh lược đồ. 04 tr.66: 4 bài ER/EER |
| C | 05 tr.15: chỉ ra các thể hiện tương đương. 05 tr.57: 3 bài trên lớp (ánh xạ CARD ACCOUNT; DANGKY có học lại; CREATE TABLE THANNHAN/THAMGIA) + 4 câu ôn tập |
| D | 06 tr.4–5: CSDL ngân hàng Accounts/Customers, câu a–g (lược đồ, khóa, miền giá trị, tìm lỗi thiết kế); gợi ý lời giải ở tr.6–8 [GV]. 06 tr.40–41: 11 câu RA trên Product/PC/Laptop/Printer; lời giải ở 08 tr.4–8, câu a–k [GV]. 06 tr.50–51: biểu diễn ràng buộc bằng RA, bài 1–6; lời giải ở 08 tr.9–10 [GV] |
| E | 08 tr.14–15: kiểm tra FD trên bảng phim, có trả lời [GV]. 08 tr.26: bài People (FD theo ngữ nghĩa, khóa) [GV]. 08 tr.31: tính bao đóng [GV]. 08 tr.36–37: tìm mọi khóa, bài 1–2 (đáp số trong GiaoBai). 08 tr.44: 4 bài (= GiaoBai) |
| F | 09 tr.32–34: R(A,B,C,D,E), tìm khóa, xét BCNF, có lời giải [GV]. 10 tr.48: 11 lược đồ (lời giải trong GhiChep) |
| G | 11 tr.25: câu hỏi NULL ("`length <= 120 OR length > 120`" có trả mọi phim không?). 11 tr.46–48: bài 1–3 có lời giải [GV] (biến bộ; phép toán tập hợp; OR và UNION có như nhau không) |
| H | 12 tr.25–27: bài 1–3 truy vấn con. 12 tr.42–46: bài 4–8 gom nhóm (bài 7 tìm lỗi sai, bài 8 khách hàng VIP). Các bài có phân tích hoặc gợi ý và câu hỏi mở rộng |
| I | 13 không có bài tập riêng. Giao dịch luyện bằng mục E của ngân hàng SQL; ràng buộc, khóa ngoại tự ra theo slide 60–93 |

## 6. Tài liệu chương trình cũ (tham khảo)

Thư mục `TaiLieuThamKhao/ChuongTrinhCu/`, bạn gửi 16/12/2026. Ghi chú đầy đủ ở `GhiChu_ChuongTrinhCu.md` trong thư mục đó:
phần nào ngoài chương trình mới, thuật ngữ cũ ↔ mới. Bỏ các phần slide mới không dạy (mô hình phân cấp/mạng, lưu trữ, tối ưu
hóa truy vấn, an toàn/GRANT/REVOKE) và đổi thuật ngữ cũ sang thuật ngữ slide của cô.

| Nguồn | Nội dung | Lời giải | Giai đoạn |
|---|---|---|---|
| `GiaoTrinh_CSDL_PhamTheQue_2006.pdf` | Giáo trình 7 chương. Mỗi chương có trắc nghiệm (tổng 81 câu, không đáp án) và câu hỏi tự luận. Bài tập đáng làm: chương 3 khoảng 40 bài FD/bao đóng/khóa/phủ (tr.72–77), chương 4 khoảng 19 bài tách 3NF/BCNF, chiếu FD (tr.96–99), chương 5 ba bài lớn khoảng 60 truy vấn RA/SQL (tr.150–153). Chương 4–5 bị in lặp, chỉ đọc bản đầu | [—] | A–H |
| `SlideKhoaTruoc/` (12 file) | Slide chương trình cũ (thầy Nguyễn Đình Hóa), chép từ repo công khai huyinit/CSDL-PTIT. Ít bài tập: 05 tr.39 câu hỏi kết hợp (có trả lời), 06 tr.51 bài ánh xạ lớp cha/lớp con, 09 tr.7 ví dụ tìm khóa từng bước | — | A–I |

## 7. Nguồn thô (chỉ để tra, nội dung đã chuyển hết vào các file trên)

- `TaiLieuGoc/TongHop_Gemini_DeepSeek_2026-12-05.md`
  - Phần 1 là 12 chat Gemini:
    - chat 5 là 11 bài slide 48 (đã có trong GhiChep);
    - chat 8 là lý thuyết giao dịch (mục E ngân hàng SQL);
    - các chat còn lại là SQL (đã có trong `NganHang_SQL_DBLab`).
  - Phần 2 là 64 ảnh gửi DeepSeek: hội thoại 1–2 (46 ảnh) chuyển vào `NganHang_Test1_EER`, hội thoại 3 (18 ảnh) chuyển vào
    `NganHang_Test3_FD`.
- `TaiLieuGoc/Gemini_GiaiDe_TracNghiem_2026-12-08.md`: bản gốc của `NganHang_BoSung_DBLab.md`.
- `DeThi/AnhGoc/`: 4 kho nén ảnh đề gốc (Test 1, Test 2, Test 3, giữa kỳ 104).

## 8. Chỗ còn mỏng (phải tự ra theo slide)

- **A (Chương 1):** chương trình mới chỉ có câu thảo luận và phần Chương 1 lẫn trong Test 1. Hai bộ trắc nghiệm của trường
  (mục 1a) bù được: bộ 345 câu có 75 câu Chương 1 (chưa có đáp án), bộ 250 câu có 16 câu có đáp án.
- **I (giao dịch, mức cô lập, CHECK/assertion, khóa ngoại ON DELETE/UPDATE):** chỉ có mục B, C, E của ngân hàng SQL. Hai bộ
  trắc nghiệm của trường và tài liệu chương trình cũ cũng không có phần giao dịch.
- **Google Form trên Classroom chưa chép:** "Bài tập thực thể liên kết" (4/9), "Mô hình thực thể liên kết mở rộng" (11/9),
  "Lab 01.02" (28/9). Ba form còn lại đã có đề trong repo: Week 02 = 02 tr.20, 26; RA = 06 tr.40–41; FD = 08 tr.44.
- **Chưa có đề cuối kỳ thật.** Hình thức gần nhất: Final test (SQL), Test 1–3 và hai bộ trắc nghiệm của trường (trắc
  nghiệm), giữa kỳ 104 (giấy). Đề trắc nghiệm luyện cuối kỳ tự soạn ở mục 1c.

## 9. Cách tạo đề

- **Đọc trước:** `DeThi/HUONG_DAN_RA_DE.md` (mục 1–7 là trắc nghiệm DB-Lab, mục 8 là đề giấy kiểu giữa kỳ). Xem vài câu mẫu của
  ngân hàng cùng loại.
- **Trắc nghiệm:** theo thứ bậc ở đầu mục 1.
  - Mọi đề trắc nghiệm lấy phần lớn câu từ nhóm hàng đầu, chọn câu thuộc giai đoạn đang ôn. Nhóm này gồm Phần A đề giữa kỳ
    (mã 104) và hai bộ trắc nghiệm của trường (mục 1a).
  - Khi ôn riêng một chương thì bổ sung bằng Test 1–3 (mục 1b) và `nganHangA.py`, nhất là cho các chương chúng tập trung
    (EER, RA, FD, dạng chuẩn).
  - Đáp án nhiễu nên mô phỏng "phương án sai hay bị chọn" trong `DapAnChinhThuc/`. Những câu lớp sai nhiều thì nên có mặt.
  - Bộ 345 câu: chưa có đáp án, nên Claude tự giải rồi đổi thuật ngữ sang slide của cô.
  - Bộ 250 câu: đáp án đã kiểm. Bỏ câu ⚠ và 🖼; với câu ❌ thì dùng đáp án Claude ghi. Câu SQL giữ cú pháp SQL Server được
    (DB-Lab có trình này), nhưng ghi rõ trình; câu nào đáp án đổi theo trình (ví dụ `TOP` không chạy trên MySQL) thì sửa đề.
  - Bạn xin luyện thẳng một bộ thì được dùng nguyên câu; còn khi tạo đề mới thì viết lại câu và đổi số liệu.
- **Câu FD, khóa, chuẩn hóa:** tính lại đáp án bằng `DeThi/DeLuyen_GiuaKy/nguon/fd.py` (có `closure`, `keys`, `mincover`,
  `all_mincovers`, `proj`, `preserves`, `lossless`).
- **Đề kiểu giữa kỳ:** thêm mục vào `DeThi/DeLuyen_GiuaKy/nguon/cacDe.py` (mã tiếp theo: 211), rồi chạy `nguon/build.sh`.
- **Đề trắc nghiệm tổng hợp cuối kỳ (40 câu, A–I):** dùng bộ sinh đề `DeThi/DeLuyen_CuoiKy/nguon/` (mục 1c, mã tiếp theo: 311).
- **SQL:** làm theo mục "Khi ra đề luyện SQL" của `PhanLoai_SQL.md`:
  - ưu tiên dạng ⭐ Final test;
  - độ khó khoảng 1/2 ★★, 1/3 ★★★;
  - 60% SELECT, 40% UPDATE/DELETE;
  - viết theo văn `DeLuyen_VanDeThi.md`, kèm script dữ liệu;
  - ghi rõ trình SQL (MySQL hoặc SQL Server) cho từng câu như DB-Lab;
  - chạy lời giải trên MariaDB (`service mariadb start`) trước khi đưa; câu dùng trình SQL Server thì kèm bản T-SQL, ghi là
    chưa chạy thử;
  - viết đáp án theo bảng "Kinh nghiệm nộp bài".
- **Lưu đề vào repo:** đặt đúng thư mục theo `README.md` và cập nhật cây thư mục. Bài SQL thì thêm dòng vào `PhanLoai_SQL.md`,
  rồi thêm nguồn vào file này. Không đưa họ tên, mã SV, điểm của bạn cùng lớp.
