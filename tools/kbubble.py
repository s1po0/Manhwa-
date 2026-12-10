#!/usr/bin/env python3
"""
kbubble.py — ئامرازی لێتەرینگی کوردی بۆ مانهوا
Kurdish (Sorani) lettering tool for manhua pages.

بەکارهێنانی ڕیپۆکان / Uses these repos:
  - google/fonts (Noto Naskh Arabic, Noto Kufi Arabic) — فۆنتی تەواو
  - Moxammad/Kurdish-Fonts...                      — فۆنتی کوردی (لەگەڵ هەندێ کەموکوڕی)
  - arabic-reshaper + python-bidi                   — شێوەدان و ڕاست-بۆ-چەپ

Usage:
  python tools/kbubble.py -i assets/manhua-v3-dragon.png \
      -t "ئەمە دراژی زێڕینە" -b 60,90,340,150 --out out.png
"""

import argparse
from pathlib import Path

import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"

# فۆنتەکان — Noto پێشنیارە چونکە تەواوە
FONTS = {
    "naske": FONT_DIR / "NotoNaskhArabic.ttf",   # نەسخ — باشترین بۆ خوێندنەوە
    "kufi":  FONT_DIR / "NotoKufiArabic.ttf",    # کوفی — باشترین بۆ سەردێڕ
    "chimen": FONT_DIR / "KChimen.ttf",
    "tewar":  FONT_DIR / "KTewar.ttf",
}

INK = (22, 24, 30, 255)
PAPER = (252, 250, 245, 248)


def kurdish(text: str) -> str:
    """دەقی کوردی بۆ شێوەی دروستی بینراو."""
    return get_display(arabic_reshaper.reshape(text))


def wrap(font, text, max_w):
    """شکاندنی دەق بەپێی پانیی بڵاوە."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(kurdish(trial)) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_bubble(img, text, box, font_path, size=32, shape="round", tail="bl"):
    """بڵاوەیەکی قسە بە دەقی کوردی دەکێشێت."""
    d = ImageDraw.Draw(img, "RGBA")
    x, y, w, h = box
    r = min(30, h // 3)

    # جەستەی بڵاوە
    if shape == "ellipse":
        d.ellipse([x, y, x + w, y + h], fill=PAPER, outline=INK, width=3)
    else:
        d.rounded_rectangle([x, y, x + w, y + h], radius=r,
                            fill=PAPER, outline=INK, width=3)

    # دووکەڵ بۆ ئاراستەی کارەکتەر
    tw = int(min(26, w * 0.09))
    if tail in ("bl", "br"):
        tx = x + (w * 0.26 if tail == "bl" else w * 0.68)
        ty = y + h - 2
        tip = (tx + (-tw, tw)[tail == "br"], ty + tw * 1.7)
        d.polygon([(tx, ty), (tx + tw, ty), tip], fill=PAPER)
        d.line([(tx, ty), tip], fill=INK, width=3)
        d.line([(tx + tw, ty), tip], fill=INK, width=3)

    # دەق
    pad = 24
    font = ImageFont.truetype(str(font_path), size)
    lines = wrap(font, text, w - pad * 2)
    lh = size * 1.7
    cy = y + (h - len(lines) * lh) / 2

    for line in lines:
        shown = kurdish(line)
        d.text((x + (w - font.getlength(shown)) / 2, cy),
               shown, font=font, fill=INK)
        cy += lh


def main():
    p = argparse.ArgumentParser(description="Kurdish bubble lettering")
    p.add_argument("-i", "--image", required=True)
    p.add_argument("-t", "--text", required=True)
    p.add_argument("-b", "--bubble", required=True, help="x,y,w,h")
    p.add_argument("--font", default="naske", choices=sorted(FONTS))
    p.add_argument("--size", type=int, default=32)
    p.add_argument("--shape", default="round", choices=["round", "ellipse"])
    p.add_argument("--tail", default="bl", choices=["bl", "br", "none"])
    p.add_argument("--out", required=True)
    a = p.parse_args()

    img = Image.open(a.image).convert("RGBA")
    box = tuple(int(v) for v in a.bubble.split(","))
    if len(box) != 4:
        raise SystemExit("--bubble دەبێت 4 ژمارە بێت: x,y,w,h")

    fp = FONTS[a.font]
    if not fp.exists():
        raise SystemExit(f"فۆنت نەدۆزرایەوە: {fp}")

    draw_bubble(img, a.text, box, fp, a.size, a.shape, a.tail)
    img.convert("RGB").save(a.out, quality=95)
    print(f"✓ {a.out}")


if __name__ == "__main__":
    main()
