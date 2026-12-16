# CSDL_Practicing

Repo ôn tập môn Cơ sở dữ liệu (PTIT) của người dùng. Trao đổi bằng tiếng Việt. Cấu trúc thư mục xem `README.md`.

- `BaiGiang/`: slide bài giảng theo chương (file 01–06, 08–13).
  `BaiGiang/Chuong2_MoHinhDuLieu/11_SQL_TruyVanCoBan.pdf`: SQL truy vấn cơ bản (SELECT một bảng, NULL, ORDER BY, các
  loại JOIN, biến bộ, UNION/INTERSECT/EXCEPT). `11_SQL_TruyVanCoBan_BangTraCuu.md` cạnh đó là bảng cú pháp và quy tắc
  thực dụng rút từ file này; khi người dùng hỏi cú pháp SQL hoặc nhờ ra bài SQL thì dùng file đó.
  `12_SQL_TruyVanCon_GomNhom.pdf` (SQL Part 2, 47 trang): truy vấn con (vô hướng, EXISTS/IN/ALL/ANY, tương quan, trong FROM),
  hàm tổng hợp, GROUP BY, NULL khi gom nhóm, HAVING, thứ tự thực thi logic, bài tập 1–8.
  `13_SQL_CapNhat_GiaoDich_RangBuoc.pdf` (SQL Part 3, 93 trang, không ghi chương): INSERT/UPDATE/DELETE/TRUNCATE, giao dịch,
  ACID, các hiện tượng tranh chấp và bốn mức cô lập (trang 37–51), NOT NULL/CHECK/assertion, khóa, khóa ngoại và chính sách
  ON DELETE/UPDATE, ba loại toàn vẹn. Lộ trình: giai đoạn H (file 12) và I (file 13).
  `BaiGiang/Chuong3_PhuThuocHam/08_PhuThuocHam.pdf` là Chương 3, Bài 6 "Phụ thuộc hàm": ôn RA và ràng buộc, định nghĩa FD,
  hệ tiên đề Armstrong, khóa và siêu khóa, bao đóng, thuật toán tìm mọi khóa, phủ tối thiểu, phép chiếu FD.
  Khi người dùng nhờ giảng lại bài này: giảng từng phần ngắn, có ví dụ và câu tự kiểm tra, bám theo slide.
  `BaiGiang/Chuong3_PhuThuocHam/09_ChuanHoa_CacDangChuan.pdf` (học 16/10/2026, slide ghi "Chương 2 — Các dạng chuẩn hóa"
  nhưng là phần tiếp của bài FD): bất thường, phân rã, kết nối không mất mát, bảo toàn phụ thuộc, 1NF/2NF/3NF/BCNF
  (ví dụ INVOICE, Movie). Giảng lại theo cùng cách như file 08.
- `BaiTap/RA_NangCao/`: bài tập nâng cao đại số quan hệ (file 07) và lời giải Word. `BaiTap/ERD/`: 4 bài ERD cơ bản (chưa
  có lời giải). `BaiTap/ThucHanh/`: mẫu báo cáo thực hành LAB của bộ môn.
- `BaiTap/SQL_DBLab/NganHang_SQL_DBLab.md`: 39 bài SQL làm trên DB-Lab, chép từ chat Gemini, lời giải đã chạy thử trên
  MariaDB (script trong `ChayThu/`); đầu file có bảng kinh nghiệm nộp bài (một câu lệnh, tên cột đúng chữ hoa/thường, không
  thêm ORDER BY thừa). `TaiLieuGoc/TongHop_Gemini_DeepSeek_2026-12-05.md` là bản chép gốc (Phần 1 chat Gemini, Phần 2 ảnh đề
  gửi DeepSeek); nội dung đã được chuyển vào `BaiTap/SQL_DBLab/` và các ngân hàng trong `DeThi/`.
- `BuoiHoc/<ngày>_<chủ đề>/`: ghi hình buổi học và `GiaoBai.md` (bài được giao, nơi nộp, deadline).
  `BaiGiang/Chuong3_PhuThuocHam/10_ChuanHoa_PhanRa_BCNF_3NF.pdf` (50 trang, cô gửi 29/10): slide 1–34 trùng file 09, slide 35–48
  là phân rã BCNF, tổng hợp 3NF, ví dụ 3NF (1)(2), 3NF nhưng không BCNF, bài tập 11 lược đồ (slide 48).
  `BuoiHoc/2026-10-23_PhanRa_BCNF_3NF/`: buổi cô chiếu bản 55 trang (có thêm slide lời giải bài 1, 3, 11 mà bản PDF 50 trang
  không có; ảnh trong `Anh/`). `GhiChep.md` ở đó chép lại thuật toán phân rã BCNF, tổng hợp 3NF và giải đủ 11 bài slide 48;
  khi giảng giai đoạn F4–F6 của lộ trình thì dùng file này.
- `DeThi/`: hướng dẫn ra đề và ngân hàng câu hỏi chép lại từ bốn bài kiểm tra: ba bài trắc nghiệm trên DB-Lab (EER 28/9,
  RA 9/10, FD 16/10) và một đề giữa kỳ in giấy mã 104; ảnh gốc nén trong `DeThi/AnhGoc/`. `DeThi/GiuaKy_MaDe104/` là đề
  giữa kỳ dựng lại thành PDF/Word (chữ bôi đen được), nguồn và `build.sh` trong `nguon/`. `DeThi/DeLuyen_GiuaKy/` là 10 đề
  thi thử mã 201–210 cùng khung, sinh từ `nguon/cacDe.py` bằng `nguon/build.sh` (đáp án tự tính trong `DapAn_DeLuyen_GiuaKy.md`).
  `DeThi/DeLuyen_CuoiKy/` (16/12/2026): 10 đề trắc nghiệm luyện cuối kỳ mã 301–310, 40 câu rải đều A–I theo ba công thức xoay
  vòng (CT1–CT3, 73 dạng câu trong `nguon/congThuc.py`); ngân hàng câu `nguon/cau_A–I.txt` + `cauTinh.py`, sinh lại bằng
  `nguon/build.sh --mariadb` (tự kiểm đáp án FD bằng `fd.py`, câu SQL bằng SQLite/MariaDB).
  `DeThi/DapAnChinhThuc/`: đáp án **của hệ thống** cho đủ câu Test 1–3 (kèm tỉ lệ lớp làm đúng, phương án sai hay bị chọn),
  trích từ file kết quả thi cả lớp. Đáp án trong các ngân hàng là Claude tự giải; khi hai bên khác nhau thì giải lại để
  kiểm, nhớ rằng đáp án hệ thống mới là đáp án được chấm. `DeThi/NganHang_BoSung_DBLab.md`: 10 câu trắc nghiệm chép thêm
  từ DB-Lab (trộn ER, RA, FD, dạng chuẩn; 5 câu mới), đáp án Claude giải lại.
  `DeThi/TracNghiemTruong/` (thêm 16/12/2026): hai bộ **trắc nghiệm của trường**, không phải đề của cô.
  **Thứ bậc trắc nghiệm** (người dùng chốt, chi tiết ở đầu mục 1 `NGUON_PRDP.md`):
  - hàng đầu là Phần A đề giữa kỳ thật (của cô, chương trình mới) và hai bộ này (bao quát cả chương trình; chưa tìm thấy đề
    trắc nghiệm cuối kỳ khóa trước);
  - Test 1–3 trên DB-Lab và `nganHangA.py` chỉ để luyện theo chương, vì mỗi bài xoáy vào một chương và lặp dạng.
  - `NganHang345/`: ngân hàng đề hệ ĐHTX 2007, 345 câu, không đáp án. Người dùng chọn để nguyên, không chép lại. Dùng thuật
    ngữ cũ, khi ra đề thì đổi sang thuật ngữ slide. Câu thuộc phần slide mới không dạy (phân cấp/mạng, tối ưu hóa truy vấn,
    phân quyền) chỉ ôn lướt.
  - `TracNghiem250/`: 250 câu có đáp án tô đỏ (anh chị khóa trên chia sẻ, repo công khai Thunga269/CSDL_PTIT), chép thành
    `TracNghiem250_DapAn.md` có giai đoạn A–I. Claude đã kiểm: đáp án gốc sai 7 câu, đề lỗi 8 câu, mất hình 14 câu (ghi ở
    từng câu). File `.md` sinh từ `nguon/taoNganHang.py`, sửa ở script. SQL viết theo SQL Server (DB-Lab cũng có trình
    này, nên giữ được; khi ra đề ghi rõ trình); chỗ định nghĩa dạng chuẩn khác slide thì theo slide.
- `TaiLieuThamKhao/ChuongTrinhCu/` (thêm 16/12/2026): giáo trình 2006 và 12 slide khóa trước chép từ repo công khai
  huyinit/CSDL-PTIT. Đây là chương trình cũ, chỉ để tham khảo: bỏ phần ngoài chương trình mới, đổi thuật ngữ cũ sang thuật
  ngữ slide của cô; chi tiết trong `GhiChu_ChuongTrinhCu.md` ở đó.
- Repo đã để private (từ 12/2026), nhưng vẫn không đưa lên họ tên, mã SV, IP, điểm từng người của bạn cùng lớp. File có
  dữ liệu như vậy (ví dụ `exam_result_*.xlsx`) thì chỉ trích nội dung học, ẩn danh, bằng script như
  `DeThi/DapAnChinhThuc/nguon/trichDapAn.py`.

**Ôn thi kết thúc học phần (từ 15/12/2026):** người dùng ôn lại từ đầu theo `LoTrinhHoc.md` (giai đoạn A–I, cột "Luyện" trỏ
tới bài luyện của từng bài). Khi người dùng ôn bài, đọc file đó để biết đang ở bài nào; ôn theo phần "Cách ôn" trong file
(tóm tắt → làm bài → chữa); xong bài nào thì đổi trạng thái và ghi một dòng vào Nhật ký. Lộ trình "học lại từ đầu"
16/10–08/12/2026 cũ nằm trong lịch sử git (commit `12928e9`).

Khi thêm file mới: đặt đúng thư mục theo quy ước trong `README.md` và cập nhật cây thư mục ở đó. File mới là đề, bài tập,
câu hỏi hay lời giải thì thêm cả dòng vào `DeThi/NGUON_PRDP.md`.

**Khi người dùng nhờ tạo đề luyện / đề thi thử:** đọc `DeThi/NGUON_PRDP.md` trước (danh mục mọi nguồn đề trong repo, mức tin
cậy lời giải, giai đoạn, chỗ còn thiếu đề). Sau đó đọc `DeThi/HUONG_DAN_RA_DE.md`, xem vài câu mẫu trong
`DeThi/NganHang_Test2_RA.md` (đề RA), `DeThi/NganHang_Test1_EER.md` (đề ánh xạ ER), `DeThi/NganHang_Test3_FD.md`
(đề phụ thuộc hàm) hoặc `DeThi/NganHang_GiuaKy_MaDe104.md` (đề giữa kỳ trên giấy, mục 8 của hướng dẫn), rồi ra đề đúng
phong cách đó. Đề trắc nghiệm theo thứ bậc ở mục 1 `NGUON_PRDP.md`: phần lớn câu lấy từ Phần A đề giữa kỳ và hai bộ trắc
nghiệm của trường (`DeThi/TracNghiemTruong/`); Test 1–3 để bổ sung khi ôn riêng một chương. Đề kiểu giữa kỳ: thêm mục mới vào `DeThi/DeLuyen_GiuaKy/nguon/cacDe.py` (mã tiếp theo: 211) rồi chạy
`build.sh`. Đề trắc nghiệm tổng hợp cuối kỳ: thêm câu vào `DeThi/DeLuyen_CuoiKy/nguon/` và mã đề vào `congThuc.py` (mã tiếp
theo: 311) rồi chạy `build.sh --mariadb`. **Đề luyện viết SQL:** đọc `BaiTap/SQL_DBLab/PhanLoai_SQL.md` (71 bài xếp theo phần G/H/I và độ khó, mục "Khi ra
đề luyện SQL"), chọn dạng theo phần đang ôn, viết đề mới theo văn `BaiTap/SQL_DBLab/DeLuyen_VanDeThi.md`, chạy thử lời giải
trên MariaDB trước khi đưa. Ưu tiên dạng bài của "ATTT - Final test" (đánh dấu ⭐), bài cuối cô cho luyện, sát đề cuối kỳ nhất.
DB-Lab có **hai trình SQL**: mỗi câu có "CSDL mặc định" là MySQL hoặc SQL Server, đổi được bằng menu "Trình SQL". Đề luyện
ghi rõ trình của từng câu. Lời giải viết bản MySQL (chạy thử được trên MariaDB); chỗ cú pháp hai trình khác nhau (`LIMIT`/`TOP`,
`UPDATE ... JOIN`/`UPDATE ... FROM`, `IFNULL`/`ISNULL`) thì kèm bản SQL Server và ghi là chưa chạy thử.
Thêm bài SQL mới vào repo thì thêm dòng tương ứng vào `PhanLoai_SQL.md`.
