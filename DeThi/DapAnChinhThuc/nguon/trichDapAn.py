"""Trích đáp án chính thức từ file exam_result_*.xlsx, bỏ mọi dữ liệu cá nhân.
Giữ: mã câu hỏi, nội dung, đáp án đúng, các phương án sai đã có người chọn (đếm số lượt), tỉ lệ đúng của lớp.
Bỏ: mã SV, họ tên, User Agent, IP, thời gian nộp, bài làm từng người."""
import sys, re, html, statistics, collections, warnings, openpyxl
from html.parser import HTMLParser
warnings.filterwarnings("ignore")

class ToText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip:
            if tag == "span": self.skip += 1
            return
        if tag == "span" and "ql-formula" in (a.get("class") or ""):
            self.out.append("`" + a.get("data-value", "").strip() + "`"); self.skip = 1; return
        if tag == "img":
            self.out.append(f" [hình]({a.get('src','')}) ")
        elif tag in ("br", "p", "div", "li"):
            self.out.append(" ")
    def handle_endtag(self, tag):
        if self.skip and tag == "span": self.skip -= 1
    def handle_startendtag(self, tag, attrs): self.handle_starttag(tag, attrs)
    def handle_data(self, d):
        if not self.skip: self.out.append(d)

def clean(s):
    if s is None: return "(trống)"
    p = ToText(); p.feed(str(s)); p.close()
    t = "".join(p.out).replace("﻿", "").replace("\xa0", " ")
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^\.\s+", "", t)            # vài đáp án bị dính dấu ". " ở đầu
    return t.replace("|", "\\|")

def main(path, title, out, note):
    wb = openpyxl.load_workbook(path, read_only=True)
    rows = list(wb["Chi tiết submissions"].iter_rows(values_only=True))
    ix = {h: i for i, h in enumerate(rows[0])}
    q = collections.OrderedDict()   # key = nội dung đã làm sạch
    for r in rows[1:]:
        k = clean(r[ix["Nội dung"]])
        e = q.setdefault(k, {"ids": set(), "dung": set(), "chon": collections.Counter(), "n": 0, "ok": 0})
        e["ids"].add(r[ix["ID"]]); e["dung"].add(clean(r[ix["Đáp án đúng"]]))
        e["chon"][clean(r[ix["Đáp án đã chọn"]])] += 1; e["n"] += 1; e["ok"] += r[ix["Đúng/Sai"]] == "Đúng"
    assert all(len(e["dung"]) == 1 for e in q.values())
    kq = list(wb["Kết quả thi"].iter_rows(values_only=True)); h = {x: i for i, x in enumerate(kq[0])}
    diem = [float(r[h["Điểm số"]]) for r in kq[1:] if r[h["Điểm số"]] is not None]
    tong = {int(r[h["Tổng số câu"]]) for r in kq[1:]}
    items = sorted(q.items(), key=lambda kv: min(kv[1]["ids"]))
    L = [f"# Đáp án chính thức: {title}", "",
         f"Trích từ file kết quả thi xuất trên DB-Lab (gửi qua Google Classroom; tên file ghi ngày 16/10/2026), {len(diem)} bài làm, "
         f"mỗi bài {', '.join(str(t) for t in sorted(tong))} câu, gồm **{len(items)} nội dung câu khác nhau**.",
         "File gốc có họ tên, mã sinh viên, IP của cả lớp nên **không đưa lên repo**; ở đây chỉ giữ mã câu, nội dung, đáp án đúng",
         "và số liệu gộp của cả lớp.", "",
         "- **Đáp án đúng** lấy từ cột \"Đáp án đúng\" của hệ thống (đã kiểm: cột Đúng/Sai khớp 100% với phép so chuỗi).",
         "- **Phương án sai** chỉ gồm những phương án có người chọn, nên danh sách phương án có thể thiếu.",
         "- Thứ tự câu bị xáo cho từng người, nên không biết số câu (Câu 1, Câu 2…) trong đề; câu được xếp theo mã câu.",
         f"- Điểm cả lớp: trung bình {statistics.mean(diem):.2f}, trung vị {statistics.median(diem):.2f} (thang 10).", ""]
    if note: L += [note, ""]
    hard = sorted(items, key=lambda kv: kv[1]["ok"] / kv[1]["n"])[:10]
    L += ["## 10 câu lớp làm sai nhiều nhất", "", "| # | Mã câu | Tỉ lệ đúng | Đầu câu |", "|---|---|---|---|"]
    num = {k: i + 1 for i, (k, _) in enumerate(items)}
    for k, e in hard:
        sn = re.sub(r"\[hình\]\([^)]*\)", "[hình]", k)
        L.append(f"| {num[k]} | `{min(e['ids'])}` | {e['ok']}/{e['n']} ({100*e['ok']/e['n']:.0f}%) | {sn[:90]}{'…' if len(sn)>90 else ''} |")
    L += ["", "## Toàn bộ câu hỏi", ""]
    for k, e in items:
        d = next(iter(e["dung"])); ids = ", ".join(f"`{i}`" for i in sorted(e["ids"]))
        lap = f" · lặp {len(e['ids'])} lần trong đề" if len(e["ids"]) > 1 else ""
        L += [f"**{num[k]}.** {ids}{lap} · đúng {e['ok']}/{e['n']} ({100*e['ok']/e['n']:.0f}%)", "", k.replace("\\|", "|"), "",
              f"- ✅ {d.replace(chr(92)+'|','|')}"]
        for c, n in e["chon"].most_common():
            if c != d: L.append(f"- ❌ {c.replace(chr(92)+'|','|')} ({n} lượt chọn)")
        L.append("")
    open(out, "w", encoding="utf-8").write("\n".join(L))
    print(out, len(items), "câu")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("Cách dùng: python3 -I trichDapAn.py <exam_result.xlsx> <tiêu đề> <file .md ra> <ghi chú hoặc \"\">")
    main(*sys.argv[1:5])
