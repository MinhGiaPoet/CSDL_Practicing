# Bộ trắc nghiệm CSDL 250 câu có đáp án (trắc nghiệm của trường)

Bạn gửi link ngày 16/12/2026. Thư mục gồm:
- `TracNghiem_CSDL_250cau.pdf`: file gốc, đáp án là phương án **tô đỏ**.
- `TracNghiem250_DapAn.md`: chép lại đủ 250 câu, mỗi câu ghi giai đoạn A–I, đáp án gốc và kết quả Claude kiểm lại. **Luyện bằng
  file này**, không cần mở PDF.
- `nguon/taoNganHang.py`: trích câu và chữ đỏ từ PDF, sinh file `.md`. Kết luận kiểm đáp án nằm trong script (`KIEM`); sửa ở đó
  rồi chạy lại, đừng sửa tay file `.md`.
- `nguon/kiemFD.py`: tính lại các câu phụ thuộc hàm và dạng chuẩn bằng `DeThi/DeLuyen_GiuaKy/nguon/fd.py`.

## Nguồn

- **Lấy từ:** repo công khai [Thunga269/CSDL_PTIT](https://github.com/Thunga269/CSDL_PTIT) (commit `e30f0cd`, 29/08/2025), file
  `cau-hoi-trac-nghiem-mon-csdl_compress.pdf`, sha256 `f15bea44…d2d8a`. Repo chỉ có file này và README.
- **README của repo đó** có hai video YouTube: "Ôn thi" (https://youtu.be/cBExdZWpOHY) và "Dạng chuẩn hóa 1NF, 2NF, 3NF"
  (https://youtu.be/TKYd6gKF2Cc). Claude không mở được YouTube nên chưa biết nội dung.
- **Thông tin file PDF:** 53 trang, tạo ngày 14/01/2015 bằng LibreOffice. Người soạn không rõ (trường tác giả chỉ ghi "HK").
- **Trắc nghiệm của trường do anh chị khóa trên chia sẻ, không phải đề của cô** (bạn xác nhận 16/12/2026). Ví dụ trong đề
  dùng Tp.HCM, Vũng Tàu và cú pháp SQL Server (`TOP`, `cột = biểu thức`), khác văn đề DB-Lab của cô.
- **Không trùng** câu nào với bộ 345 câu (`../NganHang345/`).
- **Bản trên web:** cùng bộ này có trên PTIT Quizz (https://ptitquizz.web.app/practice-review/co-so-du-lieu-01, "Đề trắc
  nghiệm Cơ sở dữ liệu số 1", nhập ngày 12/08/2024). Ngày 16/12/2026 Claude tải về và so với file PDF:
  - trùng cả 250 câu, cùng thứ tự, cùng đáp án ở mọi câu (kể cả câu 185 có hai phương án trùng chữ);
  - chỉ khác vài lỗi chính tả, ví dụ "điạ" → "địa";
  - web cũng không có hình ER.

  Vì vậy bản web không thêm câu mới, và mang đúng 7 đáp án sai đã nêu dưới đây. Đây là bộ CSDL duy nhất trên trang đó;
  bộ "An toàn Web và CSDL" (170 câu) trên trang là môn khác.
- **Thiếu hình.** Bản "compress" thay mọi hình bằng ảnh 1×1, nên 14 câu cần hình ER không làm được: 4, 12, 96, 118,
  120–122, 148–153, 155.

## Đáp án tin được đến đâu

Chữ đỏ được trích tự động. Kết quả khớp ảnh trang PDF và mỗi câu có đúng một phương án đỏ. Riêng câu 185 có hai phương án đỏ
trùng chữ nhau.

Claude kiểm lại cả 250 câu. 50 câu phụ thuộc hàm và dạng chuẩn được tính lại bằng chương trình.

| Kết quả | Số câu | Câu |
|---|---|---|
| Đáp án gốc **sai** (đã ghi đáp án đúng) | 7 | 15, 45, 48, 80, 98, 191, 227 |
| Đề lỗi hoặc có hơn một phương án đúng | 8 | 72, 87, 93, 101, 112, 185, 232, 249 |
| Không kiểm được vì mất hình | 14 | xem trên |
| Đáp án gốc đúng | 221 | còn lại |

Mức tin cậy theo ký hiệu của `DeThi/NGUON_PRDP.md`:
- câu tính bằng chương trình là **[CK]**;
- các câu còn lại là **[C]**: đáp án gốc và Claude đã đối chiếu, nhưng chưa có đáp án hệ thống.

## Dùng thế nào

Chưa tìm thấy đề trắc nghiệm cuối kỳ của các khóa trước. Bộ này và bộ 345 câu là trắc nghiệm của trường duy nhất tìm được,
nên xếp **hàng đầu** cùng Phần A đề giữa kỳ của cô; Test 1–3 trên DB-Lab chủ yếu để luyện theo chương (xem đầu mục 1
`DeThi/NGUON_PRDP.md`). Bộ này có đáp án đã kiểm, nên dùng được ngay để tự chấm.

**Mạnh nhất:**
- **Phụ thuộc hàm và chuẩn hóa (E, F): 87 câu.** Gồm bao đóng, khóa, FD suy diễn được, FD dư thừa và xác định dạng chuẩn
  cao nhất. Đây là dạng giống Test 3 trên DB-Lab nhất.
- **Đọc hiểu SQL (G, H): 74 câu.** Chọn câu SQL đúng, hoặc đoán kết quả / lỗi của một câu lệnh. Bổ sung tốt cho phần viết SQL.

**Ít hoặc không có:**
- Đại số quan hệ chỉ có 9 câu, toàn câu khái niệm.
- Không có câu nào về giao dịch (I3–I5).

**Khác slide của cô:**
- **Dạng chuẩn** dùng định nghĩa cũ dựa vào *khóa chính* (câu 137, 161, 179, 180). Slide của cô định nghĩa theo *mọi khóa*
  và thuộc tính khóa. Khi hai cách cho kết quả khác nhau thì theo slide.
- **Thuật ngữ:**
  - "mối kết hợp" = liên kết (relationship);
  - "khóa dự tuyển" = khóa ứng viên;
  - "Boyee-Codd" là lỗi chính tả của Boyce-Codd;
  - "bảo toàn thông tin" = kết nối không mất mát.
- **SQL** viết theo SQL Server: `TOP`, `cột = biểu thức`. DB-Lab có cả trình MySQL lẫn SQL Server (mỗi câu một trình mặc
  định), nên cú pháp này vẫn dùng được; khi ra đề thì ghi rõ trình. Câu nào chỉ đúng trên một trình (ví dụ câu 28 dùng `TOP`)
  mà đề lại cho trình kia thì sửa đề.
- **Câu ngoài chương trình mới:** câu 16 và 157 (phân quyền, mật khẩu).

**Khi tạo đề từ bộ này:**
- bỏ các câu ⚠ và 🖼, hoặc sửa đề cho chặt;
- với câu ❌ thì dùng đáp án đúng Claude ghi, không dùng chữ đỏ;
- nên đổi số liệu và tên thuộc tính để ra câu mới, như cách các đề trong `DeThi/` làm.

Chạy lại: `python3 nguon/taoNganHang.py` (cần `pdfplumber`) và `python3 nguon/kiemFD.py`.
