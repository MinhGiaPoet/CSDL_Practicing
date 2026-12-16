# Trích 250 câu trắc nghiệm và đáp án (chữ tô đỏ) từ TracNghiem_CSDL_250cau.pdf,
# rồi ghi ra ../TracNghiem250_DapAn.md kèm giai đoạn A–I và nhận xét kiểm đáp án.
# Chạy: python3 taoNganHang.py   (cần pdfplumber)
import collections, json, os, re, sys
import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(HERE, '..', 'TracNghiem_CSDL_250cau.pdf')
OUT = os.path.join(HERE, '..', 'TracNghiem250_DapAn.md')
RED = (1.0, 0.0, 0.0)


def doc_dong(pdf):
    """Mỗi dòng chữ: trang, lề trái, nội dung, số ký tự đỏ."""
    lines = []
    for pi, page in enumerate(pdf.pages, 1):
        rows = collections.defaultdict(list)
        for c in page.chars:
            rows[round(c['top'])].append(c)
        for top in sorted(rows):
            cs = sorted(rows[top], key=lambda c: c['x0'])
            txt, prev = '', None
            for c in cs:
                if prev is not None and c['x0'] - prev['x1'] > 1.5 and not txt.endswith(' '):
                    txt += ' '
                txt += c['text']
                prev = c
            red = sum(1 for c in cs if c['text'].strip() and tuple(c['non_stroking_color'] or ()) == RED)
            lines.append(dict(p=pi, x=round(cs[0]['x0']), t=txt.strip(), red=red))
    return lines


def tach_cau(lines):
    qs, cur = [], None
    for l in lines:
        t = l['t']
        if l['p'] == 1 and t.startswith('Câu hỏi trắc nghiệm'):
            continue
        m = re.match(r'^(\d{1,3}) +(.*)', t)
        if l['x'] == 72 and m and int(m.group(1)) == len(qs) + 1:
            cur = dict(n=int(m.group(1)), p=l['p'], stem=[m.group(2)], opts=[])
            qs.append(cur)
            continue
        mo = re.match(r'^([1-6])\.\s*(.*)', t)
        if mo and l['x'] >= 88 and len(cur['opts']) + 1 == int(mo.group(1)):
            cur['opts'].append(dict(t=[mo.group(2)], red=l['red']))
        elif cur['opts']:
            cur['opts'][-1]['t'].append(t)
            cur['opts'][-1]['red'] += l['red']
        else:
            cur['stem'].append(t)
    for q in qs:
        q['ans'] = [i + 1 for i, o in enumerate(q['opts']) if o['red']]
        q['opts'] = [' '.join(o['t']) for o in q['opts']]
    return qs


# Giai đoạn: mã phần kiến thức A–I trong DeThi/NGUON_PRDP.md
GD = {
    'A': '6 7 10 23 146 147 157 165 170 182 183 192 195 196 209 211',
    'B': '8 9 12 13 14 119 135 148 149 150 151 152 153 154 155 171 181',
    'C': '4 5 11 25 96 110 114 115 118 120 121 122 125 126 128 136 166 167 168 169 172 177 197 202 203 210 212 215 220',
    'D': '99 100 103 198 199 200 201 214 216',
    'E': '27 41 42 43 44 54 55 56 79 85 86 87 88 89 90 91 92 93 94 95 129 131 188 189 190 224 225 228 231 233 234 '
         '240 241 242 244 245 247 249',
    'F': '40 65 72 77 78 80 81 82 83 84 97 98 101 108 112 113 124 137 156 160 161 162 163 164 174 175 176 178 179 180 '
         '184 186 187 191 193 194 226 227 229 230 232 235 236 237 238 239 243 246 248',
    'G': '1 17 18 19 21 22 26 28 29 30 31 35 36 37 45 46 47 58 60 66 70 102 109 111 123 132 134 138 142 143 144 145 '
         '158 159 206 207 217 218',
    'H': '2 3 15 20 32 34 38 39 48 49 50 52 53 57 59 61 62 63 64 67 68 69 71 73 74 75 76 107 116 117 139 140 173 213 '
         '223 250',
    'I': '16 24 33 51 104 105 106 127 130 133 141 185 204 205 208 219 221 222',
}
GD_CUA = {int(n): g for g, s in GD.items() for n in s.split()}

HINH = {4, 12, 96, 118, 120, 121, 122, 148, 149, 150, 151, 152, 153, 155}

# Kết luận kiểm đáp án. 'sai': đáp án gốc sai, kèm đáp án đúng (None: không phương án nào đúng).
# 'loi': đề lỗi hoặc có hơn một đáp án. 'note': đáp án gốc đúng, chỉ ghi chú thêm.
KIEM = {
    15: ('sai', 3, 'Đếm số dòng dùng `COUNT(*)`. Mã lớn nhất chỉ bằng số dòng khi mã đánh liên tục và chưa xóa dòng nào.'),
    45: ('sai', 1, 'Không có `ORDER BY` thì SQL **không đảm bảo thứ tự** dòng; quan hệ là tập hợp, các bộ không có thứ '
                   'tự. Đáp án gốc dựa vào thói quen của SQL Server (thường trả theo khóa chính).'),
    48: ('sai', 1, '`MIN` trên cột chuỗi trả về **một giá trị** nhỏ nhất theo thứ tự từ điển, không trả về cả dòng.'),
    80: ('sai', 2, 'Khóa là A (một thuộc tính) nên không có phụ thuộc riêng phần → đạt 2NF; C→DE, E→G bắc cầu nên '
                   'chưa đạt 3NF.'),
    98: ('sai', None, 'Không phương án nào đúng. Khóa A một thuộc tính nên quan hệ **đạt 2NF**; A→B→C bắc cầu nên '
                      '**không đạt 3NF**. Có lẽ đề định viết "không ở dạng chuẩn 3NF".'),
    191: ('sai', 1, 'Phân rã bảo toàn thông tin (kết nối không mất mát) thì kết nối tự nhiên các Ri cho **đúng** R, '
                    'nên số bộ bằng nhau. Ra nhiều bộ hơn là dấu hiệu mất mát.'),
    227: ('sai', 4, 'Chỉ có A→BCD với A là khóa, vế trái mọi phụ thuộc hàm đều là siêu khóa → đạt BCNF. Câu 226 cùng '
                    'kiểu thì đáp án là dạng chuẩn cao nhất (2NF), nên câu này phải là BCNF.'),
    72: ('loi', None, 'Đề không cho tập phụ thuộc hàm nên không xác định được dạng chuẩn.'),
    87: ('loi', None, 'Cả 2 (B→KQO) và 3 (A→QO) đều không suy ra được, vì A⁺ = {A, B}. Đề có hai đáp án.'),
    93: ('loi', None, 'Tập F (có U, X, N, B) không khớp lược đồ R(V,Z,W,Y,F). Với F này thì 2, 3, 4 đều không suy ra '
                      'được; chỉ VZ→V (hiển nhiên) suy ra được.'),
    101: ('loi', None, 'Khóa là FZ. Cả FC→S (1) và CK→S (2) đều vi phạm 3NF: vế trái không phải siêu khóa, S không '
                       'phải thuộc tính khóa. Đề có hai đáp án.'),
    112: ('loi', None, 'Đề không cho khóa nên không xác định được. C→C là phụ thuộc hàm hiển nhiên, luôn suy ra được, '
                       'nên đáp án "cả 3" không chặt.'),
    185: ('loi', None, 'Phương án 2 và 3 trùng nhau trong bản gốc (cả hai tô đỏ). Đáp án: Update.'),
    232: ('loi', None, 'Không phương án nào chắc chắn sai: C→A chỉ làm C thành một khóa nữa. Đáp án gốc (3) hợp ý đề '
                       'nhất.'),
    249: ('loi', None, 'Khóa là S, N, G. Cả GF (siêu khóa, không tối thiểu) và Y đều không phải khóa. Câu 92 cùng kiểu '
                       'thì đáp án gốc lại chọn siêu khóa GI.'),
    2: ('note', 'Phương án 3 dùng `TOP 1 WITH TIES`, chỉ có trong SQL Server.'),
    16: ('note', 'GRANT/REVOKE thuộc phần an toàn dữ liệu, ngoài chương trình mới.'),
    28: ('note', '`TOP` là cú pháp SQL Server; MariaDB/MySQL dùng `LIMIT 1`.'),
    62: ('note', 'Nói chặt là "nhiều hơn hoặc bằng": nếu không ai học CSDL thì hai câu cho cùng kết quả.'),
    64: ('note', 'P lặp N theo số dòng khớp ở A; T cho mỗi bộ của C một lần. Xét như tập hợp thì hai kết quả bằng nhau.'),
    67: ('note', '`DiemTrungBinh=Avg(Diem)` là cách đặt tên cột của SQL Server; chuẩn SQL viết `AVG(Diem) AS DiemTrungBinh`.'),
    68: ('note', '`SiSo=Count(MaSV)` là cú pháp SQL Server, chuẩn SQL viết `COUNT(MaSV) AS SiSo`.'),
    109: ('note', 'Nói chặt: kết nối tự nhiên cần cột chung; kết nối theta chỉ cần điều kiện so sánh được.'),
    125: ('note', 'Đáp án gốc hiểu "gồm n bộ" là số bộ. Thuật ngữ "n-bộ" (n-tuple) lại thường chỉ bộ có n thành phần.'),
    126: ('note', 'Phương án 1 và 3 gần như cùng nghĩa.'),
    157: ('note', 'Phân quyền, mật khẩu thuộc phần an toàn dữ liệu, ngoài chương trình mới.'),
    206: ('note', '`LEFT()` có trong SQL Server và MySQL/MariaDB.'),
    236: ('note', 'Tập FD dùng tên MaTruongPhong, lược đồ ghi NguoiQL; coi là một.'),
}
# Câu kiểm bằng chương trình (nguon/kiemFD.py)
KIEM_MAY = {27, 40, 41, 42, 43, 44, 54, 55, 56, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 94,
            98, 224, 225, 226, 227, 228, 229, 231, 233, 234, 235, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246,
            247, 248, 249}


def sach(s):
    s = re.sub(r'\s*-\s*>', '->', s)          # "E- >G", "T V - >X" bị ngắt dòng
    s = re.sub(r'\s+', ' ', s).strip()
    return s


# Đề có bảng dữ liệu: viết tay để giữ dạng bảng
DE_SUA = {
    45: 'Cho bảng:\n\n```\nNhanVien\nMaNV  TenNV\n1     An\n2     Hoa\n```\n\n'
        'Cho câu truy vấn sau SELECT * FROM NhanVien, thứ tự các dòng trả về sẽ dựa trên?',
    223: 'Xét hai quan hệ R và S. Hãy cho biết kết quả của lệnh truy vấn sau:\n\n'
         '```sql\nSelect A From R Where B = ANY (Select B From S)\n```\n\n'
         '```\nR                 S\nA   B   C         B   C\na1  b1  c1        b1  c1\na1  b2  c2        b2  c2\n'
         'a2  b1  c1        b4  c3\na2  b3  c2        b5  c2\na2  b3  c3\na4  b3  c3\n```',
}


def noi_de(dong):
    """Nối các dòng của đề: xuống dòng quanh mỗi lược đồ 'Ten(...)' và sau dấu ':' '?'; còn lại nối liền."""
    out, truoc_la_bang = '', False
    for d in dong:
        d = d.strip()
        la_bang = bool(re.match(r'^[A-Za-z_]\w*\s?\(.*\)\s*$', d))
        if not out:
            out = d
        elif la_bang or truoc_la_bang or out.endswith((':', '?')):
            out += '  \n' + d
        else:
            out += ' ' + d
        truoc_la_bang = la_bang
    return '  \n'.join(sach(x) for x in out.split('  \n'))


def ghi_md(qs):
    assert [q['n'] for q in qs] == list(range(1, 251)) and set(GD_CUA) == set(range(1, 251))
    dem = collections.Counter(GD_CUA.values())
    sai = [n for n, v in KIEM.items() if v[0] == 'sai']
    loi = [n for n, v in KIEM.items() if v[0] == 'loi']
    o = []
    w = o.append
    w('# Trắc nghiệm CSDL 250 câu (có đáp án tô đỏ), đã kiểm lại\n')
    w('Chép từ `TracNghiem_CSDL_250cau.pdf` cùng thư mục bằng `nguon/taoNganHang.py` (sinh tự động, đừng sửa tay: '
      'sửa trong script rồi chạy lại). Nguồn và cách dùng xem `GhiChu.md`.\n')
    w('**Đọc đáp án.** "Gốc" là phương án tô đỏ trong file PDF (người soạn không rõ, file năm 2015). Claude kiểm lại '
      'từng câu, các câu phụ thuộc hàm và dạng chuẩn tính lại bằng chương trình (`nguon/kiemFD.py`, dùng `fd.py` của repo):\n')
    w('- ✔ đáp án gốc đúng; **✔ máy** là đã tính bằng chương trình.')
    w('- ❌ đáp án gốc **sai**, có ghi đáp án đúng.')
    w('- ⚠ đề lỗi hoặc có hơn một phương án đúng; khi luyện thì bỏ qua hoặc sửa đề.')
    w('- 🖼 cần hình ER nhưng hình đã mất trong bản PDF nén; đáp án gốc giữ nguyên, không kiểm được.\n')
    w(f'Tổng kết: đáp án gốc sai {len(sai)} câu ({", ".join(map(str, sorted(sai)))}); đề lỗi/nhiều đáp án '
      f'{len(loi)} câu ({", ".join(map(str, sorted(loi)))}); thiếu hình {len(HINH)} câu '
      f'({", ".join(map(str, sorted(HINH)))}).\n')
    w('## Câu theo giai đoạn (mã A–I trong `DeThi/NGUON_PRDP.md`)\n')
    w('| Giai đoạn | Số câu | Câu |')
    w('|---|---|---|')
    ten = dict(A='Chương 1', B='ER/EER', C='Mô hình quan hệ, ánh xạ ER', D='Đại số quan hệ', E='Phụ thuộc hàm',
               F='Chuẩn hóa', G='SQL cơ bản', H='Truy vấn con, gom nhóm', I='DDL, cập nhật, ràng buộc')
    for g in 'ABCDEFGHI':
        w(f'| {g}. {ten[g]} | {dem[g]} | {", ".join(GD[g].split())} |')
    w('')
    w('Không có câu nào về giao dịch (phần đầu slide 13). SQL viết theo SQL Server (`TOP`, `cột = biểu thức`); DB-Lab có cả '
      'trình MySQL lẫn SQL Server, câu nào dùng cú pháp riêng một trình thì ghi ở câu đó. Câu 16, 157 (phân quyền) ngoài '
      'chương trình mới.\n')
    w('## Câu hỏi\n')
    for q in qs:
        n = q['n']
        w(f'### Câu {n} · {GD_CUA[n]}\n')
        w(DE_SUA.get(n) or noi_de(q['stem']))
        w('')
        if n in HINH:
            w('*(Hình bên bị mất trong bản PDF nén.)*\n')
        for i, op in enumerate(q['opts'], 1):
            w(f'{i}. {sach(op)}')
        w('')
        goc = ', '.join(map(str, q['ans']))
        k = KIEM.get(n)
        if k and k[0] == 'sai':
            dung = f'đáp án đúng **{k[1]}**' if k[1] else 'không phương án nào đúng'
            w(f'Gốc: {goc}. ❌ Sai, {dung}. {k[2]}\n')
        elif k and k[0] == 'loi':
            w(f'Gốc: {goc}. ⚠ {k[2]}\n')
        else:
            dau = '🖼' if n in HINH else ('✔ máy' if n in KIEM_MAY else '✔')
            ghi = f' {k[1]}' if k else ''
            w(f'Gốc: **{goc}**. {dau}{ghi}\n')
    open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
    print('Đã ghi', OUT, '| sai', len(sai), '| lỗi', len(loi), '| hình', len(HINH), '| giai đoạn', dict(sorted(dem.items())))


if __name__ == '__main__':
    with pdfplumber.open(PDF) as pdf:
        qs = tach_cau(doc_dong(pdf))
    if '--json' in sys.argv:
        json.dump(qs, sys.stdout, ensure_ascii=False, indent=1)
    else:
        ghi_md(qs)
