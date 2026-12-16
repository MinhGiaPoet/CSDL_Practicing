# Tài liệu chương trình cũ (tham khảo khi ôn cuối kỳ)

Bạn gửi ngày 16/12/2026. Thư mục gồm:
- **Giáo trình** của Học viện (2006).
- **Ngân hàng đề thi trắc nghiệm** (2007).
- **12 slide** của khóa trước, chép từ repo công khai [huyinit/CSDL-PTIT](https://github.com/huyinit/CSDL-PTIT) (commit
  `c1187b9`). Repo này được nhiều anh chị học chương trình cũ đánh giá cao để ôn cuối kỳ.

Hai PDF bạn gửi trùng từng byte với hai file cùng tên trong repo đó. Hai file "giáo trình" bạn gửi cũng trùng nhau, nên chỉ
lưu một bản.

README của repo khóa trước có playlist YouTube "chữa đề trắc nghiệm":
https://www.youtube.com/playlist?list=PLDYXQL9eThN61EOY9KL8rr4lZlSseAtQx. Claude không mở được YouTube nên chưa biết playlist
chữa bộ đề nào. Nếu nó chữa bộ 345 câu dưới đây thì đó là nguồn đáp án duy nhất có sẵn.

## Dùng thế nào cho đúng

Khóa bạn là khóa đầu học **chương trình đổi mới** (slide cô Đỗ Thanh Hà trong `BaiGiang/`). Tài liệu ở đây thuộc chương trình cũ,
nên chỉ dùng để luyện thêm. Không coi đây là phạm vi đề.

- **Phần trùng chương trình mới:**
  - khái niệm CSDL, kiến trúc 3 mức, DBMS;
  - ER và ánh xạ sang quan hệ;
  - đại số quan hệ;
  - phụ thuộc hàm, bao đóng, khóa, phủ tối thiểu;
  - phân rã, 1NF–3NF, BCNF;
  - SQL (DDL, SELECT, GROUP BY/HAVING).

  Một số slide mới của cô dựng lại từ bộ slide cũ. Ví dụ câu hỏi "vì sao không dùng liên kết hai ngôi giữa MANAGER và EMPLOYEE"
  (slide cũ 05 tr.39, slide mới 04 tr.43–44) và bài ánh xạ lớp cha/lớp con có card (slide cũ 06 tr.51, slide mới 05 tr.57).
- **Phần ngoài chương trình mới** (bỏ qua khi ôn, trừ khi cô nhắc):
  - mô hình phân cấp và mô hình mạng (slide mới chỉ lướt ở A3);
  - tổ chức lưu trữ (băm, B-cây), Client–Server;
  - tối ưu hóa truy vấn (giáo trình chương 6);
  - an toàn dữ liệu, GRANT/REVOKE (giáo trình chương 7).
- **Thuật ngữ khác slide mới:**

  | Chương trình cũ | Slide mới |
  |---|---|
  | Ω (tập thuộc tính) | R |
  | khóa dự bị | khóa ứng viên |
  | phép tách | phân rã |
  | phủ tối tiểu | phủ tối thiểu |
  | phụ thuộc đầy đủ / không đầy đủ | phụ thuộc bộ phận |
  | thuộc tính dư thừa, phản khóa, định thuộc | (slide mới không dùng) |
  | "suy dẫn logic" | suy diễn |

  Ký hiệu RA cũng khác chút ít, ví dụ chiếu viết `R[X]`.
- **Không có đáp án.** Cả ngân hàng đề lẫn giáo trình đều không có. Câu nào cần đáp án thì Claude giải và ghi mức [C] (xem
  `DeThi/NGUON_PRDP.md`).
  - Nhiều câu lý thuyết hỏi "đúng nhất" và có phương án gần nghĩa, nên có thể mơ hồ.
  - Câu nào mơ hồ thì nói rõ, đừng dùng làm câu chấm điểm.
- **Chữ trích từ PDF bị mất ký hiệu** (→, ⊆, ∈, π, σ, ∪). Khi chép một câu phải xem ảnh trang PDF, không dùng bản chữ.

## 1. Ngân hàng đề thi trắc nghiệm: `NganHangDeThi_CSDL_DHTX_345cau.pdf`

Thông tin chung:
- Bản gốc là "Ngân hàng đề thi môn Cơ sở dữ liệu, dùng cho hệ ĐHTX", bản công bố cho sinh viên, 2007.
- Ngành CNTT dùng cả bộ; ngành ĐTVT dùng câu 1–323.
- 44 trang, **345 câu** đánh số 1–345 (tên file khóa trước ghi 350). Mỗi câu có 4 phương án a–d, không có đáp án.

Bộ đề đi **ba lượt theo đúng thứ tự chương** (hỏi thẳng, rồi "khẳng định đúng nhất", rồi điền khuyết), cuối cùng là phần bài
tính toán:

| Câu | Dạng | Nội dung | Giai đoạn (lộ trình mới) |
|---|---|---|---|
| 1–30 | Hỏi thẳng | CSDL, ưu điểm, kiến trúc 3 mức, ánh xạ giữa các mức, DBMS, người quản trị, Client–Server, mô hình dữ liệu | A |
| 31–44 | | Mô hình phân cấp, mô hình mạng | A3 (ngoài trọng tâm) |
| 45–51 | | Mô hình quan hệ, ngôn ngữ thao tác dữ liệu | C1, D |
| 52–54 | | Mô hình thực thể–liên kết | B |
| 55–94 | | Quan hệ, FD, Armstrong, FD đầy đủ, bao đóng, khóa, phép tách | E, F1 |
| 95–109 | | Chuẩn hóa 1NF, 2NF, 3NF | F2–F3 |
| 110–127 | | Phép toán đại số quan hệ, phép chia, biểu thức quan hệ | D |
| 128–137 | | SQL: DDL/DML, thứ tự mệnh đề SELECT, GROUP BY … HAVING | G, H |
| 138–145 | | Tối ưu hóa truy vấn | ngoài chương trình |
| 146–156 | | An toàn dữ liệu, GRANT/REVOKE | ngoài chương trình |
| 157–170 | "Khẳng định đúng nhất" | Chương 1–2 (câu 161 về an toàn) | A |
| 171–177 | | Định nghĩa các phép toán RA | D |
| 178–179 | | Mô hình thực thể–liên kết | B |
| 180–207 | | Quan hệ, FD, Armstrong, bao đóng, tập tương đương, thuộc tính dư thừa, khóa (205, 206 phải tính khóa) | E |
| 208–227 | | Phép tách, chuẩn hóa (227 phải tìm khóa, xét 3NF) | F |
| 228 | | CREATE TABLE | D1 |
| 229–237 | | UNION, giao, trừ; SELECT–FROM–WHERE; GROUP BY | D, G, H |
| 238–242 | | Tối ưu hóa truy vấn | ngoài chương trình |
| 243–247 | | An toàn, thu hồi quyền | ngoài chương trình |
| 248–264 | Điền khuyết | Chương 1–2 | A |
| 265–272 | | Quan hệ, ngôn ngữ quan hệ | C1, D |
| 273–284 | | FD, bao đóng, tập tương đương, khóa | E |
| 285–296 | | Phép tách, chuẩn hóa | F |
| 297–304 | | Phép toán RA, cây phép toán | D |
| 305–307 | | SQL, GROUP BY, HAVING | G, H |
| 308–314 | | Tối ưu hóa truy vấn | ngoài chương trình |
| 315–323 | | An toàn, toàn vẹn, cấp và thu hồi quyền | ngoài chương trình (316 về toàn vẹn: I8) |
| 324–331 | Bài tính (chỉ ngành CNTT) | Suy diễn FD, bao đóng, thuộc tính dư thừa, khóa | E |
| 332–345 | | Đổi SQL ↔ RA; chọn câu truy vấn đúng trên quan hệ thuê bao, khách hàng, báo | D, G, H |

Ranh giới bảng do Claude xếp theo nội dung câu. Vài câu nằm sát ranh giới có thể thuộc phần bên cạnh.

## 2. Giáo trình: `GiaoTrinh_CSDL_PhamTheQue_2006.pdf`

"Cơ sở dữ liệu" của TS. Phạm Thế Quế, Học viện CNBCVT, 2006, dùng cho hệ đào tạo từ xa. File có 223 trang.

**Chương 4 và 5 bị in lặp hai lần**, bản sau chỉ khác số hình: chương 4 ở tr.78–99 và tr.100–121, chương 5 ở tr.122–153 và
tr.154–185. Chỉ cần đọc bản đầu.

Mỗi chương kết thúc bằng "Câu hỏi trắc nghiệm" (không có đáp án) và "Câu hỏi & bài tập". Số trang dưới đây là số trang PDF.

| Chương | Trang | Trắc nghiệm | Bài tập | Giai đoạn |
|---|---|---|---|---|
| 1. Khái niệm cơ bản về các hệ CSDL | 4–20 | 10 câu (tr.19) | chỉ có câu hỏi tự luận (tr.20) | A |
| 2. Các mô hình CSDL (phân cấp, mạng, quan hệ, ER) | 21–43 | 12 câu (tr.40) | câu hỏi tự luận (tr.42) | A, B |
| 3. CSDL quan hệ (FD, Armstrong, bao đóng, phủ tối tiểu, khóa) | 44–77 | 15 câu (tr.69), có câu so khớp | khoảng 40 bài: chứng minh suy diễn, bao đóng, tìm khóa, phủ tối tiểu (tr.72–77) | E |
| 4. Thiết kế CSDL quan hệ (tách, 3NF, BCNF) | 78–99 | 11 câu (tr.94) | khoảng 19 bài: tách về 3NF bảo toàn phụ thuộc, về BCNF, chiếu FD, kiểm tra bảo toàn (tr.96–99) | F |
| 5. Ngôn ngữ thao tác dữ liệu (RA, SQL) | 122–153 | 11 câu (tr.148) | 3 bài lớn, khoảng 60 truy vấn RA/SQL trên các nghiệp vụ phát hành báo, … (tr.150–153) | D, G, H |
| 6. Tối ưu hóa câu hỏi | 186–202 | 12 câu (tr.199) | 3 bài tính chi phí (tr.201–202) | ngoài chương trình |
| 7. An toàn dữ liệu | 203–217 | 10 câu (tr.214) | câu hỏi tự luận (tr.216) | ngoài chương trình |

Bài tập chương 3–5 là phần đáng làm nhất: cùng dạng với Phần B, C, F đề giữa kỳ và với bài viết SQL.

## 3. Slide khóa trước: `SlideKhoaTruoc/`

Bộ slide của thầy Nguyễn Đình Hóa (PTIT), chương trình cũ. Ít bài tập; chủ yếu để đọc lại lý thuyết theo cách trình bày khác.

| File | Trang | Nội dung | Giai đoạn |
|---|---|---|---|
| `01_GioiThieuMonHoc.pdf` | 8 | Mục tiêu, tổ chức môn, cách đánh giá (chương trình cũ: chuyên cần 10%, bài tập 20%, giữa kỳ 10%, cuối kỳ 60%), bài tập lớn | — |
| `02_KhaiNiemCoBan_Phan1.pdf`, `03_KhaiNiemCoBan_Phan2.pdf` | 24, 40 | Khái niệm CSDL, DBMS, kiến trúc 3 mức | A |
| `04_MoHinhER_Phan1.pdf`, `05_MoHinhER_Phan2.pdf` | 41, 55 | Mô hình dữ liệu, ER, EER, kết hợp (05 tr.39: câu hỏi MANAGER/EMPLOYEE có trả lời) | B |
| `06_MoHinhER_Phan3_AnhXaQuanHe.pdf` | 52 | Ánh xạ ER → quan hệ, 7 bước (tr.51: bài tập ánh xạ lớp cha/lớp con) | C |
| `07_DaiSoQuanHe.pdf` | 55 | Đại số quan hệ | D |
| `08_PhuThuocHam.pdf` | 47 | Mục đích chuẩn hóa, FD, bao đóng, thuật toán tối giản tập FD (phủ tối thiểu) | E |
| `09_ChuanHoa.pdf` | 31 | Xác định khóa (ví dụ làm từng bước, tr.7), chuẩn hóa | E5, F |
| `10_SQL_DDL.pdf` | 44 | SQL: lịch sử, CREATE/ALTER TABLE, kiểu dữ liệu, ràng buộc (PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL) | D1, I6–I7 |
| `11_SQL_DML_Phan1.pdf` | 53 | INSERT, UPDATE, DELETE, SELECT – WHERE, truy vấn con với IN | G, H2, I1 |
| `12_SQL_DML_Phan2.pdf` | 21 | ORDER BY, hàm gộp, GROUP BY, HAVING, VIEW | G3, H5–H6 |

Slide 01 có số điện thoại và email của thầy (thông tin giảng viên tự công bố trên slide). Không chép thông tin này ra file khác.
