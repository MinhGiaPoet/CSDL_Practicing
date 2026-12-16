#!/usr/bin/env python3
# Sinh 10 đề luyện cuối kỳ (mã 301–310) từ ngân hàng câu, theo các công thức trong congThuc.py.
#
#   python3 taoDe.py              kiểm mọi câu, ghi đề (.md) và đáp án vào thư mục cha
#   python3 taoDe.py --mariadb    kiểm thêm câu SQL trên MariaDB (cần `service mariadb start`)
#   python3 taoDe.py --html DIR   ghi thêm bản HTML của từng đề vào DIR (build.sh dùng để in PDF)
#
# Ngân hàng: cau_A.txt … cau_I.txt (câu viết tay) và cauTinh.py (câu FD/chuẩn hóa, đáp án tính bằng fd.py).
# Cú pháp file cau_*.txt xem đầu cau_A.txt.
import os, re, sys, random, sqlite3, subprocess, html
sys.dont_write_bytecode = True  # không để lại __pycache__ trong repo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from congThuc import GIAI_DOAN, DANG, CONG_THUC, DE, can_bao_nhieu  # noqa: E402
import fdgen  # noqa: E402
from duLieu import DL  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, '..'))
CHU = 'ABCD'


class Cau:
    def __init__(self, dang, stem, opts, giai, nguon, vitri, thu_tu=None, kiem=None):
        self.dang, self.stem, self.opts, self.giai, self.nguon = dang, stem, opts, giai, nguon
        self.vitri, self.thu_tu, self.kiem = vitri, thu_tu, kiem or []

    @property
    def gd(self):
        return self.dang[0]


# ---------------- đọc ngân hàng ----------------
def bang_md(ds, ten):
    for t, cols, rows in DL[ds]:
        if t == ten:
            out = ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
            for r in rows:
                out.append('| ' + ' | '.join('NULL' if x is None else str(x) for x in r) + ' |')
            return '\n'.join(out)
    raise KeyError(f'{ds}.{ten}')


def mo_rong(stem):
    def thay(m):
        ds, t = m.group(1).split('.')
        return f'**{t}**\n\n' + bang_md(ds, t)
    return re.sub(r'\{\{bang ([\w.]+)\}\}', thay, stem)


def doc_txt(path):
    ds = []
    cur = None
    fence = False
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    def xong():
        if cur:
            if len(cur['opts']) != 4:
                raise SystemExit(f"{cur['vitri']}: cần đúng 4 phương án, có {len(cur['opts'])}")
            if sum(1 for ok, _ in cur['opts'] if ok) != 1:
                raise SystemExit(f"{cur['vitri']}: cần đúng một dấu +")
            if cur['thu_tu'] is None and not cur['opts'][0][0]:
                raise SystemExit(f"{cur['vitri']}: phương án đầu phải là đáp án (+), trừ câu giữ thứ tự")
            hien = [o for _, o in cur['opts']]
            dung = [o for ok, o in cur['opts'] if ok]
            c = Cau(cur['dang'], mo_rong('\n'.join(cur['stem']).strip()), dung + [o for ok, o in cur['opts'] if not ok],
                    ' '.join(cur['giai']).strip(), cur['nguon'], cur['vitri'], cur['thu_tu'], cur['kiem'])
            c.thu_hien = hien
            ds.append(c)
    mode = None
    for i, ln in enumerate(lines, 1):
        if ln.startswith('%%'):
            continue
        if ln.startswith('@@'):
            xong()
            parts = [p.strip() for p in ln[2:].split('|')]
            dang = parts[0]
            if dang not in DANG:
                raise SystemExit(f'{path}:{i}: dạng lạ {dang}')
            cur = dict(dang=dang, nguon=parts[1] if len(parts) > 1 else '', thu_tu=parts[2] if len(parts) > 2 else None,
                       stem=[], opts=[], giai=[], kiem=[], vitri=f'{os.path.basename(path)}:{i}')
            mode = 'stem'; fence = False
            continue
        if cur is None:
            continue
        if mode == 'stem' and ln.strip().startswith('```'):
            fence = not fence
            cur['stem'].append(ln); continue
        if fence:
            cur['stem'].append(ln); continue
        if ln.startswith('+ ') or ln.startswith('- '):
            if mode == 'giai':
                raise SystemExit(f'{path}:{i}: phương án sau lời giải')
            cur['opts'].append((ln[0] == '+', ln[2:].strip())); mode = 'opt'; continue
        if mode == 'opt' and ln.startswith('  ') and ln.strip():
            ok, t = cur['opts'][-1]; cur['opts'][-1] = (ok, t + '\n' + ln[2:]); continue
        if ln.startswith('= '):
            cur['giai'].append(ln[2:]); mode = 'giai'; continue
        if ln.startswith('!'):
            cur['kiem'].append(ln[1:].strip()); mode = 'kiem'; continue
        if mode == 'giai' and ln.strip():
            cur['giai'].append(ln.strip()); continue
        if mode == 'stem':
            cur['stem'].append(ln); continue
        if ln.strip():
            raise SystemExit(f'{path}:{i}: dòng không hiểu: {ln[:60]}')
    xong()
    return ds


def doc_tinh():
    from cauTinh import TINH
    ds = []
    for i, sp in enumerate(TINH):
        rnd = random.Random(1000 + i)
        try:
            r = fdgen.tao(sp, rnd)
        except fdgen.LoiDe as e:
            raise SystemExit(f'cauTinh.py mục {i} ({sp["dang"]} {sp["loai"]}): {e}')
        thu_tu = r.get('thu_tu')
        c = Cau(sp['dang'], r['stem'], r['opts'], (sp.get('them_giai', '') + ' ' + r['giai']).strip(),
                sp.get('nguon', ''), f'cauTinh.py mục {i}', thu_tu)
        if 'dap' in r:  # phương án giữ thứ tự cố định: đáp án là phương án thứ dap
            c.vitri_dap = r['dap']
        ds.append(c)
    return ds


# ---------------- kiểm câu SQL ----------------
def sqlite_db(ds):
    con = sqlite3.connect(':memory:')
    for t, cols, rows in DL[ds]:
        con.execute(f'CREATE TABLE {t} ({", ".join(cols)})')
        con.executemany(f'INSERT INTO {t} VALUES ({",".join("?" * len(cols))})', rows)
    return con


def chuan(v):
    if v is None or v == 'NULL':
        return 'NULL'
    try:
        x = float(v)
        return ('%g' % round(x, 4))
    except (TypeError, ValueError):
        return str(v)


def chay_sqlite(ds, q):
    con = sqlite_db(ds)
    try:
        rows = con.execute(q).fetchall()
    except sqlite3.Error as e:
        return ('LOI', str(e))
    return sorted(tuple(chuan(x) for x in r) for r in rows)


def kieu(vals):
    vals = [v for v in vals if v is not None]
    if vals and all(isinstance(v, int) for v in vals):
        return 'INT'
    if vals and all(isinstance(v, (int, float)) for v in vals):
        return 'DECIMAL(10,2)'
    return 'VARCHAR(60)'


def mariadb_script(ds):
    s = [f'DROP DATABASE IF EXISTS kt_{ds}; CREATE DATABASE kt_{ds}; USE kt_{ds};']
    for t, cols, rows in DL[ds]:
        defs = ', '.join(f'{c} {kieu([r[j] for r in rows])}' for j, c in enumerate(cols))
        s.append(f'CREATE TABLE {t} ({defs});')
        for r in rows:
            vals = ', '.join('NULL' if x is None else (str(x) if isinstance(x, (int, float)) else "'" + str(x).replace("'", "''") + "'") for x in r)
            s.append(f'INSERT INTO {t} VALUES ({vals});')
    return '\n'.join(s)


MARIA = {}


def chay_maria(ds, q):
    if ds not in MARIA:
        subprocess.run(['mariadb', '-e', mariadb_script(ds)], check=True)
        MARIA[ds] = True
    p = subprocess.run(['mariadb', '-N', '-B', f'kt_{ds}', '-e', q], capture_output=True, text=True)
    if p.returncode:
        return ('LOI', p.stderr.strip())
    rows = [tuple(chuan(x) for x in ln.split('\t')) for ln in p.stdout.strip('\n').split('\n') if ln != '']
    return sorted(rows)


def sql_trong_stem(stem):
    m = re.search(r'```sql\n(.*?)```', stem, re.S)
    if not m:
        raise ValueError('không thấy khối ```sql trong đề')
    return m.group(1).strip()


def bo_code(o):
    o = o.strip()
    if o.startswith('`') and o.endswith('`'):
        return o.strip('`')
    return o


def kiem_cau(c, maria):
    engines = [('sqlite', chay_sqlite)] + ([('mariadb', chay_maria)] if maria else [])
    for k in c.kiem:
        parts = k.split(None, 2)
        lenh, ds = parts[0], parts[1]
        chi_maria = lenh.endswith('@maria')  # SQLite không có ALL/ANY…: chỉ kiểm trên MariaDB
        lenh = lenh.replace('@maria', '')
        if chi_maria and not maria:
            print(f'  (bỏ qua, cần --mariadb) {c.vitri}')
            continue
        tham = parts[2] if len(parts) > 2 else ''
        cau_sql = tham if tham.upper().startswith(('SELECT', 'WITH', '(')) and lenh != 'chon' else None
        for ten, chay in (engines[1:] if chi_maria else engines):
            if lenh == 'dem':
                kq = chay(ds, cau_sql or sql_trong_stem(c.stem))
                if isinstance(kq, tuple) and kq[0] == 'LOI':
                    raise SystemExit(f'{c.vitri} [{ten}]: lỗi SQL {kq[1]}')
                n = len(kq)
                so = [int(re.sub(r'\D', '', o) or -1) for o in c.opts]
                if so[0] != n or n in so[1:]:
                    raise SystemExit(f'{c.vitri} [{ten}]: truy vấn trả {n} hàng, đáp án ghi {so[0]}')
            elif lenh == 'gt':
                kq = chay(ds, cau_sql or sql_trong_stem(c.stem))
                if isinstance(kq, tuple) or len(kq) != 1 or len(kq[0]) != 1:
                    raise SystemExit(f'{c.vitri} [{ten}]: cần một giá trị, được {kq}')
                if chuan(bo_code(c.opts[0])) != kq[0][0] or any(chuan(bo_code(o)) == kq[0][0] for o in c.opts[1:]):
                    raise SystemExit(f'{c.vitri} [{ten}]: giá trị {kq[0][0]}, đáp án {c.opts[0]}')
            elif lenh == 'kq':  # đáp án là tập kết quả: (a, b), (c, d)  hoặc  a; b; c (mỗi hàng một giá trị)
                kq = chay(ds, cau_sql or sql_trong_stem(c.stem))
                def doc(o):
                    o = bo_code(o)
                    if o.strip() in ('(rỗng)', 'Không có hàng nào', '∅', 'Rỗng'):
                        return []
                    if '(' in o:
                        hang = re.findall(r'\(([^()]*)\)', o)
                    else:
                        hang = o.split(';')
                    return sorted(tuple(chuan(x.strip().strip("'")) for x in h.split(',')) for h in hang)
                if doc(c.opts[0]) != kq or any(doc(o) == kq for o in c.opts[1:]):
                    raise SystemExit(f'{c.vitri} [{ten}]: kết quả {kq}, đáp án {c.opts[0]}')
            elif lenh == 'chon':  # các phương án là câu SQL; đúng = cho cùng kết quả với câu mẫu
                mau = chay(ds, tham)
                if isinstance(mau, tuple):
                    raise SystemExit(f'{c.vitri} [{ten}]: câu mẫu lỗi {mau}')
                kqs = [chay(ds, bo_code(o)) for o in c.opts]
                if kqs[0] != mau:
                    raise SystemExit(f'{c.vitri} [{ten}]: phương án đúng cho {kqs[0]}, mẫu {mau}')
                for o, kq in zip(c.opts[1:], kqs[1:]):
                    if kq == mau:
                        raise SystemExit(f'{c.vitri} [{ten}]: phương án nhiễu cũng cho kết quả đúng trên dữ liệu: {o}')
            elif lenh == 'chay':  # chỉ kiểm câu trong đề chạy được và cho kết quả như ghi trong tham số
                kq = chay(ds, sql_trong_stem(c.stem))
                if str(kq) != tham:
                    raise SystemExit(f'{c.vitri} [{ten}]: {kq}')
            else:
                raise SystemExit(f'{c.vitri}: lệnh kiểm lạ {lenh}')


# ---------------- ghép đề ----------------
def doc_ngan_hang():
    ds = []
    for g in GIAI_DOAN:
        p = os.path.join(HERE, f'cau_{g}.txt')
        if os.path.exists(p):
            ds += doc_txt(p)
    ds += doc_tinh()
    theo_dang = {}
    for c in ds:
        theo_dang.setdefault(c.dang, []).append(c)
    return ds, theo_dang


def ghep(theo_dang, thieu_ok=False):
    can = can_bao_nhieu()
    loi = []
    for d, n in can.items():
        co = len(theo_dang.get(d, []))
        if co < n:
            loi.append(f'{d}: cần {n}, có {co}')
    if loi and not thieu_ok:
        raise SystemExit('Thiếu câu:\n  ' + '\n  '.join(loi))
    dung = {d: 0 for d in can}
    de = []
    for ma, ct in DE:
        cau = []
        for g, dangs in CONG_THUC[ct].items():
            for d in dangs:
                ds = theo_dang.get(d, [])
                if dung[d] < len(ds):
                    cau.append(ds[dung[d]])
                dung[d] += 1
        de.append((ma, ct, cau))
    return de, loi


def tron_de(ma, cau):
    rnd = random.Random(ma)
    cau = cau[:]
    rnd.shuffle(cau)
    # cân bằng vị trí đáp án: câu có thứ tự cố định giữ vị trí, còn lại chia đều A–D
    dem = [0, 0, 0, 0]
    ra = []
    for c in cau:
        if c.thu_tu in ('giu', 'so'):
            if c.thu_tu == 'so':
                opts = sorted(c.opts, key=lambda o: float(re.sub(r'[^\d.]', '', bo_code(o)) or 0))
            elif hasattr(c, 'thu_hien'):
                opts = c.thu_hien
            elif hasattr(c, 'vitri_dap'):
                opts = sorted(c.opts, key=lambda o: (fdgen.NF_OPT + fdgen.MM_OPT).index(o) if o in fdgen.NF_OPT + fdgen.MM_OPT else 0)
            else:
                opts = c.opts
            dap = opts.index(c.opts[0])
            dem[dap] += 1
            ra.append([c, opts, dap])
        else:
            ra.append([c, None, None])
    con = [i for i, x in enumerate(ra) if x[1] is None]
    vitri = []
    can = [10 - x for x in dem]
    while sum(can) < len(con):
        can = [x + 1 for x in can]
    for j in range(4):
        vitri += [j] * max(0, can[j])
    rnd.shuffle(vitri)
    vitri = vitri[:len(con)]
    for i, p in zip(con, vitri):
        c = ra[i][0]
        sai = c.opts[1:]
        rnd.shuffle(sai)
        opts = sai[:p] + [c.opts[0]] + sai[p:]
        ra[i][1], ra[i][2] = opts, p
    return ra


# ---------------- in ----------------
def in_phuong_an(o):
    if '\n' in o:
        return o.replace('\n', '<br>')
    return o


def md_de(ma, ct, ra, khoi=False):
    dem = {}
    for c, _, _ in ra:
        dem[c.gd] = dem.get(c.gd, 0) + 1
    pb = ' · '.join(f'{g} {dem.get(g, 0)}' for g in GIAI_DOAN)
    out = [f'# Đề luyện cuối kỳ CSDL — Mã đề {ma}', '',
           f'Trắc nghiệm 40 câu, mỗi câu **một** đáp án. Gợi ý thời gian: 50 phút, không dùng tài liệu.',
           f'Đáp án và giải thích: `DapAn_DeLuyen_CuoiKy.md` (mục Mã đề {ma}).', '',
           f'Số câu theo giai đoạn ({ct}): {pb}. Thứ tự câu đã xáo như đề trên hệ thống.', '',
           'Quy ước: SQL viết theo chuẩn, chạy được trên MySQL; câu nào phụ thuộc trình SQL thì ghi rõ. '
           'Biểu thức đại số quan hệ viết `π_{…}`, `σ_{…}` (chỉ số trong ngoặc nhọn).', '', '---', '']
    for i, (c, opts, dap) in enumerate(ra, 1):
        if khoi:  # bản HTML/PDF: bọc mỗi câu trong một khối để không bị cắt ngang trang
            out += ['::: cau', '']
        out.append(f'**Câu {i}.** {c.stem}')
        out.append('')
        for j, o in enumerate(opts):
            out.append(f'{CHU[j]}. {in_phuong_an(o)}  ')
        out.append('')
        if khoi:
            out += [':::', '']
    return '\n'.join(out)


def doi_so_phuong_an(c, opts):
    """Lời giải viết "phương án 2" theo thứ tự trong ngân hàng; đổi thành chữ cái A–D đúng với đề đã xáo."""
    goc = getattr(c, 'thu_hien', None) or c.opts
    def chu(n):
        n = int(n)
        return CHU[opts.index(goc[n - 1])] if 1 <= n <= len(goc) else str(n)
    def thay(m):
        dau, ds = m.group(1), m.group(2)
        return dau + ' ' + re.sub(r'[1-4]', lambda x: chu(x.group(0)), ds)
    return re.sub(r'([Pp]hương án) ([1-4](?:(?:, | và )[1-4])*)\b', thay, c.giai)


def md_dap_an(de, loi):
    out = ['# Đáp án 10 đề luyện cuối kỳ (mã 301–310)', '',
           'Sinh bằng `nguon/taoDe.py`; đừng sửa tay file này, sửa ngân hàng câu trong `nguon/` rồi chạy `nguon/build.sh`.', '',
           '**Mức tin cậy.** Đáp án các câu phụ thuộc hàm, khóa, phủ, phân rã, dạng chuẩn do chương trình tính (`fd.py`). '
           'Câu SQL có số hàng / giá trị / kết quả cụ thể đã chạy thật trên dữ liệu trong đề (SQLite và MariaDB). '
           'Các câu lý thuyết do Claude soạn theo slide của cô (ghi số trang) hoặc viết lại từ hai bộ trắc nghiệm của '
           'trường, Phần A giữa kỳ và Test 1–3; mức [C] theo `DeThi/NGUON_PRDP.md`.', '',
           '**Cách dùng.** Làm một đề trong 50 phút rồi chấm. Ghi lại các câu sai theo cột "Dạng" để biết dạng nào '
           'cần ôn lại (mô tả dạng ở bảng cuối file).', '',
           '**Cách ra đề.** Mỗi đề 40 câu, mỗi giai đoạn A–I có 4 hoặc 5 câu. Mỗi giai đoạn có vài dạng **cốt lõi** '
           '(có ở mọi đề) và các dạng **xoay** chia cho ba công thức CT1, CT2, CT3. Làm liền ba đề 301–303 là đã gặp '
           'đủ 73 dạng; các đề sau dùng lại công thức cũ với câu mới (không câu nào lặp lại giữa các đề).', '',
           '| Công thức | Mã đề | Dạng xoay (ngoài dạng cốt lõi) |', '|---|---|---|']
    cot_loi = set.intersection(*[{d for ds in g.values() for d in ds} for g in CONG_THUC.values()])
    for ct, g in CONG_THUC.items():
        mas = ', '.join(str(m) for m, c in DE if c == ct)
        xoay = ', '.join(f'`{d}`' for ds in g.values() for d in ds if d not in cot_loi)
        out.append(f'| {ct} | {mas} | {xoay} |')
    out += ['', 'Dạng cốt lõi: ' + ', '.join(f'`{d}`' for d in DANG if d in cot_loi) + '.', '']
    if loi:
        out += ['> Bản nháp: ngân hàng còn thiếu câu cho ' + '; '.join(loi), '']
    for ma, ct, ra in de:
        out.append(f'## Mã đề {ma} ({ct})')
        out.append('')
        out.append('| Câu | ' + ' | '.join(str(j) for j in range(1, 11)) + ' |')
        out.append('|---|' + '---|' * 10)
        for k in range(0, len(ra), 10):
            out.append(f'| {k + 1}–{k + 10} | ' + ' | '.join(CHU[d] for _, _, d in ra[k:k + 10]) + ' |')
        out.append('')
        for i, (c, opts, dap) in enumerate(ra, 1):
            ng = f' *Nguồn:* {c.nguon}.' if c.nguon else ''
            out.append(f'**{i}. {CHU[dap]}** · `{c.dang}` — {doi_so_phuong_an(c, opts)}{ng}')
            out.append('')
    # bảng phủ dạng
    out += ['## Bảng phủ dạng câu', '',
            'Mỗi ô ghi số câu của dạng đó trong đề. Ba công thức CT1, CT2, CT3 chia nhau các dạng xoay; dạng cốt lõi '
            '(đứng đầu mỗi giai đoạn trong `nguon/congThuc.py`) có ở mọi đề.', '',
            '| Dạng | Nội dung | Slide | ' + ' | '.join(str(ma) for ma, _, _ in de) + ' |',
            '|---|---|---|' + '---|' * len(de)]
    vi = {}
    for ma, ct, ra in de:
        for i, (c, _, _) in enumerate(ra, 1):
            vi[(c.dang, ma)] = i
    for g in GIAI_DOAN:
        out.append(f'| **{g}** | **{GIAI_DOAN[g]}** | |' + ' |' * len(de))
        for d, (mota, sl) in DANG.items():
            if d[0] != g:
                continue
            out.append(f'| `{d}` | {mota} | {sl} | ' + ' | '.join(str(vi.get((d, ma), '')) for ma, _, _ in de) + ' |')
    return '\n'.join(out) + '\n'


def html_de(md, title):
    p = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html'], input=md, capture_output=True, text=True, check=True)
    body = p.stdout
    # chỉ số dưới trong biểu thức đại số quan hệ: π_{A} -> π<sub>A</sub>
    def sub(m):
        t = m.group(1)
        return '<code>' + re.sub(r'_\{([^{}]*)\}', r'<sub>\1</sub>', t) + '</code>'
    body = re.sub(r'<code>(.*?)</code>', sub, body, flags=re.S)
    css = '''
    body{font-family:"DejaVu Serif","FreeSerif",serif;font-size:11pt;line-height:1.35;max-width:none;margin:0}
    h1{font-size:15pt;text-align:center;margin:0 0 6px}
    p{margin:4px 0}
    code{font-family:"DejaVu Sans Mono","DejaVu Sans","FreeSerif",monospace;font-size:9.5pt}
    pre{background:#f6f6f6;break-inside:avoid;padding:4px 8px;margin:4px 0;font-size:9.5pt;white-space:pre-wrap}
    table{border-collapse:collapse;margin:4px 0;font-size:10pt}
    td,th{border:1px solid #999;padding:1px 6px}
    hr{border:0;border-top:1px solid #999}
    table{break-inside:avoid}
    .cau{break-inside:avoid;margin-bottom:6px}
    '''
    return f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>{body}</body></html>'


def main():
    maria = '--mariadb' in sys.argv
    thieu_ok = '--nhap' in sys.argv
    hdir = None
    if '--html' in sys.argv:
        hdir = sys.argv[sys.argv.index('--html') + 1]
    ds, theo_dang = doc_ngan_hang()
    for c in ds:
        kiem_cau(c, maria)
    de, loi = ghep(theo_dang, thieu_ok)
    du = {d: len(v) - can_bao_nhieu().get(d, 0) for d, v in theo_dang.items() if len(v) > can_bao_nhieu().get(d, 0)}
    print(f'{len(ds)} câu trong ngân hàng; dư: {du}' if du else f'{len(ds)} câu trong ngân hàng')
    tron = []
    for ma, ct, cau in de:
        ra = tron_de(ma, cau)
        tron.append((ma, ct, ra))
        md = md_de(ma, ct, ra)
        with open(os.path.join(OUT, f'DeLuyen_CuoiKy_MaDe{ma}.md'), 'w', encoding='utf-8') as f:
            f.write(md)
        if hdir:
            with open(os.path.join(hdir, f'{ma}.html'), 'w', encoding='utf-8') as f:
                f.write(html_de(md_de(ma, ct, ra, khoi=True), f'Đề luyện cuối kỳ CSDL — Mã đề {ma}'))
        vt = [0] * 4
        for _, _, d in ra:
            vt[d] += 1
        print(ma, ct, len(ra), 'câu; đáp án A/B/C/D =', vt)
    with open(os.path.join(OUT, 'DapAn_DeLuyen_CuoiKy.md'), 'w', encoding='utf-8') as f:
        f.write(md_dap_an(tron, loi))
    if loi:
        print('THIẾU:', '; '.join(loi))


if __name__ == '__main__':
    main()
