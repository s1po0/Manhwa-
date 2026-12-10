// Each scene is exported as its OWN standalone 800 x 5280 manhwa image.
const { createCanvas, loadImage, GlobalFonts } = require('@napi-rs/canvas');
const fs = require('fs');
const path = require('path');

const W = 800, H = 5280;

GlobalFonts.registerFromPath('assets/fonts/Bangers-Regular.ttf', 'Bangers');
GlobalFonts.registerFromPath('assets/fonts/ComicNeue-Regular.ttf', 'ComicNeue');
GlobalFonts.registerFromPath('assets/fonts/ComicNeue-Bold.ttf', 'ComicNeueBold');

const story = JSON.parse(fs.readFileSync('story/chapter-01.json', 'utf8'));
const outDir = 'out/' + (story.slug || 'chapter-01');

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

function wrap(ctx, text, maxW) {
  const words = text.split(/\s+/);
  const lines = [];
  let line = '';
  for (const w of words) {
    const test = line ? line + ' ' + w : w;
    if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = w; }
    else line = test;
  }
  if (line) lines.push(line);
  return lines;
}

// Fills 800-wide canvas with a blurred, stretched copy of the art (seamless bleed)
function backdrop(ctx, img) {
  ctx.save();
  ctx.filter = 'blur(38px) brightness(0.55) saturate(1.15)';
  const scale = Math.max(W / img.width, H / img.height);
  ctx.drawImage(img, (W - img.width * scale) / 2, (H - img.height * scale) / 2,
                img.width * scale, img.height * scale);
  ctx.restore();

  // fade the bleed to near-black at the very top/bottom
  let g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, 'rgba(5,6,10,0.95)');
  g.addColorStop(0.22, 'rgba(5,6,10,0.10)');
  g.addColorStop(0.78, 'rgba(5,6,10,0.10)');
  g.addColorStop(1, 'rgba(5,6,10,0.95)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, W, H);
}

function drawArt(ctx, img, y, h) {
  const scale = Math.max(W / img.width, h / img.height);
  const dw = img.width * scale, dh = img.height * scale;
  ctx.save();
  ctx.beginPath();
  ctx.rect(0, y, W, h);
  ctx.clip();
  ctx.drawImage(img, (W - dw) / 2, y + (h - dh) / 2, dw, dh);
  ctx.restore();

  // top/bottom blending into the bleed
  let g = ctx.createLinearGradient(0, y, 0, y + h);
  g.addColorStop(0, 'rgba(5,6,10,0.55)');
  g.addColorStop(0.10, 'rgba(5,6,10,0)');
  g.addColorStop(0.90, 'rgba(5,6,10,0)');
  g.addColorStop(1, 'rgba(5,6,10,0.65)');
  ctx.fillStyle = g;
  ctx.fillRect(0, y, W, h);
}

function caption(ctx, b) {
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.65)';
  ctx.shadowBlur = 24;
  ctx.shadowOffsetY = 8;
  roundRect(ctx, b.x, b.y, b.w, b.h, 8);
  ctx.fillStyle = 'rgba(10,12,20,0.93)';
  ctx.fill();
  ctx.restore();

  roundRect(ctx, b.x, b.y, b.w, b.h, 8);
  ctx.strokeStyle = 'rgba(255,214,120,0.45)';
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.fillStyle = '#ffd678';
  ctx.fillRect(b.x, b.y, 6, b.h);

  ctx.fillStyle = '#f4ede0';
  ctx.textAlign = 'left';
  ctx.textBaseline = 'middle';
  let size = b.size || 35;
  ctx.font = `${size}px ComicNeue`;
  let lines = wrap(ctx, b.text, b.w - 60);
  while (lines.length * (size * 1.36) > b.h - 36 && size > 15) {
    size -= 1;
    ctx.font = `${size}px ComicNeue`;
    lines = wrap(ctx, b.text, b.w - 60);
  }
  const lh = size * 1.36;
  const sy = b.y + b.h / 2 - ((lines.length - 1) * lh) / 2;
  lines.forEach((l, i) => ctx.fillText(l, b.x + 28, sy + i * lh));
}

function bubble(ctx, b) {
  const pill = b.shape === 'pill';
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.5)';
  ctx.shadowBlur = 30;
  ctx.shadowOffsetY = 10;
  ctx.beginPath();
  if (pill) ctx.ellipse(b.x + b.w / 2, b.y + b.h / 2, b.w / 2, b.h / 2, 0, 0, Math.PI * 2);
  else {
    const r = 38;
    ctx.moveTo(b.x + r, b.y);
    ctx.arcTo(b.x + b.w, b.y, b.x + b.w, b.y + b.h, r);
    ctx.arcTo(b.x + b.w, b.y + b.h, b.x, b.y + b.h, r);
    ctx.arcTo(b.x, b.y + b.h, b.x, b.y, r);
    ctx.arcTo(b.x, b.y, b.x + b.w, b.y, r);
    ctx.closePath();
    if (b.tail !== false) {
      ctx.moveTo(b.x + b.w * 0.40, b.y + b.h - 4);
      ctx.lineTo(b.x + b.w * 0.50, b.y + b.h + 46);
      ctx.lineTo(b.x + b.w * 0.60, b.y + b.h - 4);
      ctx.closePath();
    }
  }
  ctx.fillStyle = '#ffffff';
  ctx.fill();
  ctx.restore();

  ctx.beginPath();
  if (pill) ctx.ellipse(b.x + b.w / 2, b.y + b.h / 2, b.w / 2 - 3, b.h / 2 - 3, 0, 0, Math.PI * 2);
  else {
    const r = 38;
    ctx.moveTo(b.x + r, b.y);
    ctx.arcTo(b.x + b.w, b.y, b.x + b.w, b.y + b.h, r);
    ctx.arcTo(b.x + b.w, b.y + b.h, b.x, b.y + b.h, r);
    ctx.arcTo(b.x, b.y + b.h, b.x, b.y, r);
    ctx.arcTo(b.x, b.y, b.x + b.w, b.y, r);
    ctx.closePath();
  }
  ctx.strokeStyle = '#0b0d16';
  ctx.lineWidth = 5;
  ctx.stroke();

  const bold = !!b.emph;
  ctx.fillStyle = '#0b0d16';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  let size = b.size || 38;
  ctx.font = `${size}px ${bold ? 'ComicNeueBold' : 'ComicNeue'}`;
  const maxW = b.w - 84;
  let lines = wrap(ctx, b.text, maxW);
  while (lines.length * (size * 1.3) > b.h - 56 && size > 14) {
    size -= 1;
    ctx.font = `${size}px ${bold ? 'ComicNeueBold' : 'ComicNeue'}`;
    lines = wrap(ctx, b.text, maxW);
  }
  const lh = size * 1.3;
  const sy = b.y + b.h / 2 - ((lines.length - 1) * lh) / 2;
  lines.forEach((l, i) => ctx.fillText(l, b.x + b.w / 2, sy + i * lh));
}

function label(ctx, b) {
  ctx.save();
  ctx.fillStyle = b.color || '#fff';
  ctx.textAlign = b.align || 'left';
  ctx.textBaseline = 'middle';
  ctx.font = `${b.size || 26}px ${b.font || 'Bangers'}`;
  ctx.shadowColor = 'rgba(0,0,0,0.7)';
  ctx.shadowBlur = 12;
  if (b.spacing) {
    const chars = [...b.text];
    const total = chars.reduce((a, c) => a + ctx.measureText(c).width + b.spacing, 0);
    let cx = b.align === 'center' ? b.x - total / 2 : b.x;
    for (const c of chars) { ctx.fillText(c, cx, b.y); cx += ctx.measureText(c).width + b.spacing; }
  } else ctx.fillText(b.text, b.x, b.y);
  ctx.restore();
}

function sfx(ctx, b) {
  ctx.save();
  ctx.translate(b.x, b.y);
  ctx.rotate((b.rot || 0) * Math.PI / 180);
  ctx.font = `${b.size || 90}px Bangers`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.lineWidth = 12;
  ctx.lineJoin = 'round';
  ctx.strokeStyle = '#0b0d16';
  ctx.strokeText(b.text, 0, 0);
  const g = ctx.createLinearGradient(0, -45, 0, 45);
  g.addColorStop(0, b.c1 || '#fff6bd');
  g.addColorStop(1, b.c2 || '#ffb703');
  ctx.fillStyle = g;
  ctx.fillText(b.text, 0, 0);
  ctx.restore();
}

(async () => {
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  for (const scene of story.scenes) {
    const canvas = createCanvas(W, H);
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = '#05060a';
    ctx.fillRect(0, 0, W, H);

    const img = await loadImage(path.join('assets', story.folder, scene.src));
    backdrop(ctx, img);
    drawArt(ctx, img, scene.artY, scene.artH);

    for (const b of scene.blocks) {
      if (b.type === 'caption') caption(ctx, b);
      else if (b.type === 'bubble') bubble(ctx, b);
      else if (b.type === 'label') label(ctx, b);
      else if (b.type === 'sfx') sfx(ctx, b);
    }

    const out = path.join(outDir, scene.out);
    fs.writeFileSync(out, canvas.toBuffer('image/png'));
    console.log('wrote', out, `${W}x${H}`);
  }
})();
