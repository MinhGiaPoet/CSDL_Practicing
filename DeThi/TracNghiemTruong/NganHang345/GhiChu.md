# Ngân hàng đề thi trắc nghiệm CSDL của Học viện, 345 câu

File `NganHangDeThi_CSDL_DHTX_345cau.pdf`, bạn gửi 16/12/2026. Trùng từng byte với file cùng tên trong repo công khai
[huyinit/CSDL-PTIT](https://github.com/huyinit/CSDL-PTIT) của anh chị khóa trước.

README của repo đó có playlist YouTube "chữa đề trắc nghiệm":
https://www.youtube.com/playlist?list=PLDYXQL9eThN61EOY9KL8rr4lZlSseAtQx. Claude không mở được YouTube nên chưa biết playlist
chữa bộ nào. Nếu nó chữa bộ 345 câu này thì đó là nguồn đáp án duy nhất có sẵn.

Cùng với bộ 250 câu (`../TracNghiem250/`), đây là trắc nghiệm của trường duy nhất tìm được. Chưa tìm thấy đề trắc nghiệm
cuối kỳ của các khóa trước. Hai bộ này trải khắp chương trình, nên xếp **hàng đầu** cùng Phần A đề giữa kỳ của cô. Test 1–3
trên DB-Lab chủ yếu để luyện theo chương (xem đầu mục 1 `DeThi/NGUON_PRDP.md`).

**Lưu ý khi dùng**
- **Không có đáp án.** Bạn chọn để nguyên, không chép lại. Khi ra đề từ bộ này thì Claude tự giải và ghi mức [C] (xem
  `DeThi/NGUON_PRDP.md`). Câu "đúng nhất" có phương án gần nghĩa thì nói rõ là mơ hồ.
- **Chữ trích từ PDF mất ký hiệu** (→, ⊆, ∈, π, σ, ∪). Khi chép một câu phải xem ảnh trang PDF, không dùng bản chữ.
- **Thuật ngữ của chương trình cũ:**
  - Ω (tập thuộc tính) = R;
  - khóa dự bị = khóa ứng viên;
  - phép tách = phân rã;
  - phủ tối tiểu = phủ tối thiểu.

  Khi ra đề thì đổi sang thuật ngữ trong slide của cô. Bảng đầy đủ ở
  `TaiLieuThamKhao/ChuongTrinhCu/GhiChu_ChuongTrinhCu.md`.
- **Có phần slide mới không dạy:** mô hình phân cấp/mạng, tối ưu hóa truy vấn, an toàn và GRANT/REVOKE. Các câu này ghi
  "ngoài chương trình" trong bảng dưới. Chỉ ôn lướt, trừ khi cô nhắc.

## Thông tin chung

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
