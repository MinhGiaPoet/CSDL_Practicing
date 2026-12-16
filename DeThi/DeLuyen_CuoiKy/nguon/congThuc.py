# Khung đề luyện cuối kỳ: danh mục dạng câu và ba "công thức" đề xoay vòng.
#
# Mỗi giai đoạn (A–I theo LoTrinhHoc.md) có vài dạng CỐT LÕI (có mặt ở mọi đề) và các dạng XOAY (chia cho ba công thức).
# Ba đề liên tiếp (một vòng CT1, CT2, CT3) phủ hết mọi dạng; đề thứ tư trở đi dùng lại công thức cũ với câu mới.
# Mỗi đề 40 câu, mỗi giai đoạn 4 hoặc 5 câu, mỗi dạng tối đa 1 câu trong một đề.

GIAI_DOAN = {
    'A': 'Chương 1: khái niệm cơ bản (slide 01, 02)',
    'B': 'Mô hình ER/EER (slide 03, 04)',
    'C': 'Mô hình quan hệ, ánh xạ ER → quan hệ (slide 05)',
    'D': 'Đại số quan hệ, ràng buộc (slide 06, file 07)',
    'E': 'Phụ thuộc hàm (slide 08)',
    'F': 'Chuẩn hóa (slide 09, 10)',
    'G': 'SQL truy vấn cơ bản (slide 11)',
    'H': 'SQL truy vấn con, gom nhóm (slide 12)',
    'I': 'SQL cập nhật, giao dịch, ràng buộc (slide 13)',
}

# mã dạng: (mô tả, slide)
DANG = {
    'A-ktr': ('Kiến trúc 3 mức, lược đồ từng mức, ánh xạ, độc lập dữ liệu', '02: 26–33'),
    'A-tp':  ('Thành phần DBMS: siêu dữ liệu, bộ quản lý lưu trữ, bộ xử lý truy vấn, bộ quản lý giao dịch; ba nhóm thao tác', '01: 35–41 · 02: 3–8'),
    'A-dn':  ('CSDL, hệ quản trị CSDL (5 chức năng), hệ CSDL (4 thành phần)', '01: 18–20'),
    'A-dl':  ('Dữ liệu và thông tin; dữ liệu lưu trữ và dữ liệu dẫn xuất (lưu hay tính)', '01: 42–45 · 02: 9–13'),
    'A-mh':  ('Các mô hình CSDL qua thời gian: tệp, phân cấp, mạng, quan hệ, hướng đối tượng, NoSQL', '01: 21–28'),
    'A-vt':  ('Vai trò: DA, DBA, thiết kế logic/vật lý, người phát triển, người dùng cuối', '02: 14–18'),
    'A-un':  ('Ưu, nhược điểm của DBMS; On-Premise và Cloud (DBaaS)', '02: 20–25'),
    'A-lt':  ('Lược đồ và thể hiện', '02: 32, 34'),

    'B-lk':  ('Liên kết: bậc, đệ quy, vai trò; tỉ lệ lực lượng đọc từ mô tả nghiệp vụ; ràng buộc tham gia', '03: 19–30'),
    'B-eer': ('ER mở rộng: cụ thể hóa, tổng quát hóa, kế thừa, ba loại ràng buộc', '04: 29–39'),
    'B-tt':  ('Các loại thuộc tính và ký hiệu ERD', '03: 15–18'),
    'B-mh':  ('Mô hình dữ liệu (3 thành phần), phân loại; ba thành phần của ER; quy trình thiết kế', '03: 3–12'),
    'B-yeu': ('Thực thể yếu: khóa bộ phận, liên kết định danh, khóa chính', '03: 31–32 · 04: 25–28'),
    'B-ag':  ('Kết hợp (aggregation), liên kết nhiều ngôi, ER và UML', '04: 40–58'),
    'B-kh':  ('Khóa của tập liên kết theo tỉ lệ lực lượng; đặt thuộc tính của liên kết ở đâu', '04: 5–19'),
    'B-tc':  ('Tinh chỉnh lược đồ: thực thể hay thuộc tính, liên kết hay thực thể', '04: 20–24'),

    'C-axlk':  ('Ánh xạ liên kết nhị phân 1:N, 1:1, M:N (khóa ngoại, NOT NULL, UNIQUE, bảng nối)', '05: 28–33'),
    'C-ax1':   ('Ánh xạ thực thể mạnh: thuộc tính phức hợp, đa trị, dẫn xuất, khóa dự bị', '05: 23–26'),
    'C-tn':    ('Định nghĩa hình thức, bậc, lực lượng, miền, thuật ngữ tương đương', '05: 3–8'),
    'C-axyeu': ('Ánh xạ thực thể yếu', '05: 27'),
    'C-dem':   ('Đếm số quan hệ sau khi ánh xạ một lược đồ ER', '05: 22–51'),
    'C-dt':    ('Đặc tính của quan hệ; quan hệ và bảng SQL; giá trị nguyên tố; thể hiện tương đương', '05: 9–15'),
    'C-axdq':  ('Ánh xạ liên kết đệ quy, nhiều ngôi, thực thể kết hợp', '05: 34–45'),
    'C-khoa':  ('Khóa trong mô hình quan hệ; ba ràng buộc toàn vẹn; xử lý vi phạm tham chiếu', '05: 16–18'),
    'C-axisa': ('Ánh xạ lớp cha/lớp con (ISA)', '05: 46–51'),

    'D-bt':   ('Viết biểu thức chọn, chiếu, kết ("lấy X của Y có Z")', '06: 22–36'),
    'D-hieu': ('Phép hiệu: KHÔNG, CHƯA, CHỈ', '06: 25–28 · file 07'),
    'D-giao': ('Phép giao, "cả hai", "đúng một", "ít nhất hai" (tự kết với ρ)', '06: 25–36'),
    'D-td':   ('Biểu thức tương đương; SQL tương ứng với RA', '06: 37–39'),
    'D-pt':   ('Định nghĩa phép toán, khả hợp, bậc và số bộ của kết quả', '06: 22–36'),
    'D-chia': ('Phép chia, câu "tất cả"', 'file 07 phần B'),
    'D-dem':  ('Tính kết quả biểu thức trên bảng nhỏ', '06: 22–39'),
    'D-rb':   ('Ràng buộc biểu diễn bằng RA; phát hiện lỗi thiết kế', '06: 3–8, 42–52'),

    'E-bd':    ('Tính bao đóng X⁺', '08: 27–31'),
    'E-khoa':  ('Tìm khóa ứng viên', '08: 23–26, 32–37'),
    'E-dn':    ('Định nghĩa FD, FD tầm thường, kiểm tra FD trên bảng, FD theo ngữ nghĩa', '08: 11–17, 26'),
    'E-ptt':   ('Phủ tối thiểu, FD dư thừa, thuộc tính thừa ở vế trái', '08: 38–42'),
    'E-arm':   ('Hệ tiên đề Armstrong và các quy tắc suy diễn', '08: 18–22'),
    'E-skn':   ('Siêu khóa, khóa, thuộc tính khóa; nhóm thuộc tính khi tìm khóa', '08: 23–26, 32–35'),
    'E-chieu': ('Phép chiếu tập FD, tập FD tương đương', '08: 43–45'),
    'E-sd':    ('FD nào suy ra được từ F', '08: 18–31'),

    'F-nf':   ('Xác định dạng chuẩn cao nhất', '09: 13–34'),
    'F-mm':   ('Kết nối không mất mát (và bảo toàn phụ thuộc)', '09: 7–12'),
    'F-bt':   ('Bất thường khi cập nhật (chèn, xóa, sửa)', '09: 4–6'),
    'F-bcnf': ('Phân rã BCNF', '10: 35–38'),
    'F-dn':   ('Định nghĩa 1NF, 2NF, 3NF, BCNF; phụ thuộc bộ phận, bắc cầu', '09: 13–31'),
    'F-3nf':  ('Thuật toán tổng hợp 3NF', '10: 39–47'),
    'F-bt2':  ('Bảo toàn phụ thuộc', '09: 10–12'),
    'F-lt':   ('Tính chất của phân rã BCNF và tổng hợp 3NF; khi nào dừng ở 3NF', '10: 35–47'),

    'G-null': ('NULL và logic ba giá trị', '11: 23–26'),
    'G-join': ('Phép kết: inner, theta, outer join', '11: 29–40'),
    'G-tt':   ('Thứ tự xử lý mệnh đề; SELECT, bí danh, DISTINCT', '11: 8–14'),
    'G-self': ('Tích Đề-các, biến bộ, tự kết', '11: 29–31, 41–44'),
    'G-doc':  ('Chọn câu SQL đúng cho một yêu cầu', '11: 8–48'),
    'G-dk':   ('WHERE: BETWEEN, IN, LIKE, chuỗi, ngày', '11: 15–22'),
    'G-set':  ('UNION, INTERSECT, EXCEPT; UNION ALL', '11: 45–48'),
    'G-ob':   ('ORDER BY, giới hạn số hàng (LIMIT/TOP)', '11: 27–28'),

    'H-in':   ('IN, EXISTS, ALL, ANY; NOT IN gặp NULL', '12: 10–14'),
    'H-gb':   ('GROUP BY, HAVING', '12: 31–40'),
    'H-vh':   ('Truy vấn con trả về giá trị vô hướng', '12: 3–9'),
    'H-max':  ('Lớn nhất/nhỏ nhất theo nhóm; câu "tất cả"', '12: 25–27, 43–46'),
    'H-tq':   ('Truy vấn con tương quan', '12: 15–21'),
    'H-tt':   ('Thứ tự thực thi logic; WHERE và HAVING', '12: 37–41'),
    'H-agg':  ('Hàm tổng hợp và NULL', '12: 28–30, 34–36'),
    'H-from': ('Truy vấn con trong FROM', '12: 22–24'),

    'I-acid':  ('Giao dịch, ACID, COMMIT/ROLLBACK/SAVEPOINT, ghi nhật ký trước', '13: 24–36, 52–58'),
    'I-fk':    ('Khóa ngoại: hai kiểu vi phạm, chính sách CASCADE/SET NULL/NO ACTION; PRIMARY KEY và UNIQUE', '13: 77–91'),
    'I-cl':    ('Bốn mức cô lập', '13: 43–51'),
    'I-ht':    ('Mất cập nhật, đọc bẩn, đọc không lặp lại, hàng ảo', '13: 37–42'),
    'I-dml':   ('Nhóm lệnh DDL/DML/DCL/TCL; INSERT (hai dạng, chèn từ truy vấn con)', '13: 5–11'),
    'I-ud':    ('UPDATE và DELETE (bỏ WHERE, theo điều kiện trên bảng khác)', '13: 12–18'),
    'I-check': ('NOT NULL, CHECK mức thuộc tính/mức bộ, khẳng định; toàn vẹn miền', '13: 62–76, 92'),
    'I-trunc': ('DELETE, TRUNCATE và DROP', '13: 19–23'),
}

# Công thức: giai đoạn -> danh sách dạng (dạng cốt lõi đứng đầu)
CONG_THUC = {
    'CT1': {
        'A': ['A-ktr', 'A-tp', 'A-dn', 'A-dl'],
        'B': ['B-lk', 'B-eer', 'B-tt', 'B-mh'],
        'C': ['C-axlk', 'C-ax1', 'C-tn', 'C-axyeu', 'C-dem'],
        'D': ['D-bt', 'D-hieu', 'D-giao', 'D-td', 'D-pt'],
        'E': ['E-bd', 'E-khoa', 'E-dn', 'E-ptt'],
        'F': ['F-nf', 'F-mm', 'F-bt', 'F-bcnf'],
        'G': ['G-null', 'G-join', 'G-tt', 'G-self', 'G-doc'],
        'H': ['H-in', 'H-gb', 'H-vh', 'H-max'],
        'I': ['I-acid', 'I-fk', 'I-cl', 'I-ht', 'I-dml'],
    },
    'CT2': {
        'A': ['A-ktr', 'A-tp', 'A-mh', 'A-vt'],
        'B': ['B-lk', 'B-eer', 'B-yeu', 'B-ag', 'B-kh'],
        'C': ['C-axlk', 'C-ax1', 'C-dt', 'C-axdq'],
        'D': ['D-bt', 'D-hieu', 'D-chia', 'D-dem'],
        'E': ['E-bd', 'E-khoa', 'E-arm', 'E-skn', 'E-chieu'],
        'F': ['F-nf', 'F-mm', 'F-dn', 'F-3nf', 'F-bt2'],
        'G': ['G-null', 'G-join', 'G-dk', 'G-set'],
        'H': ['H-in', 'H-gb', 'H-tq', 'H-tt', 'H-agg'],
        'I': ['I-acid', 'I-fk', 'I-ud', 'I-check'],
    },
    'CT3': {
        'A': ['A-ktr', 'A-tp', 'A-un', 'A-lt', 'A-vt'],
        'B': ['B-lk', 'B-eer', 'B-tc', 'B-yeu'],
        'C': ['C-axlk', 'C-khoa', 'C-axisa', 'C-axyeu'],
        'D': ['D-bt', 'D-hieu', 'D-rb', 'D-giao', 'D-chia'],
        'E': ['E-bd', 'E-khoa', 'E-sd', 'E-ptt'],
        'F': ['F-nf', 'F-mm', 'F-dn', 'F-lt', 'F-bcnf'],
        'G': ['G-null', 'G-join', 'G-ob', 'G-set'],
        'H': ['H-in', 'H-gb', 'H-from', 'H-agg'],
        'I': ['I-acid', 'I-fk', 'I-cl', 'I-ht', 'I-trunc'],
    },
}

# Mã đề và công thức dùng: ba đề liền nhau phủ hết các dạng, rồi xoay vòng lại.
DE = [(301, 'CT1'), (302, 'CT2'), (303, 'CT3'), (304, 'CT1'), (305, 'CT2'),
      (306, 'CT3'), (307, 'CT1'), (308, 'CT2'), (309, 'CT3'), (310, 'CT1')]


def can_bao_nhieu():
    """Số câu cần cho từng dạng (= số đề dùng dạng đó)."""
    dem = {}
    for _, ct in DE:
        for ds in CONG_THUC[ct].values():
            for d in ds:
                dem[d] = dem.get(d, 0) + 1
    return dem


if __name__ == '__main__':
    for ct, g in CONG_THUC.items():
        tong = sum(len(v) for v in g.values())
        print(ct, tong, {k: len(v) for k, v in g.items()})
    dem = can_bao_nhieu()
    thieu = set(DANG) - set(dem)
    print('dạng không dùng:', thieu)
    for gd in GIAI_DOAN:
        print(gd, {d: n for d, n in dem.items() if d[0] == gd}, sum(n for d, n in dem.items() if d[0] == gd))
    print('tổng', sum(dem.values()))
