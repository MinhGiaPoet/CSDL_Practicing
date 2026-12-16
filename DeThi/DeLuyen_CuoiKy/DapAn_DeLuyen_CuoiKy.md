# Đáp án 10 đề luyện cuối kỳ (mã 301–310)

Sinh bằng `nguon/taoDe.py`; đừng sửa tay file này, sửa ngân hàng câu trong `nguon/` rồi chạy `nguon/build.sh`.

**Mức tin cậy.** Đáp án các câu phụ thuộc hàm, khóa, phủ, phân rã, dạng chuẩn do chương trình tính (`fd.py`). Câu SQL có số hàng / giá trị / kết quả cụ thể đã chạy thật trên dữ liệu trong đề (SQLite và MariaDB). Các câu lý thuyết do Claude soạn theo slide của cô (ghi số trang) hoặc viết lại từ hai bộ trắc nghiệm của trường, Phần A giữa kỳ và Test 1–3; mức [C] theo `DeThi/NGUON_PRDP.md`.

**Cách dùng.** Làm một đề trong 50 phút rồi chấm. Ghi lại các câu sai theo cột "Dạng" để biết dạng nào cần ôn lại (mô tả dạng ở bảng cuối file).

**Cách ra đề.** Mỗi đề 40 câu, mỗi giai đoạn A–I có 4 hoặc 5 câu. Mỗi giai đoạn có vài dạng **cốt lõi** (có ở mọi đề) và các dạng **xoay** chia cho ba công thức CT1, CT2, CT3. Làm liền ba đề 301–303 là đã gặp đủ 73 dạng; các đề sau dùng lại công thức cũ với câu mới (không câu nào lặp lại giữa các đề).

| Công thức | Mã đề | Dạng xoay (ngoài dạng cốt lõi) |
|---|---|---|
| CT1 | 301, 304, 307, 310 | `A-dn`, `A-dl`, `B-tt`, `B-mh`, `C-ax1`, `C-tn`, `C-axyeu`, `C-dem`, `D-giao`, `D-td`, `D-pt`, `E-dn`, `E-ptt`, `F-bt`, `F-bcnf`, `G-tt`, `G-self`, `G-doc`, `H-vh`, `H-max`, `I-cl`, `I-ht`, `I-dml` |
| CT2 | 302, 305, 308 | `A-mh`, `A-vt`, `B-yeu`, `B-ag`, `B-kh`, `C-ax1`, `C-dt`, `C-axdq`, `D-chia`, `D-dem`, `E-arm`, `E-skn`, `E-chieu`, `F-dn`, `F-3nf`, `F-bt2`, `G-dk`, `G-set`, `H-tq`, `H-tt`, `H-agg`, `I-ud`, `I-check` |
| CT3 | 303, 306, 309 | `A-un`, `A-lt`, `A-vt`, `B-tc`, `B-yeu`, `C-khoa`, `C-axisa`, `C-axyeu`, `D-rb`, `D-giao`, `D-chia`, `E-sd`, `E-ptt`, `F-dn`, `F-lt`, `F-bcnf`, `G-ob`, `G-set`, `H-from`, `H-agg`, `I-cl`, `I-ht`, `I-trunc` |

Dạng cốt lõi: `A-ktr`, `A-tp`, `B-lk`, `B-eer`, `C-axlk`, `D-bt`, `D-hieu`, `E-bd`, `E-khoa`, `F-nf`, `F-mm`, `G-null`, `G-join`, `H-in`, `H-gb`, `I-acid`, `I-fk`.

## Mã đề 301 (CT1)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | C | C | D | C | A | D | D | B | A | A |
| 11–20 | B | C | C | C | D | A | B | C | B | D |
| 21–30 | B | C | D | A | A | D | B | B | B | C |
| 31–40 | D | D | B | A | B | A | D | A | A | C |

**1. C** · `G-doc` — Phương án A thiếu điều kiện nối nên ghép mọi nhân viên lương > 1000 với phòng Kinh doanh; phương án B so mã phòng với tên phòng. *Nguồn:* TN250 (dạng chọn câu SQL đúng); slide 11 tr.33–34.

**2. C** · `G-tt` — SQL viết theo một thứ tự nhưng thực hiện theo thứ tự khác (slide 11 tr.10). *Nguồn:* slide 11 tr.10.

**3. D** · `B-lk` — Hai phía đều "nhiều" nên M:N. "Ít nhất một" là tham gia toàn bộ (lực lượng tối thiểu 1); "có thể chưa có" là tham gia một phần. *Nguồn:* TN250 câu 154, viết lại (thêm ràng buộc tham gia).

**4. C** · `I-fk` — Vi phạm kiểu (1) ở bảng tham chiếu luôn bị từ chối; chỉ kiểu (2) ở bảng được tham chiếu mới có chính sách. *Nguồn:* slide 13 tr.79–80.

**5. A** · `B-tt` — Elip nét đứt là thuộc tính dẫn xuất; tên gạch chân là thuộc tính khóa; hình thoi là liên kết. *Nguồn:* Test 1 S1_952931 (lớp đúng 100%).

**6. D** · `I-ht` — T2 đọc dữ liệu chưa COMMIT; giá trị 900 chưa từng tồn tại thật. *Nguồn:* slide 13 tr.39.

**7. D** · `A-dn` — Năm chức năng: tạo CSDL và lược đồ; truy vấn, cập nhật; lưu trữ lượng lớn dữ liệu lâu dài; bảo mật và toàn vẹn; kiểm soát truy nhập đồng thời. Giao diện là việc của người phát triển ứng dụng. *Nguồn:* slide 01 tr.19.

**8. B** · `D-bt` — σ trên STUDENT không có cột ClubName (D2); σ đặt ngoài π khi GPA đã bị chiếu mất (D1); thiếu MEMBER thì STUDENT ⋈ CLUB không có cột chung, thành tích Đề-các (D13). *Nguồn:* Test 2 câu 1, đổi cách viết; lỗi D2, D1, D13.

**9. A** · `F-mm` — Giao {B, D}, {B, D}⁺ = {B, C, D} ⊇ BCD ⇒ không mất mát (định lý Heath). mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc. *Nguồn:* GK104 Phần C1a (cùng dạng, đổi F và phân rã).

**10. A** · `E-bd` — Từ {A, B} lần lượt dùng AB → C; C → D; D → E; BE → G ⇒ {A, B}⁺ = {A, B, C, D, E, G}. *Nguồn:* Test 3 câu 1 (dạng tính bao đóng), đổi F; bẫy quên FD vế trái hai thuộc tính.

**11. B** · `A-ktr` — Mức khái niệm trả lời câu hỏi "dữ liệu nào được lưu", tổng hợp các khung nhìn ngoài thành một cấu trúc thống nhất. Mức ngoài chỉ là một phần dữ liệu theo cách nhìn của từng nhóm người dùng; mức trong mô tả cách lưu trữ. *Nguồn:* slide 02 tr.28.

**12. C** · `I-cl` — Read Committed chỉ ngăn đọc bẩn; Repeatable Read ngăn thêm đọc không lặp lại (theo chuẩn vẫn cho phép hàng ảo); Serializable ngăn cả ba. *Nguồn:* slide 13 tr.44, 49.

**13. C** · `C-dem` — Mỗi thực thể một quan hệ, liên kết M:N thêm một bảng nối (thuộc tính Điểm nằm trong bảng nối). Nếu là 1:N thì chỉ 2 quan hệ (TN250 câu 114). *Nguồn:* TN250 câu 115, viết lại.

**14. C** · `C-axyeu` — Khóa chính quan hệ thực thể yếu = khóa của thực thể chủ (khóa ngoại) + khóa bộ phận (slide 05 tr.27). *Nguồn:* Test 1 S5_112937 (lớp đúng 97%).

**15. D** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (BE) có trong mọi khóa. Khóa ứng viên: {A, B, E}; {B, C, E}; {B, D, E}. {B, C, D, E}: siêu khóa nhưng không tối thiểu. {A, C, E}: bao đóng {A, C, D, E} ≠ R. {B, D}: bao đóng {A, B, C, D} ≠ R. *Nguồn:* Test 3 DY_000022 (lớp đúng 56%), hỏi một khóa khác.

**16. A** · `H-vh` — Truy vấn con trả về một giá trị 1200; Khoa cũng 1200 nên không lớn hơn. *Nguồn:* slide 12 tr.5 (lương cao hơn lương của Abel); slide 12 tr.25 (bài 1).

**17. B** · `H-gb` — Các nhóm P1, P2, P3 và một nhóm NULL (NV05). Khi tạo nhóm, NULL được coi như một giá trị bình thường. *Nguồn:* slide 12 tr.32, 35 (khi tạo nhóm NULL là một nhóm).

**18. C** · `C-tn` — Bậc đo theo chiều ngang (số thuộc tính), lực lượng đo theo chiều dọc (số bộ). *Nguồn:* slide 05 tr.4–6.

**19. B** · `G-join` — Inner join bỏ hàng treo: NV05 (MaPB NULL) không khớp phòng nào, phòng P4 không có nhân viên. 24 là số hàng của tích Đề-các. *Nguồn:* slide 11 tr.33–34, 37.

**20. D** · `F-bt` — Đó là dòng cuối cùng còn giữ thông tin phim này (slide 09 tr.5). *Nguồn:* slide 09 tr.5.

**21. B** · `B-eer` — Cụ thể hóa xuất phát từ một tập thực thể và tách các tập con; tổng quát hóa gộp nhiều tập thực thể có thuộc tính chung. *Nguồn:* slide 04 tr.32–34.

**22. C** · `E-ptt` — Bỏ AB → C, tính {A, B}⁺ theo phần còn lại được {A, B, C, D, E} ⊇ {C} nên nó dư thừa. Bỏ một trong các phụ thuộc còn lại thì không suy ra lại được. *Nguồn:* Test 3 DO_000013 (lớp đúng 60%).

**23. D** · `I-dml` — DDL: CREATE, ALTER, DROP, TRUNCATE; DML: SELECT, INSERT, UPDATE, DELETE; DCL: GRANT, REVOKE; TCL: COMMIT, ROLLBACK, SAVEPOINT. *Nguồn:* slide 13 tr.5–6, 59.

**24. A** · `A-tp` — Siêu dữ liệu mô tả cấu trúc và ý nghĩa dữ liệu; nó nằm trong từ điển dữ liệu (data dictionary). *Nguồn:* slide 02 tr.4.

**25. A** · `C-ax1` — Chỉ các thành phần đơn được đưa vào quan hệ; tên thuộc tính phức hợp biến mất. Gộp vào một chuỗi vi phạm giá trị nguyên tố. *Nguồn:* Test 1 ERD LY THUYET_550016 (lớp đúng 100%); slide 05 tr.25.

**26. D** · `E-dn` — A = 1 luôn đi với B = x. B = x đi với A = 1 và A = 3; A = 1 đi với C = p và C = q; C = p đi với B = x và B = y: một cặp bộ phản ví dụ là đủ bác bỏ. *Nguồn:* slide 08 tr.13–15 (kiểm tra FD trên bảng phim).

**27. B** · `F-nf` — Khóa: {A}; thuộc tính khóa: A. Không có phụ thuộc bộ phận; B → C có vế trái không là siêu khóa, vế phải không khóa (bắc cầu) ⇒ đạt 2NF, không đạt 3NF. *Nguồn:* GK104 câu A5.

**28. B** · `D-pt` — Chỉ các phép tập hợp ∪, ∩, − cần khả hợp. *Nguồn:* TN250 câu 198, viết lại; slide 06 tr.25–28.

**29. B** · `D-hieu` — "Tất cả" phải lấy từ bảng gốc STUDENT (D7: lấy từ ENROLL bỏ sót sinh viên chưa đăng ký gì); phép hiệu đảo chiều luôn rỗng (D6); có đăng ký kỳ khác không có nghĩa là không đăng ký Spring. *Nguồn:* Test 2 câu 2, 3 (lỗi D6, D7).

**30. C** · `G-null` — Với NV03 (Luong NULL) cả hai vế là UNKNOWN, U OR U = UNKNOWN, WHERE chỉ giữ hàng TRUE. Luật "p ∨ ¬p luôn đúng" không còn đúng trong SQL. *Nguồn:* slide 11 tr.25 (câu hỏi "length <= 120 OR length > 120").

**31. D** · `A-dl` — Việc thêm tiêu đề cột, đơn vị đo chính là bổ sung siêu dữ liệu; nhờ đó dữ liệu thô trở thành thông tin hỗ trợ ra quyết định. *Nguồn:* TN250 câu 209, viết lại; slide 02 tr.9–10.

**32. D** · `C-axlk` — 1:N: khóa ngoại và thuộc tính của liên kết đặt ở phía N; nhân viên tham gia toàn bộ nên DeptID NOT NULL. Không cần bảng mới (slide 05 tr.28). *Nguồn:* Test 1 DM_000026 (lớp đúng 92%), viết lại bằng lời.

**33. B** · `I-acid` — "Tất cả hoặc không gì": giao dịch chưa COMMIT thì mọi lệnh đã chạy của nó bị hoàn tác, CSDL không bao giờ bị quan sát ở trạng thái dở dang. *Nguồn:* slide 13 tr.26–28, 31.

**34. A** · `B-mh` — "Cấu trúc tạo ra vật chứa, thao tác xử lý nội dung, ràng buộc bảo vệ tính đúng đắn." Thực thể, thuộc tính, liên kết là ba thành phần của mô hình ER. *Nguồn:* slide 03 tr.3–4.

**35. B** · `D-td` — σ phân phối qua ∪. π không phân phối qua − và ∩: hai bộ khác nhau có thể trùng phần A (ví dụ R = {(1,x)}, S = {(1,y)}: π_A(R − S) = {1} nhưng π_A(R) − π_A(S) = ∅). *Nguồn:* Test 2 câu 32, 5 (tính chất RA).

**36. A** · `D-giao` — ∧ trên cùng một cột luôn rỗng (D3); ∪ và ∨ cho người học ít nhất một trong hai. *Nguồn:* Test 2 câu 15 (lỗi D3, D5).

**37. D** · `G-self` — Không có điều kiện nối: mỗi phòng (4) ghép với mọi dự án (3). *Nguồn:* slide 11 tr.31 (tích Đề-các).

**38. A** · `H-max` — Với mỗi đơn, so với đơn lớn nhất của chính khách hàng đó: K1 → D1, K2 → D3, K3 → D6 (D4 có TongTien NULL), K6 → D7. *Nguồn:* slide 12 tr.26 (bài 2).

**39. A** · `H-in` — Truy vấn con chứa NULL nên với mọi MaNV không có trong danh sách, NOT IN cho UNKNOWN (¬(F ∨ … ∨ U) = U). Kết quả rỗng dù dữ liệu bình thường. *Nguồn:* slide 12 tr.12; slide 11 tr.26 (NOT IN gặp NULL).

**40. C** · `F-bcnf` — Phần giao là X và X → R1, nên phân rã luôn không mất mát. Phương án A có giao rỗng nên mất mát. *Nguồn:* slide 09 tr.11; slide 10 tr.35–36.

## Mã đề 302 (CT2)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | D | B | B | B | A | B | D | A | C | B |
| 11–20 | B | D | A | C | B | A | A | D | B | D |
| 21–30 | D | C | C | A | A | C | D | C | C | B |
| 31–40 | D | C | D | A | D | C | A | B | A | C |

**1. D** · `D-hieu` — Đảo chiều hiệu (D6); ∩ thay − cho ra môn đã có người đăng ký (D5); lấy "tất cả" từ bảng kết nên luôn rỗng (D7). *Nguồn:* Test 2 câu 47 (lỗi D7), câu 57 (lỗi D6).

**2. B** · `D-bt` — Ngành của sinh viên là Major (không phải Dept của môn); ENROLL không có Major; σ ngoài π khi Semester đã mất. *Nguồn:* Test 2 câu 53 (lỗi Dept thay Major); lỗi D9, D2, D1.

**3. B** · `E-arm` — Quy tắc tách chỉ áp dụng cho vế phải; không có quy tắc tương ứng cho vế trái (slide 08 tr.17 gọi đây là lỗi phổ biến nhất). Ba phương án còn lại là bắc cầu, tách, tăng cường. *Nguồn:* GK104 câu A6; nganHangA fd1; slide 08 tr.17.

**4. B** · `G-null` — NV03, NV04 (P2) và NV06 (P3). NV05 có MaPB NULL: NULL <> 'P1' là UNKNOWN nên bị loại. *Nguồn:* slide 11 tr.23–24.

**5. A** · `H-tq` — Trung bình riêng từng phòng: P1 = 1350, P2 = 2000 (NULL bị bỏ qua), P3 = 1200. Hà có MaPB NULL nên N2.MaPB = NULL không khớp dòng nào, AVG là NULL và Hà bị loại. *Nguồn:* slide 12 tr.17.

**6. B** · `C-dt` — Về lý thuyết thứ tự bộ và thứ tự thuộc tính đều không quan trọng (slide 05 tr.9). *Nguồn:* slide 05 tr.9.

**7. D** · `F-mm` — Giao {A}, {A}⁺ = {A, B, C} ⊇ ABC ⇒ không mất mát (định lý Heath). R1(A, B, C), R2(C, D, E): giao {C}, {C}⁺ = {C} không chứa trọn lược đồ con nào ⇒ mất mát. R1(A, B), R2(B, C, D, E): giao {B}, {B}⁺ = {B, C} không chứa trọn lược đồ con nào ⇒ mất mát. R1(A, B, D), R2(C, E): giao rỗng ⇒ mất mát. *Nguồn:* nganHangA d2 (định lý Heath), Claude soạn.

**8. A** · `C-axlk` — 1:1: đặt khóa ngoại ở phía tham gia toàn bộ (PASSPORT) để không bao giờ NULL, kèm UNIQUE để giữ tỉ lệ 1:1. Thiếu UNIQUE thì thành 1:N. Phương án đặt ở CITIZEN là phương án sai lớp hay chọn. *Nguồn:* Test 1 DO_000029 (lớp đúng 97%) và ERD MAPPING_719370 (lớp đúng 72%).

**9. C** · `H-in` — NOT EXISTS chỉ đếm dòng nên không bị NULL làm hỏng: NV02, NV03, NV05, NV06 không là người quản lý của ai. *Nguồn:* slide 12 tr.12, 27 (dùng NOT EXISTS thay NOT IN).

**10. B** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (C) có trong mọi khóa. Khóa ứng viên: {A, C}; {B, C}. *Nguồn:* Test 3 DN_000021 (lớp đúng 89%).

**11. B** · `I-fk` — CASCADE xóa lan hai lượt tham gia của NV01 (DA1, DA2); còn 4 dòng. *Nguồn:* slide 13 tr.81–82.

**12. D** · `B-eer` — Ràng buộc thứ hai: một thực thể mức cao thuộc nhiều nhất một tập mức thấp. Ký pháp: ghi chữ disjoint cạnh tam giác ISA. *Nguồn:* slide 04 tr.37.

**13. A** · `D-chia` — Phải chiếu ENROLL về (SID, CID) trước khi chia, nếu không thương còn chứa Semester, Grade. Phương án D là "ít nhất một môn"; phương án C chia ngược. *Nguồn:* GK104 Phần E5 (câu "mọi" → ÷); file 07 phần B.

**14. C** · `B-kh` — M:N → khóa = hợp khóa chính của hai tập thực thể; thuộc tính riêng không vào khóa (GK104 câu A1 cùng ý). *Nguồn:* slide 04 tr.6–7.

**15. B** · `I-acid` — Nhờ vậy COMMIT nhanh; khi khởi động lại sau sự cố, hệ quản trị đọc nhật ký để làm lại (redo) phần đã COMMIT. *Nguồn:* slide 13 tr.36, 56.

**16. A** · `A-tp` — Bộ quản lý tệp chỉ định vị và lấy các khối trên đĩa; bộ quản lý vùng đệm giữ các trang trong buffer pool và quyết định trang nào bị thay. *Nguồn:* slide 02 tr.5; slide 01 tr.38.

**17. A** · `G-dk` — BETWEEN gồm cả hai đầu mút; IN chỉ đúng hai giá trị; > và < bỏ hai đầu; OR thì gần như mọi đơn đều thỏa. *Nguồn:* TN250 câu 1, viết lại trên dữ liệu.

**18. D** · `B-lk` — Slide 03 tr.29: sự tham gia của E là đầy đủ (total) nếu mọi thực thể của E tham gia ít nhất một liên kết. Phương án "Y" là phương án sai lớp hay chọn. *Nguồn:* Test 1 ERD_607489 (lớp đúng 94%).

**19. B** · `B-ag` — Gộp bốn ngôi làm mất các bộ ba không có quản lý; liên kết hai ngôi không nói được quản lý trong công việc nào ở chi nhánh nào. Kết hợp giữ được cả hai. *Nguồn:* slide 04 tr.41–47.

**20. D** · `A-ktr` — Mỗi nhóm người dùng có một khung nhìn (lược đồ ngoài) riêng; lược đồ khái niệm và lược đồ trong là duy nhất cho toàn hệ thống. *Nguồn:* slide 02 tr.32; NH345 câu 253.

**21. D** · `E-bd` — Từ {B, C} lần lượt dùng C → A; A → D ⇒ {B, C}⁺ = {A, B, C, D}. *Nguồn:* Test 3 câu 2, đổi tập cần tính bao đóng.

**22. C** · `F-nf` — Khóa: {A, B}; {A, C}; thuộc tính khóa: ABC. C → B: vế trái không là siêu khóa nhưng vế phải là thuộc tính khóa ⇒ đạt 3NF, không đạt BCNF. *Nguồn:* nganHangA n3; slide 09 tr.29–31.

**23. C** · `E-chieu` — π_S(F) lấy từ F⁺: ví dụ F = {A → B, B → C}, chiếu lên AC được A → C (đi vòng qua B đã bị loại). *Nguồn:* GK104 câu A11; nganHangA fd6; slide 08 tr.43.

**24. A** · `A-vt` — DA quản lý dữ liệu như tài sản của tổ chức ("dữ liệu là gì"); DBA lo phần kỹ thuật ("lưu trữ và vận hành thế nào"). *Nguồn:* slide 02 tr.15.

**25. A** · `E-skn` — Không FD nào suy ra được thuộc tính không nằm ở vế phải nào. Thuộc tính chỉ ở vế phải không thuộc khóa nào; ở cả hai vế thì tùy (ví dụ AC, P của People có ở vế trái nhưng không thuộc khóa). *Nguồn:* GK104 câu A12; nganHangA k2, k3; slide 08 tr.26, 43.

**26. C** · `G-join` — P1 hai nhân viên, P2 hai, P3 một, P4 không có ai nên giữ một hàng với MaNV NULL. NV05 không xuất hiện vì là hàng treo của bảng bên phải. *Nguồn:* slide 11 tr.37–38.

**27. D** · `C-ax1` — Một nhân viên có nhiều số (EID một mình không đủ) và một số có thể dùng chung (Phone một mình không đủ) nên khóa là (EID, Phone). *Nguồn:* Test 1 ERD_468274 (lớp đúng 100%); slide 05 tr.26.

**28. C** · `I-ud` — DELETE * chỉ có trong MS Access. Thói quen an toàn: chạy SELECT với đúng WHERE đó trước, hoặc đặt trong giao dịch. *Nguồn:* TN250 câu 130, 219; slide 13 tr.12–15.

**29. C** · `H-gb` — SV1 (2 môn), SV2 (2 môn, kể cả môn chưa có điểm vì COUNT(*) đếm dòng), SV3 (3 môn). *Nguồn:* slide 12 tr.37.

**30. B** · `D-dem` — Kết theo B: hai bộ B = x của R ghép với (x, 10); bộ B = y ghép với (y, 20); bộ B = z không có cặp. 12 là số bộ của R × S. *Nguồn:* Claude soạn theo slide 06 tr.33–34.

**31. D** · `B-yeu` — PAYMENT là thực thể yếu, khóa bộ phận payment-number; khóa chính = khóa của thực thể định danh LOAN ∪ khóa bộ phận. *Nguồn:* slide 04 tr.25–28.

**32. C** · `F-3nf` — Phủ tối thiểu: {A → B, B → C}; khóa: {A, D}. Hai lược đồ AB, BC chưa chứa khóa AD nên thêm lược đồ AD. *Nguồn:* Claude soạn theo slide 10 tr.39–47.

**33. D** · `F-dn` — Thiếu B ↛ A thì quan hệ có hai khóa K1, K2 sẽ bị coi nhầm là có bắc cầu K1 → K2 → thuộc tính không khóa; thiếu C ∉ A ∪ B thì A → B, B → B cũng thành "bắc cầu". *Nguồn:* GK104 câu A3; nganHangA fd5; slide 09 tr.25.

**34. A** · `A-mh` — Bảng ở slide 01 tr.21: thập niên 1960–1970, mô hình phân cấp và mạng, ví dụ IMS, IDS, IDMS. *Nguồn:* slide 01 tr.21, 24–25.

**35. D** · `C-axdq` — Khóa ngoại đệ quy gần như luôn phải cho phép NULL: người đầu tiên không có ai giới thiệu, NOT NULL sẽ không chèn được bộ đầu (slide 05 tr.37). Cần đặt tên khác CustID. *Nguồn:* Test 1 DM_000030 (lớp đúng 97%); slide 05 tr.37.

**36. C** · `G-set` — CSDL: SV1, SV2, SV3; MMT: SV1, SV3, SV4. UNION khử trùng còn 4; UNION ALL mới ra 6. *Nguồn:* slide 11 tr.43–44.

**37. A** · `F-bt2` — R1(A, B), R2(B, C), R3(C, D): mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc. R1(A, B), R2(A, C), R3(A, D): mất B → C ⇒ không bảo toàn phụ thuộc. R1(A, B, D), R2(C, D): mất B → C ⇒ không bảo toàn phụ thuộc. R1(A, C), R2(B, D), R3(C, D): mất A → B ⇒ không bảo toàn phụ thuộc. *Nguồn:* Claude soạn theo slide 09 tr.10–12.

**38. B** · `I-check` — CHECK chỉ chặn bộ làm điều kiện chắc chắn SAI. Muốn cấm NULL phải thêm NOT NULL. *Nguồn:* slide 13 tr.65, 67.

**39. A** · `H-tt` — Từ sơ đồ này suy ra: không dùng bí danh của SELECT trong WHERE và HAVING; không đặt hàm tổng hợp trong WHERE. *Nguồn:* slide 12 tr.38.

**40. C** · `H-agg` — COUNT(*) đếm mọi dòng; COUNT(Luong) bỏ NULL của NV03; COUNT(DISTINCT Luong) đếm 1500, 1200, 2000, 900. *Nguồn:* slide 12 tr.29–30.

## Mã đề 303 (CT3)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | D | C | C | B | D | A | A | A | D | B |
| 11–20 | B | A | C | B | D | B | B | A | B | C |
| 21–30 | D | A | D | A | B | A | C | C | D | C |
| 31–40 | B | A | D | C | C | D | C | D | B | A |

**1. D** · `I-fk` — SET NULL phù hợp khi bộ con vẫn có nghĩa dù mất liên kết (nhân viên mất phòng ban). *Nguồn:* slide 13 tr.81.

**2. C** · `B-tc` — Phương án A là trường hợp nên giữ điện thoại là thuộc tính. *Nguồn:* slide 04 tr.21–22.

**3. C** · `G-ob` — Thứ tự: NV04 (2000), NV01 (1500), rồi hai người cùng 1200 xếp theo tên: Bình (NV02) trước Khoa (NV06), cuối cùng NV05 (900). *Nguồn:* slide 11 tr.27.

**4. B** · `G-join` — Mẫu "LEFT JOIN … WHERE khóa bên phải IS NULL" tìm các phòng không có nhân viên nào. *Nguồn:* slide 11 tr.37–38 (hàng treo).

**5. D** · `C-axisa` — Một cột phân biệt Type chỉ dùng được khi các lớp con rời nhau; chỉ có bảng lớp con thì lặp dữ liệu người vừa học vừa dạy. Đây là cách A ở slide 05 tr.45: khóa lớp con vừa là PK vừa là FK về lớp cha. *Nguồn:* Test 1 DH_000028 (lớp đúng 81%).

**6. A** · `G-null` — So sánh "= NULL" luôn cho UNKNOWN, kể cả khi MaQL là NULL. Phải viết MaQL IS NULL (được 2 hàng: NV01, NV04). *Nguồn:* slide 11 tr.23; slide 13 tr.63.

**7. A** · `F-nf` — Khóa: {A, B}; thuộc tính khóa: AB. D không khóa phụ thuộc vào {B}, một phần của khóa ⇒ phụ thuộc bộ phận, không đạt 2NF. *Nguồn:* nganHangA n4.

**8. A** · `E-sd` — {A}⁺ = {A, B, C, D, E} nên A → E suy ra được; {D}⁺ = {D} nên D → A không suy ra được; {C}⁺ = {C, D} nên C → E không suy ra được; {B}⁺ = {B, C, D} nên B → E không suy ra được. *Nguồn:* Test 3 DE_000013 (lớp đúng 89%), đổi F.

**9. D** · `D-bt` — Lỗi lần lượt: đảo σ và π (D1, lỗi lớp chọn nhiều nhất ở câu gốc); đặt điều kiện vào π (D14); thiếu bảng TEACH (D13). *Nguồn:* Test 2 câu 10 (lớp đúng 47%, câu sai nhiều thứ hai).

**10. B** · `F-mm` — Giao {A}, {A}⁺ = {A, B, C, D} ⊇ ACD ⇒ không mất mát (định lý Heath). Mất B → C ⇒ không bảo toàn phụ thuộc. *Nguồn:* Claude soạn theo slide 09 tr.7–12.

**11. B** · `B-eer` — Đường đôi là ràng buộc toàn bộ; đường đơn (mặc định) là một phần. *Nguồn:* slide 04 tr.38.

**12. A** · `H-gb` — Ba câu sai của bài 7: TenSP không nằm trong GROUP BY; WHERE chạy trước khi nhóm nên không dùng hàm tổng hợp; WHERE chưa biết bí danh GiaMoi. *Nguồn:* slide 12 tr.45 (bài 7: tìm lỗi sai).

**13. C** · `F-dn` — "Tập con thực sự": X = khóa thì là phụ thuộc đầy đủ. Bẫy "tập con" thay "tập con thực sự" giống GK104 câu A4. *Nguồn:* slide 09 tr.21.

**14. B** · `A-ktr` — Hệ thống lưu ngày sinh DOB, không lưu tuổi; age là dữ liệu dẫn xuất mà mức ngoài tính ra. sNo mới là cột được ánh xạ từ staffNo. *Nguồn:* slide 02 tr.35–39 (ví dụ staffNo, DOB, age).

**15. D** · `D-hieu` — "CHỈ" = có đăng ký, trừ đi những ai có môn ngoài CS. Phương án C vẫn giữ người học thêm môn khoa khác; phương án B là người học cả hai loại; phương án A luôn rỗng. *Nguồn:* Test 2 câu 11 (dạng CHỈ).

**16. B** · `C-axlk` — Phía tham gia toàn bộ là SYLLABUS. Đặt ở COURSE thì cột sẽ NULL với môn chưa có đề cương (lớp chọn nhầm 9/36). Bảng nối với PK(CID, SID) không giữ được tỉ lệ 1:1. *Nguồn:* Test 1 ERD MAPPING_009348 (lớp đúng 67%, câu sai nhiều thứ hai).

**17. B** · `G-set` — SV1 và SV3 đăng ký cả hai môn. *Nguồn:* slide 11 tr.45 (INTERSECT; MySQL có từ 8.0.31).

**18. A** · `A-vt` — Slide 02 tr.15 liệt kê đúng các trách nhiệm này cho DBA. *Nguồn:* slide 02 tr.15; NH345 câu 21.

**19. B** · `I-cl` — Serializable bảo đảm khả tuần tự: kết quả chạy đồng thời tương đương một thứ tự chạy tuần tự nào đó. *Nguồn:* slide 13 tr.44, 50.

**20. C** · `A-lt` — Thể hiện (trạng thái, snapshot) là dữ liệu tại một thời điểm và thay đổi liên tục; lược đồ ít thay đổi. *Nguồn:* slide 02 tr.34.

**21. D** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (MaSV, MaMH) có trong mọi khóa. Khóa ứng viên: {MaSV, MaMH}. {MaSV, TenSV, MaMH}: siêu khóa nhưng không tối thiểu. {TenSV, MaMH, Diem}: bao đóng {TenSV, MaMH, TenMH, Diem} ≠ R. {MaSV, TenMH, Diem}: bao đóng {MaSV, TenSV, TenMH, Diem} ≠ R. *Nguồn:* Claude soạn theo slide 08 tr.23–26 (khóa trên lược đồ có nghĩa).

**22. A** · `A-tp` — Slide ghi rõ tối ưu hóa là thành phần phức tạp và quan trọng nhất của bộ xử lý truy vấn. *Nguồn:* slide 02 tr.6; slide 01 tr.39.

**23. D** · `E-ptt` — {A}⁺ = {A, D, E} đã chứa D, nên C thừa. Bỏ A: {C}⁺ = {C} không chứa D. *Nguồn:* Test 3 DM_000015 (lớp đúng 78%).

**24. A** · `D-chia` — π_A(R) × S là mọi cặp "lẽ ra phải có"; trừ R đi được các cặp còn thiếu; những a có cặp thiếu bị loại. *Nguồn:* file 07 phần D; slide 06 tr.52.

**25. B** · `I-acid` — "Ràng buộc bảo vệ những gì HQT hiểu được; giao dịch bảo vệ những gì chỉ lập trình viên hiểu được" (slide 13 tr.34). *Nguồn:* slide 13 tr.28, 32, 34.

**26. A** · `B-yeu` — Mỗi thực thể yếu phụ thuộc đúng một thực thể định danh và không tồn tại nếu thiếu nó. *Nguồn:* slide 04 tr.26.

**27. C** · `I-trunc` — TRUNCATE nhanh vì giải phóng cả trang dữ liệu, không ghi log từng bộ; mọi xử lý nghiệp vụ gắn vào trigger ON DELETE bị bỏ qua. *Nguồn:* slide 13 tr.19, 22.

**28. C** · `H-in` — SV2 (Bình, điểm ATTT là NULL nhưng vẫn có dòng đăng ký) và SV3 (Chi). Điểm NULL không ảnh hưởng vì truy vấn con chỉ lấy MaSV. *Nguồn:* slide 12 tr.10.

**29. D** · `E-bd` — Từ {A, C} lần lượt dùng A → B; C → D; AD → E; E → G ⇒ {A, C}⁺ = {A, B, C, D, E, G}. *Nguồn:* Claude soạn theo slide 08 tr.27–31.

**30. C** · `H-agg` — Môn ATTT có hai dòng: 9 và NULL. AVG bỏ qua NULL nên chia cho 1, không phải cho 2. *Nguồn:* slide 12 tr.30, 35.

**31. B** · `I-ht` — Dữ liệu đọc được đã COMMIT (hợp lệ); vấn đề là T1 không còn thấy một ảnh chụp ổn định. *Nguồn:* slide 13 tr.40.

**32. A** · `F-bcnf` — Bỏ qua FD suy diễn dễ kết luận nhầm là đạt BCNF (ví dụ A → C có được qua B nằm ngoài Ri). *Nguồn:* slide 08 tr.43; slide 10 tr.35–36.

**33. D** · `C-khoa` — Khóa chính dùng để định danh; một bộ không định danh được thì vô nghĩa. Tham chiếu là về khóa ngoại; miền là giá trị thuộc miền và nguyên tố. *Nguồn:* slide 05 tr.17.

**34. C** · `F-lt` — Mỗi lần tách theo X → Y được {X}⁺ và X ∪ (R − {X}⁺) nên luôn không mất mát; nhưng có thể làm mất FD. *Nguồn:* GK104 câu A2; nganHangA d1; slide 09 tr.11.

**35. C** · `H-from` — MySQL, SQL Server, PostgreSQL ≤ 15 bắt buộc đặt bí danh cho bảng dẫn xuất: … GROUP BY MaPB) AS g. *Nguồn:* slide 12 tr.22.

**36. D** · `D-giao` — Giao phải làm trên SID rồi kết lấy tên. Giao trên Name sai khi hai người trùng tên, mỗi người ở một câu lạc bộ. ∧ trên cùng cột luôn rỗng; ∪ là "ít nhất một". *Nguồn:* Test 2 câu 22 (lỗi D3); bẫy tên không duy nhất.

**37. C** · `B-lk` — Cùng một kiểu thực thể tham gia liên kết với hai vai trò khác nhau là liên kết đệ quy. *Nguồn:* TN250 câu 181, viết lại; slide 03 tr.22.

**38. D** · `C-axyeu` — MaNV nằm trong khóa chính nên NOT NULL; xóa nhân viên thì thân nhân của họ không còn ý nghĩa nên CASCADE. SET NULL không dùng được với cột trong khóa chính. *Nguồn:* slide 05 tr.27, 57 (câu ôn 4).

**39. B** · `D-rb` — Ràng buộc khóa ngoại: π_A(R) ⊆ π_B(S), tương đương π_A(R) − π_B(S) = ∅. Phương án C đòi mọi môn phải có người đăng ký. *Nguồn:* slide 06 tr.43–46.

**40. A** · `A-un` — Ba phương án sai đều là nhược điểm của DBMS ở slide 02 tr.21 (chi phí, rủi ro tập trung, vendor lock-in). *Nguồn:* slide 02 tr.20; NH345 câu 6.

## Mã đề 304 (CT1)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | B | B | C | C | D | A | D | B | A | C |
| 11–20 | D | C | B | D | D | B | C | D | A | B |
| 21–30 | B | D | A | C | A | D | B | A | A | C |
| 31–40 | A | A | B | C | B | A | C | C | D | D |

**1. B** · `B-tt` — Giá trị duy nhất, định danh thực thể → thuộc tính khóa. *Nguồn:* Test 1 S1_473203; TN250 câu 119.

**2. B** · `G-self` — Chỉ cặp (NV02, NV06) cùng lương 1200. Điều kiện A.MaNV < B.MaNV bỏ cặp tự ghép và giữ mỗi cặp một lần; dùng <> sẽ ra 2 hàng. *Nguồn:* slide 11 tr.42 (cặp phim cùng độ dài).

**3. C** · `C-axyeu` — Thực thể yếu của thực thể yếu: khóa chủ của nó là (SID, Term), cộng thêm khóa bộ phận NoteNo. *Nguồn:* Test 1 DT_000028 (lớp đúng 92%).

**4. C** · `C-tn` — Bảng thuật ngữ tương đương ở slide 05 tr.8: quan hệ – bảng – tệp; bộ – hàng – bản ghi; thuộc tính – cột – trường. *Nguồn:* TN250 câu 202, viết lại; slide 05 tr.8.

**5. D** · `F-nf` — Khóa: {A}; {B}; thuộc tính khóa: AB. Mọi FD có vế trái là siêu khóa ⇒ BCNF. *Nguồn:* Claude soạn; bẫy: B → A trông như vi phạm nhưng B là khóa.

**6. A** · `F-bcnf` — R1(A, B, C), R2(C, D) đúng; R1(A, B, C), R2(B, C, D): lược đồ BCD còn C → D với C không là siêu khóa; R1(A, B), R2(C, D) mất mát; R1(A, C, D), R2(B, C) mất mát. *Nguồn:* Claude soạn theo slide 10 tr.35–36.

**7. D** · `A-ktr` — Chỉ mục là cấu trúc lưu trữ, thuộc mức trong. Đổi mức trong mà lược đồ khái niệm (và các ứng dụng) không đổi là độc lập vật lý. *Nguồn:* slide 02 tr.29–33.

**8. B** · `I-ht` — Số bộ thỏa điều kiện thay đổi vì có bộ mới lọt vào; khác đọc không lặp lại (giá trị của một bộ đã có thay đổi). *Nguồn:* slide 13 tr.41.

**9. A** · `I-acid` — Lùi về điểm lưu chỉ hủy phần việc sau SP1; giao dịch vẫn mở và COMMIT ghi nhận P07. *Nguồn:* slide 13 tr.57–58.

**10. C** · `D-td` — Mệnh đề FROM hai bảng + điều kiện S.SID = E.SID là phép kết; DISTINCT ứng với π (phép chiếu khử trùng, còn SQL thì không nếu thiếu DISTINCT). Thiếu điều kiện kết là tích Đề-các. *Nguồn:* TN250 câu 99, 100, viết lại; slide 06 tr.37–39, 52.

**11. D** · `G-doc` — Thiếu DISTINCT thì Lan và Nga xuất hiện hai lần; thiếu điều kiện nối hoặc không dùng DonHang thì có cả Quân (chưa đặt đơn nào). *Nguồn:* Claude soạn theo slide 11 tr.33–34.

**12. C** · `H-max` — Môn ATTT có một điểm NULL: MAX bỏ qua NULL nên cho 9 (SV3). ">= ALL" gặp NULL không bao giờ ĐÚNG nên ra rỗng; "> ANY" cũng rỗng; hàm tổng hợp không được đặt trong WHERE. *Nguồn:* TN250 câu 2, viết lại; slide 12 tr.11.

**13. B** · `H-in` — Lương phòng P1 là 1500 và 1200; chỉ NV04 (2000) lớn hơn mọi giá trị đó. NV03 (Luong NULL) cho UNKNOWN. *Nguồn:* slide 12 tr.10.

**14. D** · `D-pt` — Tích Đề-các ghép mọi bộ của R với mọi bộ của S: bậc cộng lại (3 + 2), số bộ nhân lên (4 × 5). *Nguồn:* slide 06 tr.32.

**15. D** · `E-dn` — X → Y tầm thường khi Y ⊆ X. A → AB không tầm thường vì B ∉ {A}. *Nguồn:* slide 08 tr.17; nganHangA fd4.

**16. B** · `H-vh` — Truy vấn con vô hướng phải cho một dòng một cột; trả về nhiều dòng thì lỗi (MySQL: "Subquery returns more than 1 row"). Muốn so với tập thì dùng IN/ANY/ALL. *Nguồn:* slide 12 tr.5, 7.

**17. C** · `I-fk` — Không khai báo gì thì mặc định là từ chối; MySQL báo lỗi 1451 (Cannot delete or update a parent row). *Nguồn:* slide 13 tr.81–82; Ngân hàng SQL D2 (lỗi 1451).

**18. D** · `B-eer` — Đường đôi: toàn bộ. Không ghi disjoint: giao nhau. Đúng ví dụ ở slide 04 tr.39. *Nguồn:* slide 04 tr.39.

**19. A** · `B-lk` — Ví dụ NHÂN VIÊN – PHÒNG BAN có cả LÀM VIỆC và QUẢN LÝ; liên kết có thể có thuộc tính (Giờ của THAMGIA); vai trò bắt buộc với đệ quy, nên ghi với liên kết khác khi tên chưa đủ rõ. *Nguồn:* slide 04 tr.51; slide 03 tr.21–22.

**20. B** · `C-dem` — NHANVIEN, PHONGBAN, DUAN, NHANVIEN_KYNANG, THAMGIA. Hai liên kết 1:N chỉ thêm khóa ngoại, không thêm bảng. *Nguồn:* Claude soạn theo slide 05 tr.22–30.

**21. B** · `I-cl` — Bảng ở slide 13 tr.45. *Nguồn:* slide 13 tr.45, 48.

**22. D** · `A-dn` — Bốn thành phần ở slide 01 tr.20; phần cứng gồm các thiết bị nhớ thứ cấp lưu CSDL. *Nguồn:* slide 01 tr.20.

**23. A** · `E-ptt` — Trong AB → C, B thừa vì {A}⁺ đã chứa B (A → B) nên thay bằng A → C. Bỏ A → B thì không suy ra lại được; A → D là dư (A → C → D). *Nguồn:* Test 3 DO_000015 (lớp đúng 54%, câu sai nhiều nhất).

**24. C** · `I-dml` — Cột không được liệt kê nhận giá trị mặc định: NULL nếu không có DEFAULT và không bị NOT NULL; nếu NOT NULL mà không có DEFAULT thì lệnh bị từ chối. *Nguồn:* slide 13 tr.8, 10.

**25. A** · `C-ax1` — Slide 05 tr.24: thuộc tính dẫn xuất thường không được đưa vào. Phương án NOT NULL là phương án sai có người chọn. *Nguồn:* Test 1 ERD LY THUYET_558070 (lớp đúng 97%); slide 05 tr.24.

**26. D** · `G-null` — MaQL IS NULL: NV01, NV04; MaPB IS NULL: NV05. IS NULL luôn cho TRUE/FALSE, không bao giờ UNKNOWN. *Nguồn:* slide 11 tr.23.

**27. B** · `A-tp` — Câu SQL được kiểm tra cú pháp, dịch sang biểu thức đại số quan hệ, chọn kế hoạch rẻ nhất rồi mới chạy. *Nguồn:* slide 02 tr.6.

**28. A** · `F-bt` — Một sự kiện (thời lượng của phim) được lưu ở nhiều dòng; sửa không đồng bộ gây mâu thuẫn. *Nguồn:* slide 09 tr.5.

**29. A** · `B-mh` — Slide 03 tr.12. *Nguồn:* TN250 câu 13, viết lại; slide 03 tr.12.

**30. C** · `F-mm` — giao {C}, {C}⁺ = {C} không chứa trọn lược đồ con nào ⇒ mất mát. mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc. *Nguồn:* Claude soạn theo slide 09 tr.7–12.

**31. A** · `E-bd` — Từ {A, D} lần lượt dùng A → C ⇒ {A, D}⁺ = {A, C, D}. *Nguồn:* Claude soạn theo slide 08 tr.27–31; bẫy dùng AB → E khi chưa có B.

**32. A** · `D-giao` — Đúng một = ít nhất một trừ đi cả hai. A − B bỏ sót người chỉ học C002; phương án B bằng A ∩ B. *Nguồn:* Test 2 câu 9 (dạng ĐÚNG 1 trong 2).

**33. B** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (BD) có trong mọi khóa. Khóa ứng viên: {A, B, D}; {B, C, D}. *Nguồn:* GK104 Phần B2 (dạng đếm khóa), Claude soạn F mới; C → A tạo khóa thứ hai.

**34. C** · `D-hieu` — Sách chưa mượn không có bộ nào trong BORROW, nên không thể tìm bằng điều kiện NULL trên BORROW (D12). Phương án D (hiệu đảo chiều) và phương án A (lấy "tất cả" từ bảng kết) luôn rỗng. *Nguồn:* Claude soạn (lược đồ thư viện); lỗi D6, D12, D7.

**35. B** · `A-dl` — Dữ liệu dẫn xuất được tính từ dữ liệu lưu trữ (dữ liệu vật lý): tuổi từ ngày sinh, điểm trung bình từ điểm thi. *Nguồn:* slide 02 tr.12; slide 01 tr.45.

**36. A** · `G-tt` — WHERE chạy trước SELECT nên chưa biết bí danh LuongNam; ORDER BY chạy sau SELECT nên dùng được bí danh. *Nguồn:* slide 11 tr.10.

**37. C** · `H-gb` — Điều kiện trên từng dòng (TrangThai) vào WHERE, lọc trước khi nhóm; điều kiện trên nhóm (SUM) vào HAVING. Phương án D cộng cả đơn chưa giao; phương án A dùng cột không nhóm trong HAVING. *Nguồn:* slide 12 tr.44 (bài 6).

**38. C** · `G-join` — Điều kiện Luong > 1300 nằm trong ON nên chỉ quyết định ghép với ai; mọi phòng vẫn được giữ: P1–NV01, P2–NV04, P3–NULL, P4–NULL. Nếu đặt Luong > 1300 trong WHERE thì chỉ còn 2 hàng. *Nguồn:* slide 11 tr.34 (ON tách điều kiện nối khỏi điều kiện lọc).

**39. D** · `D-bt` — Dùng ∨ thay ∧; bỏ BORROW nên ghép mọi độc giả ATTT với mọi sách Database; chiếu thừa cột Genre làm kết quả khác lược đồ yêu cầu. *Nguồn:* Claude soạn theo phong cách Test 2 (lược đồ thư viện); lỗi D4, D13, thừa cột.

**40. D** · `C-axlk` — M:N bắt buộc tạo bảng nối, khóa chính = hợp hai khóa, thuộc tính riêng là thuộc tính thường (GK104 câu A1). *Nguồn:* Test 1 S5_810131 (lớp đúng 100%); slide 05 tr.30–31.

## Mã đề 305 (CT2)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | B | C | D | A | A | A | B | B | C | D |
| 11–20 | A | D | C | B | C | D | C | A | D | A |
| 21–30 | C | D | B | D | C | A | D | A | D | B |
| 31–40 | A | B | C | C | B | C | B | B | A | D |

**1. B** · `G-dk` — Mỗi dấu _ khớp đúng một ký tự, nên '___' khớp mã dài đúng 3 ký tự: MMT, TRR. *Nguồn:* slide 11 tr.20 (ký tự đại diện _).

**2. C** · `H-gb` — CSDL và MMT có 3 lượt đăng ký; ATTT có 2 (> 2 là lớn hơn thực sự). *Nguồn:* slide 12 tr.37.

**3. D** · `E-skn` — Thuộc tính không nằm ở vế phải nào (B) có trong mọi khóa. Khóa ứng viên: {A, B}; {B, C}; {B, D}. ABD chứa khóa AB nên là siêu khóa nhưng không tối thiểu; AC, CD không chứa B nên không là siêu khóa. *Nguồn:* Claude soạn theo slide 08 tr.23–26.

**4. A** · `F-bt2` — R1(A, B, C), R2(C, D), R3(D, E): mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc. R1(A, B, C), R2(C, E), R3(D, E): mất C → D ⇒ không bảo toàn phụ thuộc. R1(A, B, D), R2(C, D, E): mất AB → C ⇒ không bảo toàn phụ thuộc. R1(A, B), R2(B, C, D, E): mất AB → C ⇒ không bảo toàn phụ thuộc. *Nguồn:* Claude soạn theo slide 09 tr.10–12.

**5. A** · `F-mm` — Giao {C}, {C}⁺ = {C, D} ⊇ CD ⇒ không mất mát (định lý Heath). R1(A, B, D), R2(C, D): giao {D}, {D}⁺ = {D} không chứa trọn lược đồ con nào ⇒ mất mát. R1(A, C), R2(B, C, D): giao {C}, {C}⁺ = {C, D} không chứa trọn lược đồ con nào ⇒ mất mát. R1(A, B), R2(C, D): giao rỗng ⇒ mất mát. *Nguồn:* Claude soạn theo slide 09 tr.7–9.

**6. A** · `H-in` — Lương phòng P2 là NULL và 2000. Khi R chứa NULL, "> ALL" không bao giờ cho ĐÚNG (chỉ SAI hoặc UNKNOWN), nên không hàng nào được chọn. *Nguồn:* slide 12 tr.11 (ALL không bao giờ ĐÚNG khi R chứa NULL).

**7. B** · `A-vt` — Thiết kế logic xác định thực thể, thuộc tính, mối quan hệ, ràng buộc; thiết kế vật lý chuyển nó thành cấu trúc lưu trữ trên một DBMS cụ thể. *Nguồn:* slide 02 tr.16.

**8. B** · `F-dn` — Chỉ cần siêu khóa, không cần tối thiểu. Phương án A là điều kiện 3NF. *Nguồn:* GK104 câu A7 dạng định nghĩa; nganHangA n5; slide 09 tr.29.

**9. C** · `D-bt` — STUDENT không có IID (D2); σ sau π khi IID đã mất (D1); ADVISE không có Name (D13). *Nguồn:* Test 2 câu 6 (lỗi σ trên ADVISE), đổi yêu cầu.

**10. D** · `D-dem` — Chỉ bộ (1, x) có ở cả R và T. Bộ (2, y) khác (2, w) nên vẫn giữ lại (so sánh cả bộ, không chỉ A). *Nguồn:* Claude soạn theo slide 06 tr.25–28.

**11. A** · `G-join` — Slide 11 tr.40 ghi rõ MySQL không có FULL OUTER JOIN và phải mô phỏng. Inner join và tích có lọc đều bỏ hàng treo. *Nguồn:* slide 11 tr.40.

**12. D** · `C-axdq` — Khóa tổng quát = K1 ∪ K2 ∪ K3; bộ ba lặp lại được theo ngày nên thêm Date vào khóa. Ba bảng nối nhị phân không giữ được ngữ nghĩa tam phân. *Nguồn:* Test 1 S5_427602, ERD MAPPING_459526 (lớp đúng 100%); slide 05 tr.39–41.

**13. C** · `A-mh` — Phương án D và B là ưu, nhược điểm của mô hình quan hệ; phương án A mô tả mô hình mạng. *Nguồn:* slide 01 tr.24–26; NH345 câu 30.

**14. B** · `A-ktr` — Mức ngoài (khung nhìn) trừu tượng cao nhất, mức khái niệm ở giữa, mức trong mô tả biểu diễn vật lý. *Nguồn:* NH345 câu 11; slide 02 tr.26–31.

**15. C** · `B-lk` — Bản số (min, max) là số lượng tối thiểu và tối đa các liên kết mà **một thực thể** (ở phía ghi bản số) có thể tham gia. *Nguồn:* slide 03 tr.24.

**16. D** · `E-bd` — Từ {MaNV} lần lượt dùng MaNV → TenNV, MaPB; MaPB → TenPB ⇒ {MaNV}⁺ = {MaNV, TenNV, MaPB, TenPB}. *Nguồn:* Claude soạn (bao đóng trên lược đồ có nghĩa).

**17. C** · `B-kh` — M:1 từ CUSTOMER tới ACCOUNT: customer-id đã định danh một liên kết. account-number vẫn phải có trong lược đồ, chỉ không thuộc khóa. *Nguồn:* slide 04 tr.8–9.

**18. A** · `B-ag` — Slide 04 tr.48; lưu ý phép biến đổi không tự động bảo toàn ngữ nghĩa ràng buộc. *Nguồn:* slide 04 tr.48.

**19. D** · `G-set` — Chỉ SV5 chưa có lượt đăng ký nào. EXCEPT không giao hoán: đảo hai vế sẽ ra rỗng. *Nguồn:* slide 11 tr.45.

**20. A** · `E-arm` — Hợp, tách, bắc cầu giả, tích lũy, tổ hợp là các quy tắc thứ cấp suy ra từ ba tiên đề. *Nguồn:* slide 08 tr.18.

**21. C** · `D-hieu` — Phải trừ trên khóa SID rồi mới lấy Name. Trừ trên Name sẽ loại nhầm sinh viên không tham gia nhưng trùng tên với người có tham gia. Kết tự nhiên không sinh NULL nên phương án D rỗng. *Nguồn:* Claude soạn; bẫy tên không duy nhất (HUONG_DAN_RA_DE mục 7 bước 5).

**22. D** · `E-chieu` — {A, B}⁺ = {A, B, C, D, E}; {A}⁺ = {A, C, D}; {D}⁺ = {D}; {E}⁺ = {E}. Chỉ AB → E suy ra được. *Nguồn:* GK104 Phần C2 (dạng chiếu FD, có FD chỉ suy ra được khi đi qua thuộc tính ngoài tập chiếu), Claude soạn F mới.

**23. B** · `I-fk` — SET NULL không dùng được với cột NOT NULL hoặc nằm trong khóa chính; PostgreSQL vẫn cho khai báo lúc CREATE TABLE nhưng báo lỗi khi xóa. *Nguồn:* slide 13 tr.83.

**24. D** · `A-tp` — B-tree là cây tìm kiếm đa đường cân bằng; thấp và rộng nên đi từ gốc tới lá chỉ cần ít lần đọc đĩa. *Nguồn:* slide 02 tr.4; slide 01 tr.37.

**25. C** · `B-eer` — Slide 04 tr.35: tập thực thể mức thấp kế thừa cả thuộc tính lẫn liên kết của tập mức cao. *Nguồn:* slide 04 tr.35.

**26. A** · `G-null` — Chỉ NV05 (900). Với NV03, Luong > 1000 là UNKNOWN và NOT UNKNOWN vẫn là UNKNOWN: phủ định không làm hàng bị loại trở thành hàng được chọn. *Nguồn:* slide 11 tr.24 (NOT UNKNOWN vẫn là UNKNOWN).

**27. D** · `B-yeu` — Hình thoi nét đôi là liên kết định danh; chữ nhật nét đôi là thực thể yếu; gạch chân nét liền là khóa của thực thể mạnh. *Nguồn:* slide 04 tr.26–27; slide 03 tr.31.

**28. A** · `F-nf` — Khóa: {MaHD, MaSP}; thuộc tính khóa: MaHD, MaSP. NgayLap không khóa phụ thuộc vào {MaHD}, một phần của khóa ⇒ phụ thuộc bộ phận, không đạt 2NF. *Nguồn:* slide 09 tr.15–24 (ví dụ INVOICE), viết lại.

**29. D** · `C-axlk` — Cặp (DID, PID) lặp lại được nên phải đưa VisitDate vào khóa; slide 05 tr.41: "luôn tự hỏi cặp/bộ này có thể lặp lại không". *Nguồn:* Test 1 DM_000027 (lớp đúng 83%); slide 05 tr.41.

**30. B** · `H-agg` — Không có GROUP BY nên luôn có đúng một hàng. Trên tập rỗng COUNT cho 0, các hàm còn lại cho NULL. *Nguồn:* slide 12 tr.35 (quy tắc 4: trên tập rỗng).

**31. A** · `D-chia` — a1 có cả b1, b2; a3 có b1, b2 (và thêm b3, không sao); a2 thiếu b2. *Nguồn:* Claude soạn theo định nghĩa phép chia.

**32. B** · `H-tt` — WHERE lọc dòng, HAVING lọc nhóm sau khi đã tính tổng hợp. *Nguồn:* slide 12 tr.37, 45 (bài 7 câu b).

**33. C** · `C-ax1` — Đa trị → bảng riêng; phức hợp → tách thành các cột đơn trong bảng đó. Khóa gồm khóa chủ và số điện thoại (một chợ có thể có hai số cùng loại). *Nguồn:* Test 1 DO_000030 (lớp đúng 97%); Test 2 DB_000030 (lớp đúng 77%).

**34. C** · `I-check` — CHECK gắn vào một bảng và chỉ được kiểm khi chính bảng đó thay đổi (xóa bớt Drinkers cũng làm vi phạm); khẳng định là đối tượng độc lập của lược đồ. *Nguồn:* slide 13 tr.62, 71–75.

**35. B** · `H-tq` — Phương án D mô tả truy vấn con không tương quan. Truy vấn tương quan có thể rất chậm khi bảng ngoài lớn. *Nguồn:* slide 12 tr.6, 15–16.

**36. C** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (D) có trong mọi khóa. Khóa ứng viên: {A, D}; {B, D}; {C, D}. *Nguồn:* Claude soạn theo slide 08 tr.32–37 (vòng A → B → C → A).

**37. B** · `F-3nf` — Phủ tối thiểu: {AB → C, C → D, D → E}; khóa: {A, B}. C → E dư thừa (C → D → E) nên bị bỏ khỏi phủ; ABC đã chứa khóa AB. *Nguồn:* Claude soạn theo slide 10 tr.39–47.

**38. B** · `I-ud` — Phương án C là mở rộng riêng của SQL Server (T-SQL); MySQL dùng DELETE t1 FROM t1 JOIN t2, PostgreSQL dùng USING. Dạng truy vấn con là chuẩn. *Nguồn:* slide 13 tr.17.

**39. A** · `I-acid` — Phương án B là chế độ giao dịch ngầm, mặc định của Oracle. *Nguồn:* slide 13 tr.24, 53.

**40. D** · `C-dt` — "SQL là xấp xỉ kỹ thuật của mô hình quan hệ"; thứ tự hàng chỉ được bảo đảm khi có ORDER BY. *Nguồn:* slide 05 tr.10.

## Mã đề 306 (CT3)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | C | B | B | A | B | D | C | B | A | D |
| 11–20 | C | D | B | C | D | C | B | A | A | C |
| 21–30 | A | C | D | C | A | A | C | A | D | D |
| 31–40 | A | B | C | D | B | B | B | D | A | D |

**1. C** · `G-ob` — MySQL, SQL Server, SQLite đặt NULL ở đầu khi sắp tăng dần (PostgreSQL, Oracle đặt ở cuối). NV03 có Luong NULL. *Nguồn:* slide 11 tr.28 (NULL nằm ở đâu khi sắp xếp).

**2. B** · `C-khoa` — Toàn vẹn tham chiếu: khóa ngoại là NULL hoặc trỏ tới một bộ đang tồn tại. Không đòi bộ cha nào cũng có con. *Nguồn:* Test 3 DE_000003 (lớp đúng 86%); slide 05 tr.17.

**3. B** · `B-tc` — Vì vậy slide khuyên giữ LOAN là một tập thực thể riêng. *Nguồn:* slide 04 tr.23–24.

**4. A** · `D-rb` — Với "nếu P thì Q", tình huống vi phạm là P ∧ ¬Q, và tập vi phạm phải rỗng. *Nguồn:* slide 06 tr.50 (bài 1), tr.49.

**5. B** · `I-fk` — Nếu cột được tham chiếu không duy nhất thì một giá trị khóa ngoại ứng với nhiều bộ, quan hệ trở nên vô nghĩa. Khóa ngoại NULL nghĩa là bộ đó không liên kết với bộ nào. *Nguồn:* slide 13 tr.77.

**6. D** · `H-in` — Phòng P4 không có nhân viên nên truy vấn con rỗng; "> ALL" trên tập rỗng cho ĐÚNG với mọi dòng, kể cả NV03 có Luong NULL. Với "> ANY" thì được 0 hàng. *Nguồn:* slide 12 tr.10–11 (ALL trên tập rỗng là ĐÚNG).

**7. C** · `G-set` — Ở ví dụ slide, A EXCEPT B = {Batman} còn B EXCEPT A = {Iron Man}. Oracle dùng MINUS thay EXCEPT. *Nguồn:* slide 11 tr.43–45.

**8. B** · `B-lk` — Mỗi lớp có đúng một giáo viên, một giáo viên nhiều lớp. (Liên kết SINH VIÊN – LỚP mới là M:N.) *Nguồn:* TN250 câu 9, đổi cặp thực thể hỏi.

**9. A** · `F-lt` — Mỗi FD của phủ nằm trọn trong một lược đồ (bảo toàn); lược đồ chứa khóa bảo đảm không mất mát. Lược đồ con chỉ chắc chắn đạt 3NF. *Nguồn:* nganHangA d4; slide 10 tr.39–47.

**10. D** · `D-hieu` — Dạy kỳ khác không loại trừ việc dạy kỳ Fall; lấy "tất cả" từ TEACH bỏ sót giảng viên chưa dạy gì (D7); ∩ thay − (D5). *Nguồn:* Test 2 câu 21 (lớp đúng 72%), đổi lược đồ.

**11. C** · `I-cl` — Ví dụ trên PostgreSQL 16: Read Uncommitted chạy y hệt Read Committed. *Nguồn:* slide 13 tr.44.

**12. D** · `A-ktr` — Độc lập logic là giữa mức ngoài và mức khái niệm. Phương án "sửa lược đồ trong" là độc lập vật lý. *Nguồn:* slide 02 tr.29, 33.

**13. B** · `F-nf` — Khóa: {MaSV}; thuộc tính khóa: MaSV. Không có phụ thuộc bộ phận; MaLop → TenLop có vế trái không là siêu khóa, vế phải không khóa (bắc cầu) ⇒ đạt 2NF, không đạt 3NF. *Nguồn:* Claude soạn theo slide 09 tr.25–28.

**14. C** · `A-vt` — Người dùng chuyên sâu hiểu lược đồ và tự viết truy vấn tùy biến (ad-hoc) bằng SQL. *Nguồn:* slide 02 tr.17.

**15. D** · `F-mm` — giao {A}, {A}⁺ = {A} không chứa trọn lược đồ con nào ⇒ mất mát. Mất C → D ⇒ không bảo toàn phụ thuộc. *Nguồn:* Claude soạn theo slide 09 tr.7–12.

**16. C** · `A-tp` — Thêm cột là thay đổi lược đồ, thuộc DDL; slide ghi đối tượng thường chỉ là DBA qua lệnh đặc quyền. *Nguồn:* slide 02 tr.8.

**17. B** · `I-ht` — Phần +50 của T1 bị ghi đè. Chuẩn SQL-92 không liệt kê hiện tượng này và Read Committed không ngăn được nó. *Nguồn:* slide 13 tr.38.

**18. A** · `B-eer` — Thành viên được quyết định tự động bằng điều kiện trên thuộc tính; mọi tập con dùng chung thuộc tính job_type nên gọi là cụ thể hóa theo thuộc tính. *Nguồn:* slide 04 tr.36.

**19. A** · `I-acid` — Ba cách còn lại đều có trong slide 13 tr.25, 57. *Nguồn:* slide 13 tr.25, 53, 57.

**20. C** · `C-axlk` — Đặt khóa ngoại vào bảng nào cũng phải chứa nhiều giá trị trong một ô; vì vậy phải tạo bảng nối. *Nguồn:* slide 05 tr.30.

**21. A** · `B-yeu` — TenThanNhan chỉ phân biệt các thân nhân của cùng một nhân viên (khóa bộ phận), phải ghép với MaNV. *Nguồn:* slide 03 tr.31.

**22. C** · `D-giao` — Tự kết cần điều kiện hai môn khác nhau; thiếu nó thì mỗi bộ tự ghép với chính nó, ra mọi sinh viên có đăng ký (giống phương án B). *Nguồn:* Test 2 câu 51 (lỗi D11).

**23. D** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (B) có trong mọi khóa. Khóa ứng viên: {A, B}; {B, C}; {B, D}; {B, E}; {B, G}. {A, B, E}: siêu khóa nhưng không tối thiểu. {A, C, G}: bao đóng {A, C, D, E, G} ≠ R. {C}: bao đóng {A, C, D, E, G} ≠ R. *Nguồn:* Claude soạn; B chỉ ở vế trái nên thuộc mọi khóa.

**24. C** · `E-sd` — {B, D}⁺ = {B, D, E} nên BD → C không suy ra được; {B, C}⁺ = {A, B, C, D, E} nên BC → E suy ra được; {A, B}⁺ = {A, B, D, E} nên AB → E suy ra được; {B, C}⁺ = {A, B, C, D, E} nên BC → D suy ra được. *Nguồn:* Test 3 DE_000014, hỏi ngược "không suy ra được".

**25. A** · `E-bd` — Từ {A, E} lần lượt dùng E → DG; AD → B ⇒ {A, E}⁺ = {A, B, D, E, G}. *Nguồn:* GK104 Phần B (cùng F), đổi tập tính bao đóng.

**26. A** · `E-ptt` — Bỏ A → E, tính {A}⁺ theo phần còn lại được {A, B, C, D, E} ⊇ {E} nên nó dư thừa. Bỏ một trong các phụ thuộc còn lại thì không suy ra lại được. *Nguồn:* Claude soạn theo slide 08 tr.38–42.

**27. C** · `H-agg` — NULL ở cột A vẫn tạo một nhóm; COUNT(B) không đếm NULL nên là 0. Với SUM(B) thì được NULL, với COUNT(*) thì được 1. *Nguồn:* slide 12 tr.36.

**28. A** · `H-gb` — Kết quả đúng: Lan, Nga. OR lấy thêm Sơn (một đơn 1200); bỏ điều kiện Hà Nội lấy thêm Minh; COUNT(D.TongTien) không đếm đơn D4 có TongTien NULL nên mất Nga. *Nguồn:* slide 12 tr.46 (bài 8: khách hàng VIP).

**29. D** · `C-axisa` — Một phần thì mất các thực thể cha không thuộc lớp con nào; giao nhau thì lặp dữ liệu. Cách A (bảng cha + bảng con) dùng được mọi trường hợp. *Nguồn:* slide 05 tr.45.

**30. D** · `G-join` — Kết tự nhiên tự bắt mọi cột cùng tên. Ở đây kết quả không phải "nhân viên tham gia dự án" (muốn thế phải đi qua ThamGia). *Nguồn:* Claude soạn; bẫy NATURAL JOIN ghép theo mọi cột trùng tên.

**31. A** · `I-trunc` — "TRUNCATE không thể hoàn tác" chỉ đúng với một số hệ quản trị. *Nguồn:* slide 13 tr.23.

**32. B** · `A-lt` — Slide 02 tr.34 dùng đúng phép so sánh này: lược đồ ít thay đổi, thể hiện thay đổi thường xuyên. *Nguồn:* slide 02 tr.34.

**33. C** · `A-un` — Đây là một trong ba nhóm hạn chế của DBMS (rủi ro tập trung), cùng với chi phí và độ phức tạp. *Nguồn:* slide 02 tr.21, 25.

**34. D** · `F-dn` — Xóa vế "hoặc A là thuộc tính khóa" thì được BCNF. Bước hay sai nhất là bỏ sót khóa làm tập thuộc tính khóa nhỏ đi. *Nguồn:* nganHangA n6; slide 09 tr.26.

**35. B** · `F-bcnf` — R1(A, B), R2(A, D, E), R3(C, D, E) đúng; R1(A, B), R2(A, C, D, E): lược đồ ACDE còn AC → E với AC không là siêu khóa; R1(A, B, C), R2(C, D, E) mất mát; R1(A, B), R2(B, C, E), R3(C, D) mất mát. *Nguồn:* slide 10 tr.37 (đúng ví dụ phân rã BCNF của cô), đổi phương án nhiễu.

**36. B** · `D-bt` — Cần hai bản sao COURSE (một cho môn Database, một cho môn tiên quyết). Phương án C đảo chiều nên ra các môn **nhận** Database làm tiên quyết; phương án A chiếu nhầm C1 nên chỉ ra 'Database'; phương án D cũng chỉ ra 'Database'. *Nguồn:* Test 2 câu 19 (lỗi D13), câu 49 (lớp đúng 69%).

**37. B** · `D-chia` — Phương án A là "ít nhất một"; phương án D quên chiếu bỏ BorrowDate; phương án C chia cho thuộc tính Genre không có trong số bị chia. *Nguồn:* Claude soạn (lược đồ thư viện); lỗi giống Test 2.

**38. D** · `C-axyeu` — Khóa của EMPLOYEE là (CompID, EmpID), nên khóa ngoại của DEPENDENT phải gồm cả hai cột. *Nguồn:* Test 1 DB_000028 (lớp đúng 92%).

**39. A** · `H-from` — Trung bình theo nhóm: P1 1350, P2 2000 (bỏ NULL), P3 1200, nhóm NULL 900; lớn nhất là 2000. 1360 là trung bình của cả bảng. *Nguồn:* slide 12 tr.22–23, 41.

**40. D** · `G-null` — Ba biểu thức còn lại đều cho UNKNOWN. Chỉ IS NULL / IS NOT NULL không bao giờ cho UNKNOWN. *Nguồn:* slide 11 tr.24.

## Mã đề 307 (CT1)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | A | A | C | D | C | C | B | C | B | C |
| 11–20 | A | B | D | B | D | A | D | C | B | B |
| 21–30 | D | D | D | B | D | A | C | A | B | A |
| 31–40 | C | C | A | B | C | A | D | D | A | B |

**1. A** · `I-acid` — @@TRANCOUNT cho biết còn giao dịch nào đang mở hay không. *Nguồn:* slide 13 tr.55.

**2. A** · `I-fk` — Số NULL cho phép trong cột UNIQUE tùy hệ: PostgreSQL, Oracle, MySQL cho nhiều; SQL Server chỉ cho đúng một. *Nguồn:* slide 13 tr.64, 86.

**3. C** · `B-eer` — Kế thừa đơn cho cây; đa kế thừa cho lưới. *Nguồn:* slide 04 tr.35.

**4. D** · `A-ktr` — Một CSDL có thể có nhiều khung nhìn ngoài cùng tồn tại; ba phát biểu còn lại đúng theo slide. *Nguồn:* slide 02 tr.26–27.

**5. C** · `F-bcnf` — R1(MaMH, GiangVien), R2(MaSV, GiangVien) đúng; R1(MaSV, MaMH), R2(MaMH, GiangVien) mất mát; R1(MaSV, GiangVien), R2(MaSV, MaMH) mất mát; R1(MaSV), R2(MaMH, GiangVien) mất mát. *Nguồn:* slide 10 tr.46 (ví dụ 3NF nhưng không BCNF).

**6. C** · `D-bt` — COURSE không có Grade; ∪ lấy môn thỏa **một trong hai** điều kiện (cần ⋈ hoặc ∩); đổi = thành ≠. *Nguồn:* Claude soạn theo phong cách Test 2; lỗi D2, D5, D9.

**7. B** · `D-giao` — "Hoặc" → ∪. ∩ và ⋈ (kết theo IID) đều cho giảng viên thỏa **cả hai**; hợp IID với SID là không khả hợp về nghĩa (D8). *Nguồn:* Test 2 câu 55 (lỗi D8), Claude soạn lại.

**8. C** · `D-td` — Phép hợp trong RA có ngữ nghĩa tập hợp (khử trùng) nên ứng với UNION; UNION ALL giữ bộ trùng. *Nguồn:* Test 2 câu 37.

**9. B** · `G-null` — SV4 (điểm 4) và SV2 (môn ATTT chưa có điểm). Thiếu "OR Diem IS NULL" thì SV2 bị loại. *Nguồn:* slide 11 tr.24 (bảng chân trị).

**10. C** · `F-nf` — Khóa: {A, B}; {B, C}; thuộc tính khóa: ABC. C → A: vế trái không là siêu khóa nhưng vế phải là thuộc tính khóa ⇒ đạt 3NF, không đạt BCNF. *Nguồn:* Claude soạn theo slide 09 tr.29–31.

**11. A** · `I-ht` — Với cùng kịch bản, cách này cho đúng 170. Nâng mức cô lập chỉ biến lỗi âm thầm thành lỗi báo ra; ứng dụng vẫn phải thử lại. *Nguồn:* slide 13 tr.38.

**12. B** · `F-mm` — Giao {MaPB}, {MaPB}⁺ = {MaPB, TenPB} ⊇ MaPB, TenPB ⇒ không mất mát (định lý Heath). R1(MaNV, TenNV, TenPB), R2(MaPB, TenPB): giao {TenPB}, {TenPB}⁺ = {TenPB} không chứa trọn lược đồ con nào ⇒ mất mát. R1(MaNV, TenNV), R2(MaPB, TenPB): giao rỗng ⇒ mất mát. R1(MaNV, MaPB), R2(TenNV, MaPB, TenPB): giao {MaPB}, {MaPB}⁺ = {MaPB, TenPB} không chứa trọn lược đồ con nào ⇒ mất mát. *Nguồn:* Claude soạn (phân rã bảng nhân viên – phòng ban).

**13. D** · `A-dn` — Slide 01 tr.20: CSDL hợp nhất có hai tính chất là tối thiểu hóa dư thừa và được chia sẻ. *Nguồn:* slide 01 tr.20.

**14. B** · `H-in` — EXISTS đúng khi truy vấn con có ít nhất một dòng: các phòng có ít nhất một nhân viên. *Nguồn:* slide 12 tr.27 (bài 3: EXISTS).

**15. D** · `C-axlk` — Ràng buộc tham gia quyết định NULL: phía N tham gia một phần thì khóa ngoại cho phép NULL. *Nguồn:* slide 05 tr.28.

**16. A** · `B-mh` — Nhóm dựa trên bản ghi gồm phân cấp, mạng, quan hệ; ER dùng thực thể và đối tượng nên thuộc nhóm dựa trên đối tượng. *Nguồn:* slide 03 tr.6.

**17. D** · `C-tn` — Mỗi bộ ⟨v1, …, vn⟩ có vi ∈ Di; quan hệ là một tập (không trùng, không thứ tự) các bộ như vậy. *Nguồn:* slide 05 tr.4.

**18. C** · `B-lk` — Bậc của liên kết là số kiểu thực thể tham gia: ở đây là 3. *Nguồn:* slide 03 tr.22; slide 04 tr.49.

**19. B** · `I-dml` — DISTINCT là cần thiết để không chèn lặp (một hãng có nhiều phim); INSERT … SELECT không dùng VALUES. *Nguồn:* slide 13 tr.11.

**20. B** · `C-dem` — KHACHHANG (có khóa ngoại đệ quy người giới thiệu), TAIKHOAN (khóa ngoại MaKH), GIAODICH (khóa = số tài khoản + khóa bộ phận). Đệ quy 1:N và 1:N không sinh bảng mới. *Nguồn:* Claude soạn theo slide 05 tr.27, 32, 37.

**21. D** · `C-ax1` — Đúng lý giải ở slide 05 tr.26; tương ứng câu er3 của nganHangA (khóa chính KT). *Nguồn:* slide 05 tr.26.

**22. D** · `D-hieu` — R ⋈ S là các bộ của R có B khớp trong S; trừ đi phần đó. Đại số quan hệ không có điều kiện "∈/∉ quan hệ" trong σ (D14); R − S và π_A(R) − S không khả hợp. *Nguồn:* Test 2 câu 7.

**23. D** · `E-ptt` — {A, B}⁺ = {A, B, C, E} đã chứa C, nên D thừa. Bỏ A: {B, D}⁺ = {B, D} không chứa C. Bỏ B: {A, D}⁺ = {A, D} không chứa C. *Nguồn:* Test 3 DO_000014 (lớp đúng 81%).

**24. B** · `H-max` — Hai môn 3 tín chỉ là CSDL, MMT; đúng là SV1, SV3. Phương án A và C là "ít nhất một môn"; phương án D đếm mọi môn nên ra SV1, SV2 (SV2 học CSDL và ATTT). *Nguồn:* slide 12 tr.20, 37 (câu "tất cả" bằng đếm).

**25. D** · `A-dl` — Ba phương án sai là các trường hợp nên tính tức thời (on-the-fly). Lưu sẵn đổi lấy tốc độ, phải tính lại mỗi khi dữ liệu gốc đổi. *Nguồn:* slide 02 tr.12–13.

**26. A** · `C-axyeu` — RoomNo một mình không định danh được phòng (hai khách sạn đều có phòng 101). *Nguồn:* Test 1 DM_000028 (lớp đúng 94%).

**27. C** · `I-cl` — Oracle chỉ nhận Read Committed, Serializable và mức riêng Read Only. *Nguồn:* slide 13 tr.49, 51.

**28. A** · `B-tt` — Đa trị: có nhiều giá trị tại cùng một thời điểm. Số tín chỉ đăng ký trong một kỳ là đơn trị (ví dụ của slide). *Nguồn:* slide 03 tr.17.

**29. B** · `G-tt` — AT1, AT2 và một hàng NULL. Trong WHERE hai NULL không bằng nhau, nhưng với DISTINCT (và GROUP BY, UNION) các NULL được coi là trùng nhau. *Nguồn:* slide 11 tr.17 (DISTINCT coi các NULL là trùng nhau).

**30. A** · `E-dn` — Một thể hiện chỉ bác bỏ được FD (bằng phản ví dụ), không khẳng định được; nguồn duy nhất của FD là ngữ nghĩa nghiệp vụ. *Nguồn:* GK104 câu A10; slide 08 tr.16, 43.

**31. C** · `G-self` — N là nhân viên, Q là người quản lý. Inner join bỏ An và Dũng (MaQL NULL); phương án D là kết quả của LEFT JOIN. *Nguồn:* slide 11 tr.42 (biến bộ).

**32. C** · `F-bt` — Thông tin sản phẩm bị buộc phải đi kèm một đơn hàng: bất thường chèn. Tách SANPHAM(MaSP, TenSP, DonGia) ra là hết. *Nguồn:* slide 09 tr.4–5; slide 08 tr.44 (bài 2 DonHang).

**33. A** · `A-tp` — Giao dịch là đơn vị xử lý trọn vẹn; bộ quản lý giao dịch đảm bảo ACID. *Nguồn:* slide 02 tr.7; slide 01 tr.40.

**34. B** · `D-pt` — Kết theta là tích Đề-các rồi chọn theo điều kiện θ. *Nguồn:* Test 2 câu 40.

**35. C** · `G-join` — ThamGia có NV01, NV02, NV06 ở DA1 (Website). *Nguồn:* slide 11 tr.33–34 (kết ba bảng).

**36. A** · `G-doc` — Phương án B lẫn SV2 (có đăng ký ATTT nhưng điểm NULL có sẵn) với SV5 (NULL do phép nối); inner join không bao giờ sinh hàng có D.MaSV NULL. *Nguồn:* slide 11 tr.37–38; bẫy NULL có sẵn và NULL do phép nối.

**37. D** · `H-vh` — MIN bỏ qua NULL nên MIN(Luong) = 900; truy vấn con hàm tổng hợp luôn trả đúng một dòng nên dùng = an toàn. *Nguồn:* slide 12 tr.9 (truy vấn con chứa hàm tổng hợp).

**38. D** · `E-bd` — Từ {C, D} lần lượt dùng D → A; A → B ⇒ {C, D}⁺ = {A, B, C, D}. *Nguồn:* Claude soạn theo slide 08 tr.31.

**39. A** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (CD) có trong mọi khóa. Khóa ứng viên: {A, C, D}; {B, C, D}; {C, D, E}. *Nguồn:* Claude soạn theo slide 08 tr.32–37 (bài tìm mọi khóa kinh điển).

**40. B** · `H-gb` — Chiều "cột trong SELECT → GROUP BY" mới là bắt buộc. GROUP BY nhiều cột tạo nhóm theo tổ hợp giá trị. *Nguồn:* slide 12 tr.31, 33.

## Mã đề 308 (CT2)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | B | D | C | A | C | A | B | C | B | A |
| 11–20 | A | C | B | C | C | A | B | A | D | D |
| 21–30 | A | C | B | C | A | B | D | C | B | D |
| 31–40 | D | D | D | B | D | A | A | B | D | C |

**1. B** · `E-chieu` — {A}⁺ = {A, B, C, D}; {D}⁺ = {D}; {C}⁺ = {C, D}; {D}⁺ = {D}. Chỉ A → D suy ra được. *Nguồn:* Claude soạn theo slide 08 tr.43–45; A → D chỉ có được khi đi qua B nằm ngoài tập chiếu.

**2. D** · `B-kh` — Chỉ chuyển sang thực thể tham gia nhiều nhất một liên kết (phía N); với M:N thuộc tính phải ở lại liên kết. *Nguồn:* slide 04 tr.13–18.

**3. C** · `I-acid` — T1 đã COMMIT thì phải bền vững (redo); T2 dở dang thì phải nguyên tử (undo). *Nguồn:* slide 13 tr.36, 56.

**4. A** · `G-set` — Các phép tập hợp đòi hỏi hai vế "tương thích hợp nhất": cùng số cột, kiểu tương thích. *Nguồn:* slide 11 tr.43.

**5. C** · `E-arm` — Tăng cường X → Y với Z được XZ → YZ, bắc cầu với YZ → W được XZ → W (quy tắc bắc cầu giả). X → W sai vì còn thiếu Z ở vế trái. *Nguồn:* nganHangA fd2; slide 08 tr.19, 44 (bài 3).

**6. A** · `B-lk` — Mỗi phía nhiều nhất một nên 1:1. Phòng nào cũng phải có trưởng phòng (toàn bộ), còn đa số nhân viên không quản lý phòng nào (một phần). *Nguồn:* slide 03 tr.11, 23–29 (bài toán Công ty).

**7. B** · `F-bt2` — Giao {MaSV}, {MaSV}⁺ = {MaSV, MaLop, MaKhoa} ⊇ MaSV, MaLop ⇒ không mất mát (định lý Heath). Mất MaLop → MaKhoa ⇒ không bảo toàn phụ thuộc. *Nguồn:* Claude soạn; phân rã "đúng khóa" nhưng tách rời MaLop → MaKhoa.

**8. C** · `B-yeu` — Thực thể yếu vẫn có thuộc tính và vẫn tham gia liên kết (ít nhất là liên kết định danh), chỉ là không tự có khóa chính. *Nguồn:* slide 04 tr.25.

**9. B** · `A-ktr` — Slide tách mức trong (tổ chức lưu trữ, B-tree, hashing, chỉ mục) với mức vật lý (sector, cylinder, cấp phát không gian, ranh giới DBMS–hệ điều hành). *Nguồn:* slide 02 tr.30–31.

**10. A** · `D-chia` — Phương án C là "CHỈ cung cấp hàng đỏ" (dùng −), khác "MỌI hàng đỏ" (dùng ÷); phương án B là "ít nhất một"; phương án D là "không cung cấp hàng đỏ nào". *Nguồn:* file 07 phần B (phân biệt "mọi" và "chỉ").

**11. A** · `H-tt` — Để chạy mọi nơi, viết qua bảng dẫn xuất: SELECT MAX(tb) FROM (SELECT AVG(Luong) AS tb FROM NhanVien GROUP BY MaPB) AS g. *Nguồn:* slide 12 tr.41.

**12. C** · `C-axdq` — Đệ quy M:N cần một quan hệ liên kết, khóa gồm hai cột cùng miền nhưng tên khác nhau để phân biệt vai trò. *Nguồn:* Test 1 DN_000026 (lớp đúng 97%); slide 05 tr.38.

**13. B** · `D-dem` — π_B(R) = {x, y, z}, π_B(T) = {x, w, y}; hợp khử trùng còn {x, y, z, w}. 7 là đếm như UNION ALL. *Nguồn:* Claude soạn theo slide 06 tr.52 (phép hợp khử trùng).

**14. C** · `F-dn` — Với R(A, B): FD không tầm thường chỉ có thể là A → B hoặc B → A, và khi đó vế trái là khóa. *Nguồn:* GK104 câu A7; nganHangA n2.

**15. C** · `I-fk` — Có thể đặt tên ràng buộc: ALTER TABLE NhanVien ADD CONSTRAINT fk_nv_pb FOREIGN KEY (MaPB) REFERENCES PhongBan(MaPB). *Nguồn:* TN250 câu 133, viết lại.

**16. A** · `B-ag` — Slide 04 tr.56 nhấn mạnh điểm dễ nhầm: vị trí ghi lực lượng ngược nhau. UML liệt kê thuộc tính trong hộp lớp và có biểu diễn tổng quát hóa. *Nguồn:* slide 04 tr.53–58.

**17. B** · `D-hieu` — Điều kiện σ chỉ xét từng bộ, nên phương án A cho mọi sinh viên học C001; phương án D đảo chiều; phương án C là học cả hai. *Nguồn:* Test 2 câu 25, 41 (dạng "nhưng KHÔNG").

**18. A** · `A-tp` — Atomicity là "tất cả hoặc không gì"; Consistency là đi từ trạng thái hợp lệ sang trạng thái hợp lệ; Durability là thay đổi đã commit thì không mất. *Nguồn:* slide 02 tr.7.

**19. D** · `A-vt` — Phòng cháy chữa cháy ứng với sao lưu; khóa bảo mật ứng với phân quyền: đều là việc của DBA. *Nguồn:* slide 02 tr.18 (ví dụ thư viện khoa học).

**20. D** · `E-skn` — Thuộc tính không nằm ở vế phải nào (CG) có trong mọi khóa. Khóa ứng viên: {A, C, G}; {B, C, G}. *Nguồn:* Claude soạn theo slide 08 tr.23–26; thuộc tính khóa dùng ở định nghĩa 2NF, 3NF.

**21. A** · `A-mh` — Slide 01 tr.28: NoSQL dùng cấu trúc khác quan hệ dạng bảng, giúp một số thao tác nhanh hơn. *Nguồn:* slide 01 tr.21, 28.

**22. C** · `H-tq` — Chỉ NV01 tham gia 2 dự án. COUNT(*) trên tập rỗng cho 0 nên nhân viên chưa tham gia dự án nào bị loại đúng như mong muốn. *Nguồn:* slide 12 tr.20.

**23. B** · `G-join` — NV01 tham gia DA1, DA2; NV02 tham gia DA1. Mỗi lượt tham gia là một hàng. *Nguồn:* slide 11 tr.33–34.

**24. C** · `B-eer` — Hai quá trình chỉ khác điểm xuất phát và mục đích; ký pháp giống nhau. *Nguồn:* slide 04 tr.34.

**25. A** · `C-ax1` — Thuộc tính khóa → khóa chính; các khóa dự bị còn lại khai báo UNIQUE. Một bảng chỉ có một PRIMARY KEY. *Nguồn:* slide 05 tr.24.

**26. B** · `G-dk` — Các đơn trong tháng 11: D2, D3. Luôn viết ngày dạng YYYY-MM-DD để không phụ thuộc thiết lập vùng miền. *Nguồn:* slide 11 tr.22 (ngày viết dạng YYYY-MM-DD).

**27. D** · `E-khoa` — Khóa ứng viên: {A, B}; {A, D}; {B, C}; {C, D}. *Nguồn:* Claude soạn theo slide 08 tr.32–37.

**28. C** · `D-bt` — ENROLL không có Title; thiếu ENROLL thì STUDENT ⋈ COURSE là tích Đề-các (mọi sinh viên); đổi = thành ≠. *Nguồn:* Test 2 câu 12, 17 (dạng "lấy X có Z"); lỗi D2, D13, D9.

**29. B** · `H-agg` — MIN/MAX dùng được với số, chuỗi, ngày; MAX bỏ qua dòng D4 có TongTien NULL. *Nguồn:* slide 12 tr.29 (MIN/MAX dùng được với chuỗi, ngày).

**30. D** · `H-in` — Phép so sánh bộ theo từng thành phần, đúng thứ tự; slide 12 tr.14 ghi chú tính khả chuyển. *Nguồn:* slide 12 tr.13–14.

**31. D** · `I-ud` — Biểu thức bên phải dấu = tính trên giá trị cũ của bộ nên Luong = Luong * 1.1 hợp lệ. Không tham chiếu được ThamGia khi nó không có trong câu lệnh. *Nguồn:* TN250 câu 51, viết lại; slide 13 tr.12.

**32. D** · `G-null` — Số học với NULL cho NULL; điều kiện WHERE vẫn đúng cho NV03 nên vẫn có một hàng. *Nguồn:* slide 11 tr.23 (NULL + 10 = NULL).

**33. D** · `I-check` — Ba loại toàn vẹn: thực thể (khóa chính duy nhất, không NULL), tham chiếu (khóa ngoại), miền (kiểu, NOT NULL, CHECK, DEFAULT). *Nguồn:* slide 13 tr.89–92.

**34. B** · `E-bd` — Từ {C, E} lần lượt dùng E → A; AC → B; B → D ⇒ {C, E}⁺ = {A, B, C, D, E}. *Nguồn:* Claude soạn; vòng E → A rồi mới dùng được AC → B.

**35. D** · `H-gb` — Hai dòng cùng nhóm chỉ khi cả MaPB lẫn Luong giống nhau. Ở đây mọi cặp (MaPB, Luong) đều khác nhau (NV02 và NV06 cùng lương nhưng khác phòng). *Nguồn:* slide 12 tr.34 (GROUP BY nhiều cột).

**36. A** · `F-mm` — R1(A, B), R2(C, D, E), R3(A, C): kiểm tra bằng bảng (chase) ⇒ không mất mát. mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc. *Nguồn:* Claude soạn; phân rã ba lược đồ, kiểm bằng bảng (chase).

**37. A** · `F-nf` — Khóa: {A, C}; thuộc tính khóa: AC. B không khóa phụ thuộc vào {A}, một phần của khóa ⇒ phụ thuộc bộ phận, không đạt 2NF. *Nguồn:* TN250 (dạng xác định dạng chuẩn cao nhất), Claude soạn.

**38. B** · `F-3nf` — Phủ tối thiểu: {A → B, A → C, CD → E}; khóa: {A, D}. Gộp A → B, A → C thành ABC; thêm AD vì chưa lược đồ nào chứa khóa AD. *Nguồn:* BuoiHoc 2026-10-23 GhiChep mục 3–5 (ví dụ 3NF), Claude soạn số liệu mới.

**39. D** · `C-axlk` — VEHICLE tham gia toàn bộ nên mang khóa ngoại (NOT NULL) cùng thuộc tính của liên kết; UNIQUE giữ 1:1. *Nguồn:* Test 1 DT_000026 (lớp đúng 89%).

**40. C** · `C-dt` — K(L, M) là thuộc tính lồng (phức hợp) trong một ô, vi phạm giá trị nguyên tố. Lược đồ một thuộc tính vẫn hợp lệ. *Nguồn:* TN250 câu 197, viết lại; slide 05 tr.11.

## Mã đề 309 (CT3)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | C | A | D | C | D | C | B | C | D | D |
| 11–20 | B | C | C | A | A | C | B | A | B | D |
| 21–30 | A | A | C | A | B | D | B | C | A | B |
| 31–40 | C | A | B | A | B | D | B | D | D | D |

**1. C** · `E-ptt` — Tách A → BC thành A → B, A → C; A → C dư vì A → B → C; trong AB → D, B thừa vì A → B, nên còn A → D. Thiếu D → E thì không còn tương đương F. *Nguồn:* Claude soạn theo slide 08 tr.38–42 (đủ ba bước: tách, bỏ thuộc tính thừa, bỏ FD dư).

**2. A** · `B-eer` — "Phải là" → toàn bộ; "vừa là… vừa là…" → giao nhau. Hai ràng buộc độc lập nhau nên có đủ 4 tổ hợp. *Nguồn:* slide 04 tr.37–38.

**3. D** · `C-axisa` — Một cột phân biệt chỉ ghi được một lớp con (dùng khi rời nhau). Giao nhau → cách D: nhiều cột luận lý (slide 05 tr.45–46). *Nguồn:* slide 05 tr.44–46.

**4. C** · `H-gb` — Bốn nhóm: P1 (1500), P2 (2000, NULL bị bỏ qua), P3 (1200), nhóm NULL (900). HAVING loại nhóm NULL vì 900 ≤ 1000. *Nguồn:* slide 12 tr.39 (HAVING không phân biệt nhóm NULL).

**5. D** · `G-ob` — TOP là cú pháp SQL Server; LIMIT phải đứng sau ORDER BY; ROWNUM là của Oracle (và lọc trước khi sắp xếp). *Nguồn:* slide 11 tr.12; BangTraCuu (LIMIT/TOP).

**6. C** · `I-acid` — Giữa giao dịch, CSDL được phép tạm thời không nhất quán, miễn là khi COMMIT mọi ràng buộc lại thỏa. Trách nhiệm nhất quán chia đôi giữa HQT và lập trình viên. *Nguồn:* slide 13 tr.30, 32.

**7. B** · `F-dn` — Nếu chỉ có một khóa hoặc các khóa rời nhau thì 3NF ≡ BCNF (slide 09 tr.29). Ví dụ 3NF không BCNF: AB → C, C → B với khóa AB, AC chồng lấn ở A. *Nguồn:* slide 09 tr.29; nganHangA n7, n8.

**8. C** · `G-set` — SELECT không tự khử trùng, còn UNION thì có. Thêm DISTINCT vào (1) thì hai câu cho cùng kết quả. *Nguồn:* slide 11 tr.48 (bài 3: OR và UNION có như nhau không).

**9. D** · `C-axlk` — Khoa tham gia toàn bộ: khóa ngoại ở DEPARTMENT, NOT NULL (bắt buộc có trưởng khoa) và UNIQUE (mỗi giáo sư làm trưởng ≤ 1 khoa). *Nguồn:* Test 1 DO_000026 (lớp đúng 94%).

**10. D** · `F-nf` — Khóa: {A}; {B}; {C}; thuộc tính khóa: ABC. Mọi FD có vế trái là siêu khóa ⇒ BCNF. *Nguồn:* Claude soạn; bẫy: chuỗi A → B → C trông như bắc cầu nhưng mọi vế trái đều là khóa.

**11. B** · `G-null` — IN ('P1', NULL) là MaPB = 'P1' OR MaPB = NULL: hai nhân viên phòng P1 cho TRUE; NV05 (MaPB NULL) cho UNKNOWN chứ không TRUE. *Nguồn:* slide 11 tr.26 (khai triển IN thành chuỗi OR).

**12. C** · `D-giao` — ∧ trên cùng cột luôn rỗng; ∨ cho người mượn một trong hai; − cho người mượn B01 mà không mượn B02. *Nguồn:* Claude soạn (lược đồ thư viện); lỗi D3, D4, D5.

**13. C** · `G-join` — 8 lượt đăng ký, cộng 1 hàng cho SV5 (chưa đăng ký môn nào, MaMH NULL). *Nguồn:* slide 11 tr.37–38.

**14. A** · `H-agg` — Tổng 3800; AVG = 3800 / 6, còn SUM/COUNT(*) = 3800 / 7. Muốn bằng nhau phải chia cho COUNT(TongTien). *Nguồn:* slide 12 tr.30, 35.

**15. A** · `I-trunc` — DELETE và TRUNCATE chỉ xóa bộ, giữ cấu trúc; DELETE TABLE, REMOVE TABLE không phải cú pháp SQL. Xóa bảng thì dữ liệu trong bảng cũng mất theo. *Nguồn:* TN250 câu 24, 127, viết lại; slide 13 tr.6, 19.

**16. C** · `E-bd` — Từ {C, E} lần lượt dùng C → D; D → B; E → A ⇒ {C, E}⁺ = {A, B, C, D, E}. *Nguồn:* Claude soạn theo slide 08 tr.27–31.

**17. B** · `C-khoa` — Các khóa dự bị còn lại sau khi chọn khóa chính là khóa thay thế (slide 05 tr.16). *Nguồn:* TN250 câu 172, viết lại; slide 05 tr.16.

**18. A** · `A-un` — On-Premise khi cần tuân thủ pháp lý, kiểm soát toàn diện; Cloud khi cần tốc độ triển khai và khả năng co giãn. *Nguồn:* slide 02 tr.22–25 (câu thảo luận 4).

**19. B** · `F-mm` — Giao {C}, {C}⁺ = {A, C} ⊇ AC ⇒ không mất mát (định lý Heath). Mất AB → C ⇒ không bảo toàn phụ thuộc. *Nguồn:* slide 10 tr.46 (dạng 3NF không BCNF), Claude soạn.

**20. D** · `I-ht` — Phát hiện đọc không lặp lại bằng cách đọc lại cùng một bộ; phát hiện hàng ảo bằng cách chạy lại cùng một truy vấn có điều kiện. *Nguồn:* slide 13 tr.42.

**21. A** · `A-lt` — Chèn, sửa, xóa chỉ đổi thể hiện; đổi lược đồ cần lệnh DDL như ALTER. *Nguồn:* slide 02 tr.32, 34; slide 05 tr.12.

**22. A** · `B-tc` — Phòng có thuộc tính riêng, mỗi khách sạn nhiều phòng và phòng tham gia liên kết đặt phòng → thực thể (Test 1 DM_000028 dùng ROOM với khóa (HotelID, RoomNo)). *Nguồn:* slide 04 tr.66 (bài tập 2), tr.22.

**23. C** · `D-chia` — Theo định nghĩa π_A(R) − π_A((π_A(R) × S) − R): với S rỗng, phần trừ đi rỗng nên kết quả là π_SID(ENROLL) (điều kiện "với mọi môn CS" đúng hiển nhiên). *Nguồn:* Claude soạn theo định nghĩa phép chia.

**24. A** · `I-cl` — Repeatable Read của PostgreSQL dùng ảnh chụp ổn định suốt giao dịch. Ở Read Committed thì được 777 và 3 (đọc không lặp lại và hàng ảo). *Nguồn:* slide 13 tr.45.

**25. B** · `H-from` — Kết quả đúng chỉ có An. Phương án A và C so với trung bình cả công ty (1360) nên ra An, Dũng; dùng >= thì thêm Dũng (bằng trung bình P2) và Khoa (bằng trung bình P3). *Nguồn:* slide 12 tr.19 (viết lại truy vấn tương quan bằng bảng dẫn xuất).

**26. D** · `I-fk` — Khóa nhiều thuộc tính phải viết thành một phần tử riêng PRIMARY KEY (a, b); khai báo hai PRIMARY KEY là sai vì mỗi bảng chỉ có một. *Nguồn:* TN250 câu 33, viết lại; slide 13 tr.87.

**27. B** · `E-sd` — {MaSV}⁺ = {MaSV, TenSV, MaLop, TenLop, MaKhoa} nên MaSV → MaKhoa suy ra được; {MaLop}⁺ = {MaLop, TenLop, MaKhoa} nên MaLop → MaSV không suy ra được; {TenSV}⁺ = {TenSV} nên TenSV → MaLop không suy ra được; {TenLop}⁺ = {TenLop} nên TenLop → MaLop không suy ra được. *Nguồn:* Claude soạn (suy diễn bắc cầu trên lược đồ có nghĩa).

**28. C** · `F-lt` — Mọi thuộc tính của R đều là thuộc tính khóa nên R đạt 3NF; A → B vi phạm BCNF. Với lược đồ này không có phân rã BCNF nào giữ được cả ba FD. "Một ràng buộc không ép được nguy hiểm hơn một chút dư thừa" (slide 10 tr.47). *Nguồn:* slide 10 tr.37–38, 47.

**29. A** · `F-bcnf` — Phân rã ABC, CD, CE cũng hợp lệ (chọn C → D trước), nhưng không có trong các phương án. R1(A, B, C), R2(C, D), R3(D, E) đúng; R1(A, B, C), R2(C, D, E): lược đồ CDE còn D → E với D không là siêu khóa; R1(A, B, C, D), R2(D, E): lược đồ ABCD còn C → D với C không là siêu khóa; R1(A, B), R2(C, D), R3(D, E) mất mát. *Nguồn:* Claude soạn theo slide 10 tr.35–36; kết quả phụ thuộc thứ tự chọn FD vi phạm.

**30. B** · `B-lk` — Đúng ví dụ ở slide 03 tr.30. *Nguồn:* slide 03 tr.30 (ví dụ ngân hàng).

**31. C** · `A-tp` — Hệ nhỏ dùng hệ thống tệp của HĐH; hệ lớn tự quản lý lưu trữ vật lý để kiểm soát I/O và cách sắp đặt dữ liệu. *Nguồn:* slide 02 tr.5; slide 01 tr.38.

**32. A** · `H-in` — "Mọi phần tử của tập rỗng đều thỏa" là đúng theo quy ước; "tồn tại phần tử thỏa" thì không thể đúng. *Nguồn:* slide 12 tr.10–11.

**33. B** · `D-hieu` — Môn có tiên quyết là các CID xuất hiện ở cột CID của PREREQ. Phương án D ra các môn không là tiên quyết của môn nào; phương án A là bẫy NULL; phương án C không khả hợp (Title với CID). *Nguồn:* Test 2 câu 26 (lỗi D12), câu 73 (lỗi D10).

**34. A** · `D-bt` — Tích không có điều kiện ghép sinh viên với mọi môn; phương án B ghép sinh viên bị F với **mọi** môn; phương án C thiếu ENROLL (STUDENT không có Grade). *Nguồn:* Claude soạn theo slide 06 tr.32–36 (kết tự nhiên và tích).

**35. B** · `D-rb` — Không tồn tại hai bộ cùng OrderID mà khác nhau ở thuộc tính khác. Phương án C không bao giờ rỗng (mỗi bộ ghép với chính nó); phương án D thiếu ρ nên không so sánh được hai bộ. *Nguồn:* slide 06 tr.47–48.

**36. D** · `C-axyeu` — Khóa = OrderID + khóa bộ phận LineNo; ProdID là khóa ngoại thường (mỗi dòng đúng một sản phẩm nên NOT NULL). *Nguồn:* Test 1 DT_000029 (lớp đúng 97%).

**37. B** · `B-yeu` — so_chuong chỉ phân biệt các chương trong cùng một cuốn sách. *Nguồn:* slide 04 tr.66 (bài tập 3).

**38. D** · `A-ktr` — Ánh xạ khái niệm/trong mới nối lược đồ khái niệm với lưu trữ vật lý; dịch SQL là việc của bộ xử lý truy vấn. *Nguồn:* slide 02 tr.33; NH345 câu 18.

**39. D** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (CG) có trong mọi khóa. Khóa ứng viên: {A, C, G}; {B, C, G}. {A, B, C, G}: siêu khóa nhưng không tối thiểu. {B, D, E, G}: bao đóng {A, B, D, E, G} ≠ R. {B, C, D, E}: bao đóng {A, B, C, D, E} ≠ R. *Nguồn:* Claude soạn; G không xuất hiện trong F nên thuộc mọi khóa (GK104 câu A12).

**40. D** · `A-vt` — Câu hỏi thảo luận của cô: logic là "cái gì", vật lý là "như thế nào" (I/O, cấu trúc lưu trữ). *Nguồn:* slide 02 tr.19 (câu thảo luận 5).

## Mã đề 310 (CT1)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1–10 | A | A | D | B | D | A | D | A | B | D |
| 11–20 | D | B | B | C | D | A | B | C | B | C |
| 21–30 | A | B | A | C | A | B | D | C | C | D |
| 31–40 | B | C | B | A | A | D | C | C | C | D |

**1. A** · `G-doc` — Bảng cần giữ hết là NhanVien, nên NhanVien đứng bên trái LEFT JOIN. Phương án C và D giữ mọi phòng (có Pháp chế, mất Hà); A LEFT JOIN B ≡ B RIGHT JOIN A. *Nguồn:* slide 11 tr.37–39.

**2. A** · `G-self` — FROM Ten_Bang [AS] Ten_Bien; bí danh chỉ có hiệu lực trong câu lệnh. *Nguồn:* slide 11 tr.42.

**3. D** · `C-axlk` — Thuộc tính AddedOn của liên kết 1:N đi theo khóa ngoại sang phía N. Bảng nối là phương án sai lớp hay chọn ở câu này. *Nguồn:* Test 1 DO_000027 (lớp đúng 89%).

**4. B** · `A-dl` — Trong kỳ, điểm thành phần thay đổi thường xuyên nên tính tức thời; sau khi chốt, đọc nhiều hơn ghi nên lưu. *Nguồn:* slide 02 tr.12–13, 19 (câu thảo luận 2).

**5. D** · `H-in` — <> ALL tương đương NOT IN nên gặp cùng vấn đề; DISTINCT không loại được NULL. *Nguồn:* slide 12 tr.12; slide 11 tr.26.

**6. A** · `A-dn` — Đây là các phần mềm quản trị CSDL theo mô hình quan hệ (slide 01 tr.21). MongoDB, Cassandra, Neo4j, Redis mới là NoSQL. *Nguồn:* TN250 câu 7, viết lại; slide 01 tr.21.

**7. D** · `A-ktr` — DBMS duy trì các ánh xạ giữa các mức để khi mức dưới thay đổi, người dùng ở mức trên không nhận thấy: đó là tính độc lập dữ liệu. *Nguồn:* NH345 câu 252, 255; slide 02 tr.33.

**8. A** · `B-mh` — Slide 03 tr.12: ER là công cụ trung tâm trong giai đoạn thiết kế CSDL mức khái niệm. *Nguồn:* TN250 câu 135, viết lại; slide 03 tr.12.

**9. B** · `I-fk` — Dòng hóa đơn không có ý nghĩa độc lập nên xóa lan; nhân viên vẫn có nghĩa khi mất phòng nên gán NULL. Chọn chính sách là quyết định nghiệp vụ. *Nguồn:* slide 13 tr.81.

**10. D** · `D-pt` — Ví dụ ∩ = R − (R − S), ⋈ = π(σ(×)), ÷ cũng biểu diễn qua π, ×, −. *Nguồn:* slide 06 tr.52.

**11. D** · `D-hieu` — Phương án A là "có ít nhất một thành viên GPA ≥ 2.0"; phương án B bỏ sót câu lạc bộ chưa có thành viên (D7); phương án C chiếu ClubID từ STUDENT không có cột này. *Nguồn:* file 07 phần A–B (dạng "không có … nào"), Claude soạn.

**12. B** · `H-gb` — LEFT JOIN giữ P4 với MaNV NULL; COUNT(N.MaNV) không đếm NULL nên ra 0. Dùng COUNT(*) sẽ ra 1 (đếm nhầm). *Nguồn:* slide 12 tr.35 (COUNT(cột) trên nhóm toàn NULL).

**13. B** · `G-tt` — Phương án A gần với thứ tự thực hiện, không phải thứ tự viết. *Nguồn:* NH345 câu 130, viết lại.

**14. C** · `A-tp` — Siêu dữ liệu được ví như "bản đồ" của CSDL: thiếu nó thì các byte trên đĩa không còn ý nghĩa. *Nguồn:* slide 02 tr.19 (câu thảo luận 1).

**15. D** · `E-ptt` — Bỏ A → C, tính {A}⁺ theo phần còn lại được {A, B, C, D} ⊇ {C} nên nó dư thừa. Bỏ một trong các phụ thuộc còn lại thì không suy ra lại được. *Nguồn:* Claude soạn theo slide 08 tr.38–42.

**16. A** · `I-cl` — Đặt ngoài khối giao dịch trên PostgreSQL chỉ nhận cảnh báo và không có tác dụng. *Nguồn:* slide 13 tr.51.

**17. B** · `C-axyeu` — payment-number đánh lại từ 1 cho từng khoản vay nên phải ghép với loan-number. *Nguồn:* slide 04 tr.25–28; slide 05 tr.27.

**18. C** · `E-khoa` — Thuộc tính không nằm ở vế phải nào (B) có trong mọi khóa. Khóa ứng viên: {A, B}; {B, C}; {B, D}. *Nguồn:* Claude soạn theo slide 08 tr.36–37.

**19. B** · `F-bt` — Gốc rễ: một bảng lưu một sự kiện ở nhiều dòng. Chuẩn hóa đưa mỗi sự kiện về đúng một chỗ (tách Movie và StarsIn). *Nguồn:* slide 09 tr.4–5.

**20. C** · `F-bcnf` — R1(A, B), R2(B, C), R3(A, D) đúng; R1(A, B, C), R2(A, D): lược đồ ABC còn B → C với B không là siêu khóa; R1(A, B), R2(B, C), R3(C, D) mất mát; R1(A, B), R2(A, C, D): lược đồ ACD còn A → C với A không là siêu khóa. *Nguồn:* Claude soạn theo slide 10 tr.35–36.

**21. A** · `G-null` — SQL không phân biệt ba nghĩa của NULL; vì không phải giá trị nên mọi so sánh với NULL bằng toán tử thường đều cho UNKNOWN. *Nguồn:* TN250 câu 169, viết lại; slide 11 tr.23.

**22. B** · `I-dml` — Dạng 1 phải ghi giá trị cho mọi cột theo đúng thứ tự khai báo; slide khuyên dùng dạng 2 (liệt kê tên cột) để không phụ thuộc thứ tự cột. *Nguồn:* TN250 câu 141, viết lại; slide 13 tr.8.

**23. A** · `I-ht` — Đọc bẩn dùng giá trị không có thật; đọc không lặp lại thấy một bộ đổi giá trị; hàng ảo thấy tập bộ đổi. *Nguồn:* slide 13 tr.37, 42.

**24. C** · `C-ax1` — Phương án khóa ngoại Skill trong EMP chỉ cho mỗi nhân viên một kỹ năng (5/36 lượt chọn). Skill1–3 giới hạn số lượng và sinh NULL; chuỗi gộp vi phạm giá trị nguyên tố. *Nguồn:* Test 2 DA_000005 (lớp đúng 83%).

**25. A** · `H-max` — Cách an toàn: HAVING COUNT(*) >= ALL (SELECT COUNT(*) FROM DangKy GROUP BY MaMH), hoặc so với MAX qua bảng dẫn xuất. Ở dữ liệu mẫu CSDL và MMT cùng có 3 lượt. *Nguồn:* slide 12 tr.26 (câu hỏi mở rộng: đồng hạng).

**26. B** · `B-eer` — Tồn tại thực thể mức cao không thuộc tập con nào → một phần; đây là trường hợp mặc định. *Nguồn:* slide 04 tr.38.

**27. D** · `B-tt` — Giá trị tính được từ các thực thể liên quan → thuộc tính dẫn xuất (elip nét đứt). *Nguồn:* slide 03 tr.18.

**28. C** · `G-join` — Tích Đề-các có điều kiện nối trong WHERE chính là inner join (σ_θ(A × B)). *Nguồn:* slide 11 tr.34.

**29. C** · `F-mm` — R1(A, B), R2(B, C, D), R3(A, E): kiểm tra bằng bảng (chase) ⇒ không mất mát. R1(A, B), R2(C, D), R3(A, E): kiểm tra bằng bảng (chase) ⇒ mất mát. R1(A, B), R2(B, C), R3(D, E): kiểm tra bằng bảng (chase) ⇒ mất mát. R1(B, C), R2(C, D), R3(A, E): kiểm tra bằng bảng (chase) ⇒ mất mát. *Nguồn:* Claude soạn; phân rã ba lược đồ, kiểm bằng bảng (chase).

**30. D** · `D-bt` — ∨ thay ∧ (D4); σ sau π (D1); bỏ hai đầu mút (D9). *Nguồn:* Test 2 câu 45, 63 (dạng chọn + chiếu), đổi đề.

**31. B** · `D-giao` — Thiếu điều kiện SID thì ghép mỗi người với chính mình; dùng ≠ thì cặp (a, b) và (b, a) đều xuất hiện; kết tự nhiên một quan hệ với chính nó không đổi tên chỉ ra lại chính nó. *Nguồn:* slide 06 tr.47, 52 (đổi tên để tự kết); Test 2 câu 24.

**32. C** · `E-dn` — Dữ liệu mẫu không bác bỏ EName → EID nhưng trong thực tế trùng tên là bình thường; luôn hỏi "dữ liệu mẫu đã đủ đa dạng chưa". *Nguồn:* slide 08 tr.20–21 (bẫy EName → EID, Roll# → Comments).

**33. B** · `F-nf` — Khóa: {TenPhim, Nam}; thuộc tính khóa: TenPhim, Nam. Không có phụ thuộc bộ phận; HangPhim → GiamDoc có vế trái không là siêu khóa, vế phải không khóa (bắc cầu) ⇒ đạt 2NF, không đạt 3NF. *Nguồn:* slide 09 (ví dụ Movie/Studio), viết lại.

**34. A** · `H-vh` — Truy vấn con vô hướng không có dòng nào thì được coi là NULL; so sánh với NULL cho UNKNOWN nên không hàng nào được chọn (không báo lỗi). *Nguồn:* slide 12 tr.7 (truy vấn con vô hướng không trả dòng nào).

**35. A** · `E-bd` — Từ {A, D} lần lượt dùng A → B; B → C; CD → E; E → G ⇒ {A, D}⁺ = {A, B, C, D, E, G}. *Nguồn:* Claude soạn theo slide 08 tr.27–31.

**36. D** · `C-tn` — Mô hình quan hệ ở mức logic, hướng bản ghi. Phần "tập giá trị hợp lệ" của miền về sau cài bằng CHECK. *Nguồn:* slide 05 tr.3, 7.

**37. C** · `D-td` — σ_a(σ_b(E)) = σ_{a∧b}(E) và hai phép chọn giao hoán; ∩ cũng tương ứng với ∧. ∪ ứng với ∨ nên khác. *Nguồn:* Test 2 câu 23, 34.

**38. C** · `C-dem` — NGUOI, SINHVIEN, GIANGVIEN, MONHOC, DAY, HOC. *Nguồn:* Claude soạn theo slide 05 tr.44–45.

**39. C** · `B-lk` — Mỗi đơn có đúng một khách (phía 1 là khách hàng); đơn nào cũng phải có khách nên ĐƠN HÀNG tham gia toàn bộ. *Nguồn:* Test 1 S1_292752 (lớp đúng 97%), thêm ràng buộc tham gia.

**40. D** · `I-acid` — Nếu chỉ một phần giao dịch được ghi bền vững, tính nguyên tử bị vi phạm; nhật ký cho phép hoàn tác phần đó. *Nguồn:* slide 13 tr.31.

## Bảng phủ dạng câu

Mỗi ô ghi số câu của dạng đó trong đề. Ba công thức CT1, CT2, CT3 chia nhau các dạng xoay; dạng cốt lõi (đứng đầu mỗi giai đoạn trong `nguon/congThuc.py`) có ở mọi đề.

| Dạng | Nội dung | Slide | 301 | 302 | 303 | 304 | 305 | 306 | 307 | 308 | 309 | 310 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** | **Chương 1: khái niệm cơ bản (slide 01, 02)** | | | | | | | | | | | |
| `A-ktr` | Kiến trúc 3 mức, lược đồ từng mức, ánh xạ, độc lập dữ liệu | 02: 26–33 | 11 | 20 | 14 | 7 | 14 | 12 | 4 | 9 | 38 | 7 |
| `A-tp` | Thành phần DBMS: siêu dữ liệu, bộ quản lý lưu trữ, bộ xử lý truy vấn, bộ quản lý giao dịch; ba nhóm thao tác | 01: 35–41 · 02: 3–8 | 24 | 16 | 22 | 27 | 24 | 16 | 33 | 18 | 31 | 14 |
| `A-dn` | CSDL, hệ quản trị CSDL (5 chức năng), hệ CSDL (4 thành phần) | 01: 18–20 | 7 |  |  | 22 |  |  | 13 |  |  | 6 |
| `A-dl` | Dữ liệu và thông tin; dữ liệu lưu trữ và dữ liệu dẫn xuất (lưu hay tính) | 01: 42–45 · 02: 9–13 | 31 |  |  | 35 |  |  | 25 |  |  | 4 |
| `A-mh` | Các mô hình CSDL qua thời gian: tệp, phân cấp, mạng, quan hệ, hướng đối tượng, NoSQL | 01: 21–28 |  | 34 |  |  | 13 |  |  | 21 |  |  |
| `A-vt` | Vai trò: DA, DBA, thiết kế logic/vật lý, người phát triển, người dùng cuối | 02: 14–18 |  | 24 | 18 |  | 7 | 14 |  | 19 | 40 |  |
| `A-un` | Ưu, nhược điểm của DBMS; On-Premise và Cloud (DBaaS) | 02: 20–25 |  |  | 40 |  |  | 33 |  |  | 18 |  |
| `A-lt` | Lược đồ và thể hiện | 02: 32, 34 |  |  | 20 |  |  | 32 |  |  | 21 |  |
| **B** | **Mô hình ER/EER (slide 03, 04)** | | | | | | | | | | | |
| `B-lk` | Liên kết: bậc, đệ quy, vai trò; tỉ lệ lực lượng đọc từ mô tả nghiệp vụ; ràng buộc tham gia | 03: 19–30 | 3 | 18 | 37 | 19 | 15 | 8 | 18 | 6 | 30 | 39 |
| `B-eer` | ER mở rộng: cụ thể hóa, tổng quát hóa, kế thừa, ba loại ràng buộc | 04: 29–39 | 21 | 12 | 11 | 18 | 25 | 18 | 3 | 24 | 2 | 26 |
| `B-tt` | Các loại thuộc tính và ký hiệu ERD | 03: 15–18 | 5 |  |  | 1 |  |  | 28 |  |  | 27 |
| `B-mh` | Mô hình dữ liệu (3 thành phần), phân loại; ba thành phần của ER; quy trình thiết kế | 03: 3–12 | 34 |  |  | 29 |  |  | 16 |  |  | 8 |
| `B-yeu` | Thực thể yếu: khóa bộ phận, liên kết định danh, khóa chính | 03: 31–32 · 04: 25–28 |  | 31 | 26 |  | 27 | 21 |  | 8 | 37 |  |
| `B-ag` | Kết hợp (aggregation), liên kết nhiều ngôi, ER và UML | 04: 40–58 |  | 19 |  |  | 18 |  |  | 16 |  |  |
| `B-kh` | Khóa của tập liên kết theo tỉ lệ lực lượng; đặt thuộc tính của liên kết ở đâu | 04: 5–19 |  | 14 |  |  | 17 |  |  | 2 |  |  |
| `B-tc` | Tinh chỉnh lược đồ: thực thể hay thuộc tính, liên kết hay thực thể | 04: 20–24 |  |  | 2 |  |  | 3 |  |  | 22 |  |
| **C** | **Mô hình quan hệ, ánh xạ ER → quan hệ (slide 05)** | | | | | | | | | | | |
| `C-axlk` | Ánh xạ liên kết nhị phân 1:N, 1:1, M:N (khóa ngoại, NOT NULL, UNIQUE, bảng nối) | 05: 28–33 | 32 | 8 | 16 | 40 | 29 | 20 | 15 | 39 | 9 | 3 |
| `C-ax1` | Ánh xạ thực thể mạnh: thuộc tính phức hợp, đa trị, dẫn xuất, khóa dự bị | 05: 23–26 | 25 | 27 |  | 25 | 33 |  | 21 | 25 |  | 24 |
| `C-tn` | Định nghĩa hình thức, bậc, lực lượng, miền, thuật ngữ tương đương | 05: 3–8 | 18 |  |  | 4 |  |  | 17 |  |  | 36 |
| `C-axyeu` | Ánh xạ thực thể yếu | 05: 27 | 14 |  | 38 | 3 |  | 38 | 26 |  | 36 | 17 |
| `C-dem` | Đếm số quan hệ sau khi ánh xạ một lược đồ ER | 05: 22–51 | 13 |  |  | 20 |  |  | 20 |  |  | 38 |
| `C-dt` | Đặc tính của quan hệ; quan hệ và bảng SQL; giá trị nguyên tố; thể hiện tương đương | 05: 9–15 |  | 6 |  |  | 40 |  |  | 40 |  |  |
| `C-axdq` | Ánh xạ liên kết đệ quy, nhiều ngôi, thực thể kết hợp | 05: 34–45 |  | 35 |  |  | 12 |  |  | 12 |  |  |
| `C-khoa` | Khóa trong mô hình quan hệ; ba ràng buộc toàn vẹn; xử lý vi phạm tham chiếu | 05: 16–18 |  |  | 33 |  |  | 2 |  |  | 17 |  |
| `C-axisa` | Ánh xạ lớp cha/lớp con (ISA) | 05: 46–51 |  |  | 5 |  |  | 29 |  |  | 3 |  |
| **D** | **Đại số quan hệ, ràng buộc (slide 06, file 07)** | | | | | | | | | | | |
| `D-bt` | Viết biểu thức chọn, chiếu, kết ("lấy X của Y có Z") | 06: 22–36 | 8 | 2 | 9 | 39 | 9 | 36 | 6 | 28 | 34 | 30 |
| `D-hieu` | Phép hiệu: KHÔNG, CHƯA, CHỈ | 06: 25–28 · file 07 | 29 | 1 | 15 | 34 | 21 | 10 | 22 | 17 | 33 | 11 |
| `D-giao` | Phép giao, "cả hai", "đúng một", "ít nhất hai" (tự kết với ρ) | 06: 25–36 | 36 |  | 36 | 32 |  | 22 | 7 |  | 12 | 31 |
| `D-td` | Biểu thức tương đương; SQL tương ứng với RA | 06: 37–39 | 35 |  |  | 10 |  |  | 8 |  |  | 37 |
| `D-pt` | Định nghĩa phép toán, khả hợp, bậc và số bộ của kết quả | 06: 22–36 | 28 |  |  | 14 |  |  | 34 |  |  | 10 |
| `D-chia` | Phép chia, câu "tất cả" | file 07 phần B |  | 13 | 24 |  | 31 | 37 |  | 10 | 23 |  |
| `D-dem` | Tính kết quả biểu thức trên bảng nhỏ | 06: 22–39 |  | 30 |  |  | 10 |  |  | 13 |  |  |
| `D-rb` | Ràng buộc biểu diễn bằng RA; phát hiện lỗi thiết kế | 06: 3–8, 42–52 |  |  | 39 |  |  | 4 |  |  | 35 |  |
| **E** | **Phụ thuộc hàm (slide 08)** | | | | | | | | | | | |
| `E-bd` | Tính bao đóng X⁺ | 08: 27–31 | 10 | 21 | 29 | 31 | 16 | 25 | 38 | 34 | 16 | 35 |
| `E-khoa` | Tìm khóa ứng viên | 08: 23–26, 32–37 | 15 | 10 | 21 | 33 | 36 | 23 | 39 | 27 | 39 | 18 |
| `E-dn` | Định nghĩa FD, FD tầm thường, kiểm tra FD trên bảng, FD theo ngữ nghĩa | 08: 11–17, 26 | 26 |  |  | 15 |  |  | 30 |  |  | 32 |
| `E-ptt` | Phủ tối thiểu, FD dư thừa, thuộc tính thừa ở vế trái | 08: 38–42 | 22 |  | 23 | 23 |  | 26 | 23 |  | 1 | 15 |
| `E-arm` | Hệ tiên đề Armstrong và các quy tắc suy diễn | 08: 18–22 |  | 3 |  |  | 20 |  |  | 5 |  |  |
| `E-skn` | Siêu khóa, khóa, thuộc tính khóa; nhóm thuộc tính khi tìm khóa | 08: 23–26, 32–35 |  | 25 |  |  | 3 |  |  | 20 |  |  |
| `E-chieu` | Phép chiếu tập FD, tập FD tương đương | 08: 43–45 |  | 23 |  |  | 22 |  |  | 1 |  |  |
| `E-sd` | FD nào suy ra được từ F | 08: 18–31 |  |  | 8 |  |  | 24 |  |  | 27 |  |
| **F** | **Chuẩn hóa (slide 09, 10)** | | | | | | | | | | | |
| `F-nf` | Xác định dạng chuẩn cao nhất | 09: 13–34 | 27 | 22 | 7 | 5 | 28 | 13 | 10 | 37 | 10 | 33 |
| `F-mm` | Kết nối không mất mát (và bảo toàn phụ thuộc) | 09: 7–12 | 9 | 7 | 10 | 30 | 5 | 15 | 12 | 36 | 19 | 29 |
| `F-bt` | Bất thường khi cập nhật (chèn, xóa, sửa) | 09: 4–6 | 20 |  |  | 28 |  |  | 32 |  |  | 19 |
| `F-bcnf` | Phân rã BCNF | 10: 35–38 | 40 |  | 32 | 6 |  | 35 | 5 |  | 29 | 20 |
| `F-dn` | Định nghĩa 1NF, 2NF, 3NF, BCNF; phụ thuộc bộ phận, bắc cầu | 09: 13–31 |  | 33 | 13 |  | 8 | 34 |  | 14 | 7 |  |
| `F-3nf` | Thuật toán tổng hợp 3NF | 10: 39–47 |  | 32 |  |  | 37 |  |  | 38 |  |  |
| `F-bt2` | Bảo toàn phụ thuộc | 09: 10–12 |  | 37 |  |  | 4 |  |  | 7 |  |  |
| `F-lt` | Tính chất của phân rã BCNF và tổng hợp 3NF; khi nào dừng ở 3NF | 10: 35–47 |  |  | 34 |  |  | 9 |  |  | 28 |  |
| **G** | **SQL truy vấn cơ bản (slide 11)** | | | | | | | | | | | |
| `G-null` | NULL và logic ba giá trị | 11: 23–26 | 30 | 4 | 6 | 26 | 26 | 40 | 9 | 32 | 11 | 21 |
| `G-join` | Phép kết: inner, theta, outer join | 11: 29–40 | 19 | 26 | 4 | 38 | 11 | 30 | 35 | 23 | 13 | 28 |
| `G-tt` | Thứ tự xử lý mệnh đề; SELECT, bí danh, DISTINCT | 11: 8–14 | 2 |  |  | 36 |  |  | 29 |  |  | 13 |
| `G-self` | Tích Đề-các, biến bộ, tự kết | 11: 29–31, 41–44 | 37 |  |  | 2 |  |  | 31 |  |  | 2 |
| `G-doc` | Chọn câu SQL đúng cho một yêu cầu | 11: 8–48 | 1 |  |  | 11 |  |  | 36 |  |  | 1 |
| `G-dk` | WHERE: BETWEEN, IN, LIKE, chuỗi, ngày | 11: 15–22 |  | 17 |  |  | 1 |  |  | 26 |  |  |
| `G-set` | UNION, INTERSECT, EXCEPT; UNION ALL | 11: 45–48 |  | 36 | 17 |  | 19 | 7 |  | 4 | 8 |  |
| `G-ob` | ORDER BY, giới hạn số hàng (LIMIT/TOP) | 11: 27–28 |  |  | 3 |  |  | 1 |  |  | 5 |  |
| **H** | **SQL truy vấn con, gom nhóm (slide 12)** | | | | | | | | | | | |
| `H-in` | IN, EXISTS, ALL, ANY; NOT IN gặp NULL | 12: 10–14 | 39 | 9 | 28 | 13 | 6 | 6 | 14 | 30 | 32 | 5 |
| `H-gb` | GROUP BY, HAVING | 12: 31–40 | 17 | 29 | 12 | 37 | 2 | 28 | 40 | 35 | 4 | 12 |
| `H-vh` | Truy vấn con trả về giá trị vô hướng | 12: 3–9 | 16 |  |  | 16 |  |  | 37 |  |  | 34 |
| `H-max` | Lớn nhất/nhỏ nhất theo nhóm; câu "tất cả" | 12: 25–27, 43–46 | 38 |  |  | 12 |  |  | 24 |  |  | 25 |
| `H-tq` | Truy vấn con tương quan | 12: 15–21 |  | 5 |  |  | 35 |  |  | 22 |  |  |
| `H-tt` | Thứ tự thực thi logic; WHERE và HAVING | 12: 37–41 |  | 39 |  |  | 32 |  |  | 11 |  |  |
| `H-agg` | Hàm tổng hợp và NULL | 12: 28–30, 34–36 |  | 40 | 30 |  | 30 | 27 |  | 29 | 14 |  |
| `H-from` | Truy vấn con trong FROM | 12: 22–24 |  |  | 35 |  |  | 39 |  |  | 25 |  |
| **I** | **SQL cập nhật, giao dịch, ràng buộc (slide 13)** | | | | | | | | | | | |
| `I-acid` | Giao dịch, ACID, COMMIT/ROLLBACK/SAVEPOINT, ghi nhật ký trước | 13: 24–36, 52–58 | 33 | 15 | 25 | 9 | 39 | 19 | 1 | 3 | 6 | 40 |
| `I-fk` | Khóa ngoại: hai kiểu vi phạm, chính sách CASCADE/SET NULL/NO ACTION; PRIMARY KEY và UNIQUE | 13: 77–91 | 4 | 11 | 1 | 17 | 23 | 5 | 2 | 15 | 26 | 9 |
| `I-cl` | Bốn mức cô lập | 13: 43–51 | 12 |  | 19 | 21 |  | 11 | 27 |  | 24 | 16 |
| `I-ht` | Mất cập nhật, đọc bẩn, đọc không lặp lại, hàng ảo | 13: 37–42 | 6 |  | 31 | 8 |  | 17 | 11 |  | 20 | 23 |
| `I-dml` | Nhóm lệnh DDL/DML/DCL/TCL; INSERT (hai dạng, chèn từ truy vấn con) | 13: 5–11 | 23 |  |  | 24 |  |  | 19 |  |  | 22 |
| `I-ud` | UPDATE và DELETE (bỏ WHERE, theo điều kiện trên bảng khác) | 13: 12–18 |  | 28 |  |  | 38 |  |  | 31 |  |  |
| `I-check` | NOT NULL, CHECK mức thuộc tính/mức bộ, khẳng định; toàn vẹn miền | 13: 62–76, 92 |  | 38 |  |  | 34 |  |  | 33 |  |  |
| `I-trunc` | DELETE, TRUNCATE và DROP | 13: 19–23 |  |  | 27 |  |  | 31 |  |  | 15 |  |
