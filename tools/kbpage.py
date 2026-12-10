#!/usr/bin/env python3
"""
kbpage.py — لێتەرینگ و پێکهێنانی پەڕەی مانهوا بە کوردی
Kurdish manhua page compositor: panels + Sorani lettering -> one webtoon strip.

ژیاننامەی کار / pipeline:
  ١. script/manuskript بە JSON یان Markdown دەخوێنێت
  ٢. هەر پانێلێک بۆ پانیی پەڕە دەگونجێنێت (crop/contain)
  ٣. دەقی کوردی بە arabic_reshaper + bidi دەنووسێت
  ٤. پەڕەیەکی درێژی ٨٠٠px (webtoon) یان A4 دروست دەکات

Usage:
  python tools/kbpage.py --script chapters/ch01.json --out out/ch01.png
  python tools/kbpage.py --script chapters/ch01.json --out out/ch01.png --mode print

Skema / Schema (JSON):
{
  "title": "دراژی زێڕین",
  "subtitle": "بەشی یەکەم — بەرەبەیانی",
  "width": 800,
  "panels": [
    {
      "image": "assets/manhua-style-v4.png",
      "focus": [0.5, 0.35],          # ناوەندی بڕین (0..1)
      "ratio": 1.4,                  # بەرزی/پانی پانێل
      "caption": "سێ سەد ساڵە خەوتووە...",
      "bubbles": [
        {"text": "ئەمە دراژی زێڕینە", "at": [0.06, 0.07, 0.46, 0.19], "tail": "bl"}
      ]
    }
  ]
}
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from kbubble import FONTS, INK, PAPER, kurdish, wrap

ROOT = Path(__file__).resolve().parent.parent

GOLD = (214, 174, 96, 255)
DEEP = (17, 18, 24, 255)


# ---------------------------------------------------------------- پانێل
def fit_panel(img: Image.Image, w: int, h: int, focus=(0.5, 0.5)) -> Image.Image:
    """بڕینی پانێل بۆ قەبارەی diyarkراو بە پاراستنی ناوەند."""
    tw, th = w, h
    scale = max(tw / img.width, th / img.height)
    nw, nh = max(tw, round(img.width * scale)), max(th, round(img.height * scale))
    im = img.resize((nw, nh), Image.LANCZOS)

    fx = min(max(focus[0], 0.0), 1.0)
    fy = min(max(focus[1], 0.0), 1.0)
    left = round((nw - tw) * fx)
    top = round((nh - th) * fy)
    return im.crop((left, top, left + tw, top + th))


# ---------------------------------------------------------------- بڵاوە
def bubble(draw: ImageDraw.ImageDraw, text, box, font_path,
           size=30, shape="round", tail="bl"):
    x, y, w, h = box
    r = min(28, h // 3)
    if shape == "ellipse" or shape == "cloud":
        draw.ellipse([x, y, x + w, y + h], fill=PAPER, outline=INK, width=3)
    else:
        draw.rounded_rectangle([x, y, x + w, y + h], radius=r,
                               fill=PAPER, outline=INK, width=3)

    tw_ = int(min(24, w * 0.09))
    if tail in ("bl", "br"):
        tx = x + (w * 0.28 if tail == "bl" else w * 0.68)
        ty = y + h - 2
        tip = (tx + (-tw_, tw_)[tail == "br"], ty + tw_ * 1.6)
        draw.polygon([(tx, ty), (tx + tw_, ty), tip], fill=PAPER)
        draw.line([(tx, ty), tip], fill=INK, width=3)
        draw.line([(tx + tw_, ty), tip], fill=INK, width=3)

    pad = 20
    font = ImageFont.truetype(str(font_path), size)
    lines = wrap(font, text, w - pad * 2)
    lh = size * 1.65
    cy = y + (h - len(lines) * lh) / 2 + size * 0.12
    for line in lines:
        shown = kurdish(line)
        draw.text((x + (w - font.getlength(shown)) / 2, cy),
                  shown, font=font, fill=INK)
        cy += lh


def caption_bar(draw, text, x, y, w, size=26):
    font = ImageFont.truetype(str(FONTS["naske"]), size)
    shown = kurdish(text)
    h = size * 2
    draw.rectangle([x, y, x + w, y + h], fill=(12, 12, 16, 235))
    draw.rectangle([x, y, x + 5, y + h], fill=GOLD)
    draw.text((x + w - 22 - font.getlength(shown), y + size * 0.42),
              shown, font=font, fill=(246, 240, 226, 255))


# ---------------------------------------------------------------- سەردێڕ
def title_card(w, title, subtitle=""):
    h = 210 if subtitle else 150
    card = Image.new("RGBA", (w, h), DEEP)

    # گرادیەنتی زێڕین — لە سەرەوە بۆ خوارەوە کەم دەبێتەوە
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(h):
        a = int(120 * (1 - i / h) ** 2)
        if a:
            gd.line([(0, i), (w, i)], fill=(214, 174, 96, a))
    card = Image.alpha_composite(card, glow)

    d = ImageDraw.Draw(card)
    d.rectangle([0, h - 4, w, h], fill=GOLD)

    ft = ImageFont.truetype(str(FONTS["kufi"]), 58)
    st = kurdish(title)
    d.text(((w - ft.getlength(st)) / 2, 34), st, font=ft, fill=(240, 226, 196, 255))

    if subtitle:
        fs = ImageFont.truetype(str(FONTS["naske"]), 26)
        ss = kurdish(subtitle)
        d.text(((w - fs.getlength(ss)) / 2, 118), ss, font=fs,
               fill=(176, 172, 162, 255))
    return card


# ---------------------------------------------------------------- پەڕە
def build(spec: dict, out: Path, mode="webtoon"):
    W = int(spec.get("width", 800))
    gutter = 16
    strips = []

    if spec.get("title"):
        strips.append(title_card(W, spec["title"], spec.get("subtitle", "")))

    for p in spec.get("panels", []):
        ratio = float(p.get("ratio", 1.35))
        ph = round(W * ratio) if p.get("ratio") else None

        src = Image.open(ROOT / p["image"]).convert("RGBA")
        if ph is None:  # بێ ratio → بەپێی وێنە
            ph = round(W * src.height / src.width)

        panel = fit_panel(src, W, ph, p.get("focus", (0.5, 0.5)))
        d = ImageDraw.Draw(panel, "RGBA")

        for b in p.get("bubbles", []):
            at = b.get("at", [0.05, 0.06, 0.44, 0.18])
            box = (round(at[0] * W), round(at[1] * ph),
                   round(at[2] * W), round(at[3] * ph))
            bubble(d, b["text"], box, FONTS[b.get("font", "naske")],
                   b.get("size", 30), b.get("shape", "round"), b.get("tail", "bl"))

        if p.get("caption"):
            caption_bar(d, p["caption"], 0, ph - 76, W)

        strips.append(panel)

    total_h = sum(s.height for s in strips) + gutter * (len(strips) + 1)
    page = Image.new("RGBA", (W, total_h), (250, 249, 246, 255))
    y = gutter
    for s in strips:
        page.alpha_composite(s, (0, y))
        y += s.height + gutter

    out.parent.mkdir(parents=True, exist_ok=True)
    if mode == "print":  # A4 @ 150dpi
        page = page.convert("RGB")
        scale = 1240 / page.width
        page = page.resize((1240, round(page.height * scale)), Image.LANCZOS)
    page.convert("RGB").save(out, quality=94, optimize=True)
    print(f"✓ {out}  {page.width}×{page.height}  {out.stat().st_size // 1024} KB")
    return page


def main():
    ap = argparse.ArgumentParser(description="Kurdish manhua page compositor")
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", default="webtoon", choices=["webtoon", "print"])
    a = ap.parse_args()

    spec = json.loads(Path(a.script).read_text(encoding="utf-8"))
    build(spec, Path(a.out), a.mode)


if __name__ == "__main__":
    main()
