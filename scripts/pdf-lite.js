// Lightweight PDF for sharing: JPEG pages (much smaller, still 800x5280).
const { PDFDocument } = require('pdf-lib');
const { createCanvas, loadImage } = require('@napi-rs/canvas');
const fs = require('fs');
const path = require('path');

const dir = 'out/chapter-01';
const out = 'out/chapter-01-web.pdf';

(async () => {
  const doc = await PDFDocument.create();
  doc.setTitle('Manhwa - Chapter 1');
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.png')).sort();
  for (const f of files) {
    const img = await loadImage(path.join(dir, f));
    const c = createCanvas(img.width, img.height);
    const ctx = c.getContext('2d');
    ctx.fillStyle = '#05060a';
    ctx.fillRect(0, 0, img.width, img.height);
    ctx.drawImage(img, 0, 0);
    const jpg = await doc.embedJpg(c.toBuffer('image/jpeg', 80));
    const page = doc.addPage([jpg.width, jpg.height]);
    page.drawImage(jpg, { x: 0, y: 0, width: jpg.width, height: jpg.height });
  }
  fs.writeFileSync(out, await doc.save());
  console.log('wrote', out, files.length, 'pages');
})();
