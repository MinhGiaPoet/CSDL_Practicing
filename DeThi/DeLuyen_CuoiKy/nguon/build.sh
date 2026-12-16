#!/bin/sh
# Sinh lại 10 đề luyện cuối kỳ (mã 301–310): kiểm đáp án, ghi .md, đáp án và bản PDF.
# Cần: python3, pandoc, node + playwright (Chromium). Thêm --mariadb để kiểm thêm câu SQL trên MariaDB
# (cần `service mariadb start`; các câu dùng ALL/ANY chỉ kiểm được trên MariaDB vì SQLite không có).
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
python3 -B taoDe.py --html "$T" "$@"
node inPdf.js "$T" ..
rm -rf "$T"
echo "Xong: ../DeLuyen_CuoiKy_MaDe*.md, .pdf và ../DapAn_DeLuyen_CuoiKy.md"
