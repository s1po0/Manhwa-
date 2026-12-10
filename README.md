# مانهوا · کوردی سۆرانی

پرۆژەیەک بۆ دروستکردنی مانهوا بە کوردی سۆرانی — ستایلی هونەر، لێتەرینگی کوردی، و ئامرازی پرۆسێسکردن.

> **ئەم پرۆژەیە بە کۆد کار دەکات، نەک تەنها بە AI.** دەقی کوردی بە `arabic-reshaper` + `python-bidi` + `Pillow` لەسەر وێنەکان دادەنرێت.

---

## 📁 پێکهاتە

```
.
├── assets/
│   ├── fonts/              فۆنتەکان (Noto + کوردی)
│   ├── lettered/           پەڕە لێتەرینگکراوەکان
│   ├── style-*.png         ئەزمونی ستایل ١–٤
│   ├── rich-*.png          ستایلی ڕەنگی دەوڵەمەند
│   └── manhua-*.png        ستایلی مانهوا (هەڵبژێردراو) ✅
├── docs/
│   └── repo-survey.md      لێکۆڵینەوەی ڕیپۆکان و سکڵەکان
├── tools/
│   ├── kbubble.py          ئامرازی لێتەرینگی کوردی
│   └── README.md           ڕێنمایی ئامراز
└── requirements.txt
```

---

## 🎨 ستایلی هونەر

**ستایلی ٣ — مانهوای ڕەنگاوڕەنگ** هەڵبژێردرا.

| | مانهوای کۆری | **مانهوا (چینی)** |
|---|---|---|
| خەت | ئەستوور، وەرزشی | **زۆر نازک، نەرم** |
| سێبەر | cel توند، هەچینگ | **نیگارکێشی تێکەڵ** |
| جل | مۆدێرن/سەربازی | **هانفوی چینین** |
| قژ | کورت/ناوەند | **درێژی شەق** |
| هەست | ئۆربان، ئەکشن | **ئەمرتایی، خەونئامێز** |

### ڕێسای پرۆمپت

**✓ بەکاربهێنە:**
`very thin delicate lineart` · `painterly blended rendering` · `Chinese manhua / guoman aesthetic` · `hanfu layered robes` · `extremely long flowing hair` · `jade and gold ornaments` · `ethereal glow and floating petals` · `rich jewel tones`

**✗ قەدەغە:**
`thick black ink outlines` · `cross-hatching` · `screentone / halftone dots` · `western comic inking` · `hard-edged cel shadows` · `dry brush texture` · `3D render` · `plastic sheen`

---

## 🛠️ ئامرازی لێتەرینگ

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

.venv/bin/python tools/kbubble.py \
  -i assets/manhua-v3-dragon.png \
  -t "ئەمە دراژی زێڕینە" \
  -b 45,70,350,165 \
  --font naske --size 33 \
  --out assets/lettered/page-dragon.png
```

زنەی زیاتر لە [`tools/README.md`](tools/README.md).

---

## 📚 ڕیپۆکانی بەکارهێنراو

| ڕیپۆ | بۆچی |
|---|---|
| [`google/fonts`](https://github.com/google/fonts) | Noto Naskh / Kufi Arabic — فۆنتی تەواو |
| [`Moxammad/Kurdish-Fonts...`](https://github.com/Moxammad/Kurdish-Fonts-kurd-fonts--Unicode-More-than-900) | ٩٠٠+ فۆنتی کوردی |
| [`AngeloSha/uchiyomi`](https://github.com/AngeloSha/uchiyomi) | ئارکیتێکتچەری ڕیدەری وێب توون |
| [`ogkalu2/comic-translate`](https://github.com/ogkalu2/comic-translate) | لۆژیکی وەرگێڕان و دۆزینەوەی بڵاوە |
| [`sinaahmadi/klpt`](https://github.com/sinaahmadi/klpt) | پرۆسێسکردنی زمانی کوردی |

لێکۆڵینەوەی تەواو: [`docs/repo-survey.md`](docs/repo-survey.md)
