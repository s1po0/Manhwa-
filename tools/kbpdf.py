#!/usr/bin/env python3
"""
kbpdf.py — پەڕەکانی مانهوا بۆ PDF
Split a tall webtoon strip into print-friendly PDF pages.

Usage:
  python tools/kbpdf.py --strip out/ch01-strip.png --out out/ch01.pdf
  python tools/kbpdf.py --strip out/ch01-strip.png --out out/ch01.pdf --mode a4
  python tools/kbpdf.py --strip out/ch01-strip.png --out out/ch01.pdf --mode strip
"""

import argparse
import io
from pathlib import Path

from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

A4_W, A4_H = A4


def paginate_a4(strip: Image.Image, margin=18, gap=10):
    """بڕین بۆ لاپەڕەی A4 — وێنەکان بەپێی بەرزی دابەش دەکرێن."""
    usable_w = A4_W - margin * 2
    usable_h = A4_H - margin * 2

    # scale strip to fit width
    scale = usable_w / strip.width
    pages, y = [], 0
    while y < strip.height:
        take = int(usable_h / scale)  # pixels of strip that fit on one page
        chunk = strip.crop((0, y, strip.width, min(y + take, strip.height)))
        pages.append(chunk)
        y += take
    return pages, scale


def build_pdf(strip_path, out_path, mode="a4", title="MANHWA"):
    strip = Image.open(strip_path).convert("RGB")
    c = canvas.Canvas(str(out_path), pagesize=A4)
    c.setTitle(title)

    if mode == "a4":
        pages, scale = paginate_a4(strip)
        for i, chunk in enumerate(pages):
            w = chunk.width * scale
            h = chunk.height * scale
            y = A4_H - 18 - h
            buf = io.BytesIO()
            chunk.save(buf, "JPEG", quality=80, optimize=True, progressive=True)
            buf.seek(0)
            c.drawImage(ImageReader(buf), 18, y, width=w, height=h)
            c.setFont("Helvetica", 7)
            c.setFillGray(0.55)
            c.drawString(18, 8, f"{title}  ·  page {i+1}/{len(pages)}")
            c.showPage()
    else:  # strip: one long page, exact size
        w_in = 7.0
        h_in = strip.height * (w_in / strip.width) + 0.6
        c.setPageSize((w_in * 72, h_in * 72))
        buf = io.BytesIO()
        strip.save(buf, "JPEG", quality=80, optimize=True, progressive=True)
        buf.seek(0)
        c.drawImage(ImageReader(buf), 0, 0.6 * 72,
                    width=w_in * 72, height=(h_in - 0.6) * 72, preserveAspectRatio=False)
        c.setFont("Helvetica", 7)
        c.drawString(18, 14, title)
        c.showPage()

    c.save()
    kb = Path(out_path).stat().st_size // 1024
    print(f"✓ {out_path}  {kb} KB  ({mode})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--strip", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", default="a4", choices=["a4", "strip"])
    ap.add_argument("--title", default="MANHWA")
    a = ap.parse_args()
    build_pdf(a.strip, a.out, a.mode, a.title)
