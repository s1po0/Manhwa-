# ئامرازەکان (Tools)

ئەم ئامرازانە **بە کۆد** کار دەکەن، نەک بە AI — دەقی کوردی دەخەنە سەر وێنەکان.

## دامەزراندن

```bash
python3 -m venv .venv
.venv/bin/pip install pillow arabic-reshaper python-bidi fonttools
```

## بەکارهێنان

```bash
.venv/bin/python tools/kbubble.py \
  -i assets/manhua-v3-dragon.png \
  -t "ئەمە دراژی زێڕینە کە هەزار ساڵە خەوتووە" \
  -b 45,70,350,165 \
  --font naske --size 33 \
  --out assets/lettered/page-dragon.png
```

### پارامەتەرەکان

| پارامەتەر | واتا |
|---|---|
| `-i, --image` | وێنەی سەرەکی |
| `-t, --text` | دەقی کوردی |
| `-b, --bubble` | شوێن و قەبارەی بڵاوە: `x,y,w,h` |
| `--font` | `naske` (نەسخ) · `kufi` (کوفی) · `chimen` · `tewar` |
| `--size` | قەبارەی فۆنت |
| `--shape` | `round` یان `ellipse` |
| `--tail` | `bl` · `br` · `none` — ئاراستەی دووکەڵ |
| `--out` | فایلی دەرچوون |

## فۆنتەکان

| فۆنت | سەرچاوە | دۆخ |
|---|---|---|
| `NotoNaskhArabic.ttf` | `google/fonts` | ✅ تەواو — پێشنیار بۆ دەق |
| `NotoKufiArabic.ttf` | `google/fonts` | ✅ تەواو — بۆ سەردێڕ |
| `KChimen.ttf` | `Moxammad/Kurdish-Fonts...` | ⚠️ ٣ گلیف کەمە (ک، ه، و) |
| `KTewar.ttf` | هەمان | ⚠️ هەمان کێشە |

**تێبینی گرنگ:** فۆنتە کوردییە کۆنەکان (Unikurd) لە `arabic-reshaper` دروست نین — بۆیە بۆ پرۆژەی ئێمە `NotoNaskhArabic` بەکاردەهێنین کە پێکهاتەی حەرەکاتی تەواوی هەیە. ئەگەر فۆنتێکی کوردیی نوێ پێویست بوو، دەتوانین `fonts/Kurdish-Regular.ttf`ی تایبەت زیاد بکەین.

## چۆن کار دەکات

1. **`arabic_reshaper`** — پیتەکان بە شێوەی پەیوەندیدار (initial/medial/final) دەنووسێت
2. **`python-bidi`** — ڕیزکردن دەگۆڕێت بۆ ڕاست-بۆ-چەپ
3. **PIL** — بڵاوە و دەق دەکێشێت لەسەر وێنە

> ⚠️ ئەمە تەنها شێوەی بینراوە، نەک editingی فۆنت. لەبەر ئەوەی `libraqm` لێرە نییە، جێبەجێکردنی HarfBuzz نییە — بەڵام `arabic-reshaper` باش کار دەکات.
## kbpage.py — پێکهێنەری پەڕە

```bash
.venv/bin/python tools/kbpage.py --script chapters/ch01.json --out out/ch01.png
```

`chapters/ch01.json` — سکیمای نموونە لە `chapters/ch01.example.json`.
