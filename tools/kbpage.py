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


def sfx(img, text, pos, size=96, color=(250, 246, 238, 255), rot=0, outline=(10, 10, 12, 255)):
    """دەنگی شەڕ / SFX — نووسینی گەورەی لار."""
    font = _font(LATIN_FONT, size)
    w = font.getlength(text)
    pad = size
    layer = Image.new("RGBA", (int(w + pad * 2), int(size * 2)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    x, y = pad, size * 0.35
    for dx in (-5, -3, 0, 3, 5):
        for dy in (-5, -3, 0, 3, 5):
            ld.text((x + dx, y + dy), text, font=font, fill=outline)
    ld.text((x, y), text, font=font, fill=color)
    if rot:
        layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(layer, (int(pos[0] - layer.width * 0.25),
                               int(pos[1] - layer.height * 0.3)))


def text_panel(w, h, line, sub=""):
    """پانێلی بێدەنگ — ڕەشی تەواو لەگەڵ یەک ڕستە."""
    p = Image.new("RGBA", (w, h), (7, 7, 9, 255))
    d = ImageDraw.Draw(p)
    font = _font(LATIN_IT, max(26, int(w * 0.062)))
    lines = latin_wrap(font, line, w - int(w * 0.22))
    lh = font.size * 1.5
    cy = (h - (len(lines) - 1) * lh) / 2 - font.size * 0.6
    for ln in lines:
        d.text(((w - font.getlength(ln)) / 2, cy), ln, font=font,
               fill=(240, 234, 220, 255))
        cy += lh
    if sub:
        f2 = _font(LATIN_FONT, max(13, int(w * 0.024)))
        d.text(((w - f2.getlength(sub)) / 2, h - 46), sub, font=f2,
               fill=(150, 140, 120, 255))
    return p


def white_panel(w, h, line):
    """پانێلی سپی — بۆ کاتێک دەنگ نەماوە."""
    p = Image.new("RGBA", (w, h), (248, 246, 241, 255))
    d = ImageDraw.Draw(p)
    font = _font(LATIN_IT, max(24, int(w * 0.055)))
    lines = latin_wrap(font, line, w - int(w * 0.24))
    lh = font.size * 1.55
    cy = (h - (len(lines) - 1) * lh) / 2 - font.size * 0.6
    for ln in lines:
        d.text(((w - font.getlength(ln)) / 2, cy), ln, font=font, fill=(24, 24, 30, 255))
        cy += lh
    return p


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

# ---------------------------------------------------------------- ئینگلیزی
LATIN_FONT = ROOT / "assets" / "fonts" / "DejaVuSans-Bold.ttf"
LATIN_IT = ROOT / "assets" / "fonts" / "DejaVuSerif-Bold.ttf"


def _font(path, size):
    return ImageFont.truetype(str(path), size)


def latin_wrap(font, text, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def narration_box(draw, text, box, size=25, dark=True):
    """سندوقی چیرۆکگێڕی — کرداری ئینگلیزی بۆ مانهوا."""
    x, y, w, h = box
    # بەرزی خۆکار — بەپێی ژمارەی دێڕەکان
    probe = _font(LATIN_IT if dark else LATIN_FONT, size)
    n = len(latin_wrap(probe, text, w - 40))
    h = max(h, int(n * size * 1.45 + size * 0.95))
    bg = (8, 8, 10, 232) if dark else (250, 248, 242, 240)
    fg = (238, 232, 218, 255) if dark else (24, 24, 28, 255)
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    draw.rectangle([x, y, x + 4, y + h], fill=GOLD)
    font = _font(LATIN_IT if dark else LATIN_FONT, size)
    lines = latin_wrap(font, text, w - 40)
    lh = size * 1.45
    cy = y + (h - (len(lines) - 1) * lh) / 2 - size * 0.62
    for ln in lines:
        draw.text((x + 24, cy), ln, font=font, fill=fg)
        cy += lh


def speech_bubble(draw, text, box, size=24, tail="bl", invert=False):
    """بڵاوەی قسە بە ئینگلیزی."""
    x, y, w, h = box
    fill = (16, 16, 20, 240) if invert else PAPER
    line = (214, 174, 96, 255) if invert else INK
    text_c = (240, 234, 220, 255) if invert else INK
    draw.rounded_rectangle([x, y, x + w, y + h], radius=min(26, h // 3),
                           fill=fill, outline=line, width=3)
    tw_ = int(min(22, w * 0.09))
    if tail in ("bl", "br"):
        tx = x + (w * 0.28 if tail == "bl" else w * 0.66)
        ty = y + h - 2
        tip = (tx + (-tw_, tw_)[tail == "br"], ty + tw_ * 1.6)
        draw.polygon([(tx, ty), (tx + tw_, ty), tip], fill=fill)
        draw.line([(tx, ty), tip], fill=line, width=3)
        draw.line([(tx + tw_, ty), tip], fill=line, width=3)
    font = _font(LATIN_FONT, size)
    lines = latin_wrap(font, text, w - 42)
    lh = size * 1.4
    cy = y + (h - (len(lines) - 1) * lh) / 2 - size * 0.6
    for ln in lines:
        draw.text((x + (w - font.getlength(ln)) / 2, cy), ln, font=font, fill=text_c)
        cy += lh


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

        if p.get("kind") == "text":
            ph = round(W * float(p.get("ratio", 0.45)))
            panel = (white_panel(W, ph, p["text"]) if p.get("white")
                     else text_panel(W, ph, p["text"], p.get("sub", "")))
        else:
            src = Image.open(ROOT / p["image"]).convert("RGBA")
            if ph is None:  # بێ ratio → بەپێی وێنە
                ph = round(W * src.height / src.width)
            panel = fit_panel(src, W, ph, p.get("focus", (0.5, 0.5)))

        d = ImageDraw.Draw(panel, "RGBA")

        def _box(at):
            return (round(at[0] * W), round(at[1] * ph),
                    round(at[2] * W), round(at[3] * ph))

        # لێتەرینگی یەکگرتوو — narration / speech (کوردی + ئینگلیزی)
        for it in p.get("lettering", []):
            at = it.get("at", [0.05, 0.05, 0.55, 0.14])
            kind = it.get("type", "say")
            if kind == "narr":
                narration_box(d, it["text"], _box(at),
                              it.get("size", 25), it.get("dark", True))
            else:
                speech_bubble(d, it["text"], _box(at), it.get("size", 24),
                              it.get("tail", "bl"), it.get("invert", False))

        # بۆ کۆنترۆلی کوردی (بڵاوە)
        for b in p.get("bubbles", []):
            bubble(d, b["text"], _box(b.get("at", [0.05, 0.06, 0.44, 0.18])),
                   FONTS[b.get("font", "naske")], b.get("size", 30),
                   b.get("shape", "round"), b.get("tail", "bl"))

        for it in p.get("fx", []):
            sfx(panel, it["text"], (it["x"] * W, it["y"] * ph), it.get("size", 96),
                tuple(it.get("color", [250, 246, 238, 255])), it.get("rot", 0))

        if p.get("caption"):
            caption_bar(d, p["caption"], 0, ph - 76, W)

        strips.append(panel)

    if spec.get("seamless", False):
        gutter = 0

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
