// In các tệp HTML (do taoDe.py --html sinh) ra PDF bằng Chromium của Playwright.
// Dùng: node inPdf.js <thư mục html> <thư mục ra>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const f of fs.readdirSync(src).filter(f => f.endsWith('.html')).sort()) {
    const ma = path.basename(f, '.html');
    await page.goto('file://' + path.resolve(src, f));
    await page.pdf({
      path: path.join(out, `DeLuyen_CuoiKy_MaDe${ma}.pdf`), format: 'A4',
      margin: { top: '16mm', bottom: '16mm', left: '16mm', right: '16mm' },
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-size:8pt;width:100%;text-align:center;font-family:DejaVu Sans">Mã đề ${ma} — Trang <span class="pageNumber"></span>/<span class="totalPages"></span></div>`,
    });
  }
  await browser.close();
})();
