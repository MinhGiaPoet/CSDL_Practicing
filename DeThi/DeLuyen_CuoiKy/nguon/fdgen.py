# Sinh và kiểm câu phụ thuộc hàm / chuẩn hóa từ đặc tả trong cauTinh.py.
# Đáp án luôn tính bằng chương trình (fd.py của bộ đề giữa kỳ); phương án viết tay cũng được kiểm.
import os, sys, random
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'DeLuyen_GiuaKy', 'nguon'))
from fd import closure, keys, mincover, implies, split, proj, preserves, lossless, equiv, S  # noqa: E402


class LoiDe(Exception):
    pass


# ---------- đọc và in ----------
def pF(s):
    """'A>B AB>CD' -> [(frozenset('A'), frozenset('B')), ...]"""
    out = []
    for p in s.split():
        l, r = p.split('>')
        out.append((S(l), S(r)))
    return out


def pD(s):
    """'AB|BCD' -> [frozenset('AB'), frozenset('BCD')]"""
    return [S(x) for x in s.split('|')]


class Ve:
    """In thuộc tính theo thứ tự của R, có thể đổi chữ cái thành tên thật."""
    def __init__(self, R, ten=None, qh='R'):
        self.R = R
        self.ten = dict(zip(R, ten.split(','))) if ten else None
        self.qh = qh

    def ds(self, X):
        return [a for a in self.R if a in X]

    def tap(self, X):  # {A, B, C}
        return '{' + ', '.join(self.ten[a] if self.ten else a for a in self.ds(X)) + '}'

    def lien(self, X):  # AB  hoặc  MaSV, MaMH
        if self.ten:
            return ', '.join(self.ten[a] for a in self.ds(X))
        return ''.join(self.ds(X))

    def pt(self, fd):
        l, r = fd
        return f'{self.lien(l)} → {self.lien(r)}'

    def F(self, F):
        return '{' + ('; ' if self.ten else ', ').join(self.pt(f) for f in F) + '}'

    def luocdo(self, X=None, ten=None):
        X = self.R if X is None else X
        return f"{ten or self.qh}({', '.join(self.ten[a] if self.ten else a for a in self.ds(X))})"

    def phanra(self, D):
        return ', '.join(self.luocdo(X, f'R{i + 1}') for i, X in enumerate(D))

    def dskhoa(self, K):
        return '; '.join(self.tap(k) for k in sorted(K, key=lambda k: (len(k), self.ds(k))))


# ---------- tính toán ----------
def vet_bao_dong(X, F):
    """Trả về (bao đóng, danh sách FD đã dùng theo thứ tự)."""
    X = set(X); dung = []
    ch = True
    while ch:
        ch = False
        for l, r in F:
            if l <= X and not r <= X:
                X |= r; dung.append((l, r)); ch = True
    return S(X), dung


def la_bcnf(Ri, F):
    Ri = S(Ri)
    for k in range(1, len(Ri)):
        for X in combinations(sorted(Ri), k):
            X = S(X); cl = closure(X, F) & Ri
            if cl != X and cl != Ri:
                return False, (X, cl - X)
    return True, None


def dang_chuan(R, F):
    """Trả về ('BCNF'|'3NF'|'2NF'|'1NF', lý do)."""
    R = S(R); K = keys(R, F); prime = S(set().union(*K))
    Fs = [(l, r) for l, r in split(F) if not r <= l]
    vp_bcnf = [(l, r) for l, r in Fs if closure(l, F) != R]
    if not vp_bcnf:
        return 'BCNF', K, prime, None
    vp_3nf = [(l, r) for l, r in vp_bcnf if not r <= prime]
    if not vp_3nf:
        return '3NF', K, prime, vp_bcnf[0]
    for k in K:
        for n in range(1, len(k)):
            for Sx in combinations(sorted(k), n):
                Sx = S(Sx); them = (closure(Sx, F) - Sx) - prime
                if them:
                    return '1NF', K, prime, (Sx, S(sorted(them)[:1]))
    return '2NF', K, prime, vp_3nf[0]


def la_phu_toi_thieu(G, F):
    if not equiv(G, F):
        return False
    if any(len(r) != 1 for _, r in G):
        return False
    for i, (l, r) in enumerate(G):
        rest = G[:i] + G[i + 1:]
        if implies(rest, l, r):
            return False
        if len(l) > 1 and any(r <= closure(l - {a}, G) for a in l):
            return False
    return True


def tong_hop_3nf(R, F):
    mc = mincover(F)
    nhom = {}
    for l, r in mc:
        nhom.setdefault(l, set()).update(r)
    sch = [S(l | r) for l, r in nhom.items()]
    sch = [x for x in sch if not any(x < y for y in sch)]
    sch = list(dict.fromkeys(sch))
    K = keys(R, F)
    if not any(k <= x for x in sch for k in K):
        sch.append(sorted(K, key=lambda k: (len(k), sorted(k)))[0])
    return set(sch), mc


# ---------- sinh câu ----------
NF_OPT = ['1NF (chưa đạt 2NF)', '2NF (chưa đạt 3NF)', '3NF (chưa đạt BCNF)', 'BCNF']
MM_OPT = ['Không mất mát và bảo toàn phụ thuộc', 'Không mất mát nhưng không bảo toàn phụ thuộc',
          'Mất mát nhưng bảo toàn phụ thuộc', 'Mất mát và không bảo toàn phụ thuộc']


def mo_dau(v, F, sp):
    if sp.get('mo'):
        return sp['mo']
    return f"Cho lược đồ quan hệ {v.luocdo()} với tập phụ thuộc hàm F = {v.F(F)}."


def giai_bd(v, X, F):
    cl, dung = vet_bao_dong(X, F)
    if not dung:
        return f"Không FD nào có vế trái nằm trong {v.tap(X)} ⇒ {v.tap(X)}⁺ = {v.tap(X)}."
    buoc = '; '.join(v.pt(f) for f in dung)
    return f"Từ {v.tap(X)} lần lượt dùng {buoc} ⇒ {v.tap(X)}⁺ = {v.tap(cl)}."


def giai_khoa(v, R, F):
    K = keys(R, F)
    phai = set(R)
    for l, r in F:
        phai -= set(r)
    s = ''
    if phai:
        s = f"Thuộc tính không nằm ở vế phải nào ({v.lien(S(phai))}) có trong mọi khóa. "
    return s + f"Khóa ứng viên: {v.dskhoa(K)}."


def tao(sp, rnd):
    """Trả về dict(stem, opts (đầu là đúng), giai, thu_tu)."""
    loai = sp['loai']
    if 'F' in sp['R']:  # tránh trùng tên thuộc tính F với tập phụ thuộc hàm F: đổi thành G
        tr = str.maketrans('F', 'G')
        sp = {k: (v.translate(tr) if k in ('R', 'F', 'X', 'K', 'S', 'D', 'fd') else
                  [o.translate(tr) for o in v] if k == 'opts' else v) for k, v in sp.items()}
    R = sp['R']; F = pF(sp['F']); v = Ve(R, sp.get('ten'), sp.get('qh', 'R'))
    mo = mo_dau(v, F, sp)
    Rs = S(R)

    if loai == 'bd':
        X = S(sp['X']); cl = closure(X, F)
        if 'opts' in sp:
            cands = [S(o) for o in sp['opts']]
            if cands[0] != cl or any(c == cl for c in cands[1:]):
                raise LoiDe(f"bd: phương án sai, X+ = {sorted(cl)}")
        else:
            c = []
            # một lượt từ X ban đầu
            c.append(S(set(X).union(*[r for l, r in F if l <= X])))
            # bỏ quên FD vế trái nhiều thuộc tính
            c.append(closure(X, [f for f in F if len(f[0]) == 1]))
            # dùng FD khi vế trái chưa đủ
            for l, r in F:
                if not l <= cl and l & cl:
                    c.append(closure(cl | r, F)); break
            _, dung = vet_bao_dong(X, F)
            if dung:
                c.append(S(cl - (dung[-1][1] - X)))
            ngoai = [a for a in R if a not in cl]
            if ngoai:
                c.append(S(cl | {rnd.choice(ngoai)}))
            them = [a for a in cl if a not in X]
            for a in them:
                c.append(S(cl - {a}))
            c.append(X)
            cands = [cl]
            for x in c:
                if x not in cands and X <= x:
                    cands.append(x)
            if len(cands) < 4:
                raise LoiDe('bd: không đủ phương án nhiễu')
            cands = cands[:4]
        opts = [v.tap(x) for x in cands]
        stem = f"{mo} Bao đóng {v.tap(X)}⁺ là:"
        return dict(stem=stem, opts=opts, giai=giai_bd(v, X, F))

    if loai == 'khoa1':
        K = keys(R, F)
        if 'opts' in sp:
            cands = [S(o) for o in sp['opts']]
        else:
            k0 = S(sp['K']) if 'K' in sp else K[0]
            if k0 not in K:
                raise LoiDe('khoa1: K không phải khóa')
            sieu = [S(k0 | {a}) for a in R if a not in k0]
            khong = []
            for n in (len(k0), len(k0) + 1, len(k0) - 1):
                for c in combinations(R, n):
                    c = S(c)
                    if n > 0 and closure(c, F) != Rs:
                        khong.append(c)
            khong.sort(key=lambda c: (-len(closure(c, F)), rnd.random()))
            cands = [k0, rnd.choice(sieu)] + khong[:2]
        dung = [c for c in cands if c in K]
        if len(dung) != 1 or cands[0] not in K:
            raise LoiDe(f'khoa1: cần đúng 1 khóa, khóa = {K}')
        opts = [v.tap(x) for x in cands]
        stem = sp.get('hoi', f"{mo} Tập thuộc tính nào sau đây là một khóa ứng viên của R?")
        giai = giai_khoa(v, R, F)
        for c in cands[1:]:
            cl = closure(c, F)
            giai += f" {v.tap(c)}: " + ("siêu khóa nhưng không tối thiểu." if cl == Rs else f"bao đóng {v.tap(cl)} ≠ R.")
        return dict(stem=stem, opts=opts, giai=giai)

    if loai == 'khoaN':
        K = set(keys(R, F))
        if 'opts' not in sp:
            raise LoiDe('khoaN cần opts')
        cands = [set(S(x) for x in o.split('|')) for o in sp['opts']]
        if cands[0] != K or any(c == K for c in cands[1:]):
            raise LoiDe(f'khoaN: khóa = {[sorted(k) for k in K]}')
        opts = [v.dskhoa(c) for c in cands]
        stem = f"{mo} Tập tất cả các khóa ứng viên của R là:"
        return dict(stem=stem, opts=opts, giai=giai_khoa(v, R, F))

    if loai == 'sokhoa':
        K = keys(R, F)
        if not 1 <= len(K) <= 4:
            raise LoiDe('sokhoa: số khóa ngoài 1..4')
        opts = [str(len(K))] + [str(i) for i in range(1, 5) if i != len(K)]
        stem = f"{mo} R có bao nhiêu khóa ứng viên?"
        return dict(stem=stem, opts=opts, giai=giai_khoa(v, R, F), thu_tu='so')

    if loai in ('sd', 'ksd'):
        cands = [pF(o)[0] for o in sp['opts']]
        kq = [implies(F, l, r) for l, r in cands]
        if loai == 'sd' and (not kq[0] or any(kq[1:])):
            raise LoiDe(f'sd: {kq}')
        if loai == 'ksd' and (kq[0] or not all(kq[1:])):
            raise LoiDe(f'ksd: {kq}')
        opts = [v.pt(f) for f in cands]
        hoi = 'suy ra được' if loai == 'sd' else '**KHÔNG** suy ra được'
        stem = f"{mo} Phụ thuộc hàm nào sau đây {hoi} từ F?"
        giai = []
        for (l, r), k in zip(cands, kq):
            giai.append(f"{v.tap(l)}⁺ = {v.tap(closure(l, F))} nên {v.pt((l, r))} " + ('suy ra được' if k else 'không suy ra được'))
        return dict(stem=stem, opts=opts, giai='; '.join(giai) + '.')

    if loai == 'dthua':
        cands = [pF(o)[0] for o in sp['opts']]
        Fs = F
        kq = []
        for f in cands:
            if f not in Fs:
                raise LoiDe('dthua: phương án không thuộc F')
            rest = [g for g in Fs if g != f]
            kq.append(implies(rest, *f))
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'dthua: {kq}')
        f = cands[0]; rest = [g for g in Fs if g != f]
        stem = f"{mo} Phụ thuộc hàm nào dư thừa trong F (bỏ đi vẫn suy ra được từ các phụ thuộc còn lại)?"
        giai = (f"Bỏ {v.pt(f)}, tính {v.tap(f[0])}⁺ theo phần còn lại được {v.tap(closure(f[0], rest))} ⊇ {v.tap(f[1])} nên nó dư thừa."
                " Bỏ một trong các phụ thuộc còn lại thì không suy ra lại được.")
        return dict(stem=stem, opts=opts_pt(v, cands), giai=giai)

    if loai == 'tthua':
        fd = pF(sp['fd'])[0]
        l, r = fd
        if fd not in F:
            raise LoiDe('tthua: fd không thuộc F')
        thua = [a for a in R if a in l and r <= closure(l - {a}, F)]
        if len(thua) != 1:
            raise LoiDe(f'tthua: thuộc tính thừa = {thua}')
        a = thua[0]
        con = [b for b in R if b in l and b != a]
        opts = [v.lien(S(a))] + [v.lien(S(b)) for b in con]
        opts.append('Không có thuộc tính nào thừa')
        if len(opts) < 4:
            opts.append(f"Cả {' và '.join(v.lien(S(b)) for b in v.ds(l))} đều thừa")
        opts = opts[:4]
        if len(opts) < 4:
            raise LoiDe('tthua: thiếu phương án')
        stem = f"{mo} Thuộc tính nào thừa ở vế trái của {v.pt(fd)}?"
        giai = f"{v.tap(l - {a})}⁺ = {v.tap(closure(l - {a}, F))} đã chứa {v.lien(r)}, nên {v.lien(S(a))} thừa."
        for b in con:
            giai += f" Bỏ {v.lien(S(b))}: {v.tap(l - {b})}⁺ = {v.tap(closure(l - {b}, F))} không chứa {v.lien(r)}."
        return dict(stem=stem, opts=opts, giai=giai, thu_tu='giu' if sp.get('giu') else None)

    if loai == 'phu':
        cands = [pF(o) for o in sp['opts']]
        kq = [la_phu_toi_thieu(G, F) for G in cands]
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'phu: {kq}, mincover = {[(sorted(l), sorted(r)) for l, r in mincover(F)]}')
        for G in cands[1:]:
            if la_phu_toi_thieu(split(G), F):
                raise LoiDe('phu: phương án nhiễu chỉ khác cách viết gộp vế phải')
        opts = [v.F(G) for G in cands]
        stem = f"{mo} Phủ tối thiểu của F (vế phải một thuộc tính) là:"
        giai = sp.get('giai', '') or 'Tách vế phải, bỏ thuộc tính thừa ở vế trái, bỏ phụ thuộc dư thừa.'
        return dict(stem=stem, opts=opts, giai=giai)

    if loai == 'chieu':
        Ssub = S(sp['S'])
        cands = [pF(o)[0] for o in sp['opts']]
        kq = [(l | r) <= Ssub and implies(F, l, r) for l, r in cands]
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'chieu: {kq}')
        stem = f"{mo} Phụ thuộc hàm nào sau đây thuộc phép chiếu π_{{{v.lien(Ssub)}}}(F) (tập FD suy ra từ F, cả hai vế nằm trong {v.tap(Ssub)})?"
        giai = []
        for (l, r), k in zip(cands, kq):
            giai.append(f"{v.tap(l)}⁺ = {v.tap(closure(l, F))}")
        return dict(stem=stem, opts=opts_pt(v, cands), giai='; '.join(giai) + f'. Chỉ {v.pt(cands[0])} suy ra được.')

    if loai == 'nf':
        nf, K, prime, ly = dang_chuan(R, F)
        i = ['1NF', '2NF', '3NF', 'BCNF'].index(nf)
        opts = [NF_OPT[i]] + [o for j, o in enumerate(NF_OPT) if j != i]
        stem = sp.get('hoi') or f"{mo} Dạng chuẩn cao nhất mà {v.qh} đạt được là:"
        g = f"Khóa: {v.dskhoa(K)}; thuộc tính khóa: {v.lien(prime)}."
        if nf == 'BCNF':
            g += ' Mọi FD có vế trái là siêu khóa ⇒ BCNF.'
        elif nf == '3NF':
            g += f" {v.pt(ly)}: vế trái không là siêu khóa nhưng vế phải là thuộc tính khóa ⇒ đạt 3NF, không đạt BCNF."
        elif nf == '2NF':
            g += f" Không có phụ thuộc bộ phận; {v.pt(ly)} có vế trái không là siêu khóa, vế phải không khóa (bắc cầu) ⇒ đạt 2NF, không đạt 3NF."
        else:
            g += f" {v.lien(ly[1])} không khóa phụ thuộc vào {v.tap(ly[0])}, một phần của khóa ⇒ phụ thuộc bộ phận, không đạt 2NF."
        return dict(stem=stem, opts=opts, giai=g, thu_tu='giu', dap=i)

    if loai == 'mm2':
        D = pD(sp['D'])
        ll = lossless(R, F, D); pr = preserves(F, D)
        i = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(ll, pr)]
        opts = [MM_OPT[i]] + [o for j, o in enumerate(MM_OPT) if j != i]
        stem = f"{mo} Phân rã R thành {v.phanra(D)} có tính chất nào?"
        g = giai_mm(v, R, F, D, ll) + ' ' + giai_bt(v, F, D, pr)
        return dict(stem=stem, opts=opts, giai=g, thu_tu='giu', dap=i)

    if loai in ('mmchon', 'btchon'):
        cands = [pD(o) for o in sp['opts']]
        f = (lambda D: lossless(R, F, D)) if loai == 'mmchon' else (lambda D: preserves(F, D))
        kq = [f(D) for D in cands]
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'{loai}: {kq}')
        opts = [v.phanra(D) for D in cands]
        hoi = 'là phân rã không mất mát (kết nối không mất mát)' if loai == 'mmchon' else 'bảo toàn phụ thuộc'
        stem = f"{mo} Phân rã nào sau đây {hoi}?"
        if loai == 'mmchon':
            g = ' '.join(giai_mm(v, R, F, D, k, ngan=True) for D, k in zip(cands, kq))
        else:
            g = ' '.join(giai_bt(v, F, D, k, ngan=True) for D, k in zip(cands, kq))
        return dict(stem=stem, opts=opts, giai=g)

    if loai == 'bcnf':
        cands = [pD(o) for o in sp['opts']]
        kq = []
        for D in cands:
            kq.append(lossless(R, F, D) and all(la_bcnf(x, F)[0] for x in D) and S(set().union(*D)) == Rs)
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'bcnf: {kq}')
        opts = [v.phanra(D) for D in cands]
        stem = f"{mo} Phân rã nào sau đây vừa không mất mát vừa có mọi lược đồ con đạt BCNF?"
        g = []
        for D in cands:
            if not lossless(R, F, D):
                g.append(f"{v.phanra(D)} mất mát")
                continue
            bad = [(x, la_bcnf(x, F)[1]) for x in D if not la_bcnf(x, F)[0]]
            if bad:
                x, (X, Y) = bad[0]
                g.append(f"{v.phanra(D)}: lược đồ {v.lien(x)} còn {v.lien(X)} → {v.lien(Y)} với {v.lien(X)} không là siêu khóa")
            else:
                g.append(f"{v.phanra(D)} đúng")
        return dict(stem=stem, opts=opts, giai=(sp.get('giai', '') + ' ' + '; '.join(g) + '.').strip())

    if loai == 't3nf':
        kq, mc = tong_hop_3nf(R, F)
        cands = [set(pD(o)) for o in sp['opts']]
        if cands[0] != kq or any(c == kq for c in cands[1:]):
            raise LoiDe(f't3nf: kết quả = {[sorted(x) for x in kq]}')
        opts = [v.phanra(sorted(c, key=lambda x: v.ds(x))) for c in cands]
        stem = f"{mo} Áp dụng thuật toán tổng hợp 3NF (từ phủ tối thiểu, gộp các FD cùng vế trái, thêm lược đồ chứa khóa nếu chưa có) thu được:"
        g = f"Phủ tối thiểu: {v.F(mc)}; khóa: {v.dskhoa(keys(R, F))}. " + sp.get('giai', '')
        return dict(stem=stem, opts=opts, giai=g)

    if loai == 'skn':
        K = keys(R, F); prime = S(set().union(*K))
        hoi = sp['hoi']
        if hoi == 'sieu':  # tập nào là siêu khóa nhưng không phải khóa
            cands = [S(o) for o in sp['opts']]
            kq = [closure(c, F) == Rs and c not in K for c in cands]
            stem = f"{mo} Tập nào sau đây là siêu khóa nhưng **không** là khóa ứng viên?"
            opts = [v.tap(c) for c in cands]
        elif hoi == 'khoa_tt':  # tập thuộc tính khóa
            cands = [S(o) for o in sp['opts']]
            kq = [c == prime for c in cands]
            stem = f"{mo} Tập các thuộc tính khóa (thuộc ít nhất một khóa ứng viên) là:"
            opts = [v.tap(c) for c in cands]
        else:
            raise LoiDe('skn: hoi?')
        if not kq[0] or any(kq[1:]):
            raise LoiDe(f'skn: {kq}; khóa {K}')
        return dict(stem=stem, opts=opts, giai=giai_khoa(v, R, F) + ' ' + sp.get('giai', ''))

    raise LoiDe('loại không biết: ' + loai)


def opts_pt(v, cands):
    return [v.pt(f) for f in cands]


def giai_mm(v, R, F, D, ll, ngan=False):
    if len(D) == 2:
        a, b = D; g = a & b
        if not g:
            return f"{v.phanra(D)}: giao rỗng ⇒ mất mát."
        cl = closure(g, F)
        if ll:
            con = a if a <= cl else b
            return f"Giao {v.tap(g)}, {v.tap(g)}⁺ = {v.tap(cl)} ⊇ {v.lien(con)} ⇒ không mất mát (định lý Heath)."
        return f"{v.phanra(D) + ': ' if ngan else ''}giao {v.tap(g)}, {v.tap(g)}⁺ = {v.tap(cl)} không chứa trọn lược đồ con nào ⇒ mất mát."
    return f"{v.phanra(D)}: kiểm tra bằng bảng (chase) ⇒ {'không mất mát' if ll else 'mất mát'}."


def giai_bt(v, F, D, pr, ngan=False):
    mat = []
    G = [fd for Ri in D for fd in proj(F, Ri)]
    for l, r in split(F):
        if not implies(G, l, r):
            mat.append((l, r))
    tien = v.phanra(D) + ': ' if ngan else ''
    if pr:
        return f"{tien}mọi FD của F suy ra được từ các phép chiếu ⇒ bảo toàn phụ thuộc."
    return f"{tien}{'mất' if ngan else 'Mất'} {v.pt(mat[0])} ⇒ không bảo toàn phụ thuộc."
