// Packs the 800x5280 strips into a single PDF (one strip per page, exact DPI match).
const { PDFDocument } = require('pdf-lib');
const fs = require('fs');
const path = require('path');

const dir = 'out/chapter-01';
const out = 'out/chapter-01.pdf';

(async () => {
  const doc = await PDFDocument.create();
  doc.setTitle('Manhwa - Chapter 1: Crossing Through the White Light');
  doc.setAuthor('Manhwa');
  doc.setSubject('Vertical manhwa strips, Her Summon art style');

  const files = fs.readdirSync(dir).filter(f => f.endsWith('.png')).sort();
  for (const f of files) {
    const png = await doc.embedPng(fs.readFileSync(path.join(dir, f)));
    const page = doc.addPage([png.width, png.height]); // 1pt = 1px -> 800x5280
    page.drawImage(png, { x: 0, y: 0, width: png.width, height: png.height });
  }
  fs.writeFileSync(out, await doc.save());
  console.log('wrote', out, files.length, 'pages');
})();
